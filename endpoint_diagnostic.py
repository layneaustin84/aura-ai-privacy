#!/usr/bin/env python3
"""
Endpoint Diagnostic Tool
Performs asynchronous, hardened health checks and latency profiling on target APIs.
"""

import asyncio
import logging
import time
from typing import Any, Dict, List, Optional
import httpx

# Configure structured logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger("Diagnostics")

class EndpointTester:
    def __init__(
        self,
        targets: List[str],
        timeout_seconds: float = 5.0,
        max_retries: int = 3
    ) -> None:
        self.targets = targets
        self.timeout = timeout_seconds
        self.max_retries = max_retries
        # Optimize connection pooling limits for concurrent diagnostics
        self.limits = httpx.Limits(max_keepalive_connections=10, max_connections=50)

    async def test_single_endpoint(self, client: httpx.AsyncClient, url: str) -> Dict[str, Any]:
        """
        Executes an async GET request against a single target with exponential backoff.
        """
        result: Dict[str, Any] = {
            "url": url,
            "status": "FAILED",
            "http_status": None,
            "latency_ms": None,
            "retries": 0,
            "error": None
        }

        for attempt in range(self.max_retries + 1):
            start_time = time.perf_counter()
            try:
                response = await client.get(url, timeout=self.timeout)
                latency = (time.perf_counter() - start_time) * 1000

                result.update({
                    "status": "SUCCESS" if response.is_success else "HTTP_ERROR",
                    "http_status": response.status_code,
                    "latency_ms": round(latency, 2),
                    "retries": attempt,
                    "error": None if response.is_success else f"HTTP {response.status_code}"
                })
                return result

            except (httpx.ConnectError, httpx.TimeoutException) as exc:
                latency = (time.perf_counter() - start_time) * 1000
                result.update({
                    "latency_ms": round(latency, 2),
                    "retries": attempt,
                    "error": f"{type(exc).__name__}: {str(exc)}"
                })

                if attempt < self.max_retries:
                    sleep_time = 2 ** attempt  # Exponential backoff: 1s, 2s, 4s...
                    logger.warning(
                        f"Target {url} failed on attempt {attempt + 1}. Retrying in {sleep_time}s..."
                    )
                    await asyncio.sleep(sleep_time)
                else:
                    logger.error(f"Target {url} failed completely after {self.max_retries + 1} attempts.")

        return result

    async def run_suite(self) -> List[Dict[str, Any]]:
        """
        Runs concurrent diagnostic tests across all target URLs.
        """
        logger.info(f"Starting diagnostic suite for {len(self.targets)} targets.")

        async with httpx.AsyncClient(limits=self.limits, follow_redirects=True) as client:
            tasks = [self.test_single_endpoint(client, url) for url in self.targets]
            results = await asyncio.gather(*tasks)

        return results

# Example Execution
if __name__ == "__main__":
    test_urls = [
        "https://httpbin.org/status/200",
        "https://httpbin.org/delay/2",
        "https://httpbin.org/status/500",
        "http://localhost:8000/health"  # Local system dependency placeholder
    ]

    tester = EndpointTester(targets=test_urls, timeout_seconds=3.0, max_retries=2)

    # Run the event loop
    reports = asyncio.run(tester.run_suite())

    print("\n" + "="*80)
    print(f"{'URL':<40} | {'STATUS':<10} | {'CODE':<6} | {'LATENCY (ms)':<12} | {'RETRIES':<8}")
    print("="*80)
    for report in reports:
        print(
            f"{report['url'][:40]:<40} | "
            f"{report['status']:<10} | "
            f"{str(report['http_status']):<6} | "
            f"{str(report['latency_ms']):<12} | "
            f"{report['retries']:<8}"
        )
    print("="*80)
