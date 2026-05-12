"""Outbound webhooks for status and error notifications.

Placeholder: replace with the enterprise notification platform of choice
(Slack/Teams webhook, SNS, EventBridge, etc.).
"""

from __future__ import annotations

import os
from typing import Any

import httpx

from fin_ops.core.logging import get_logger

_log = get_logger("fin_ops.api.webhooks")


async def notify(event: str, payload: dict[str, Any]) -> None:
    url = os.getenv("FIN_OPS_WEBHOOK_URL")
    if not url:
        _log.info("webhook.skip", event=event, reason="FIN_OPS_WEBHOOK_URL not set")
        return
    async with httpx.AsyncClient(timeout=5.0) as client:
        try:
            await client.post(url, json={"event": event, **payload})
        except httpx.HTTPError as exc:
            _log.warning("webhook.failed", event=event, error=str(exc))
