"""Object store connector (S3 / Azure Blob / GCS)."""

from __future__ import annotations

from typing import Protocol


class ObjectStoreConnector(Protocol):
    async def get_bytes(self, uri: str) -> bytes: ...

    async def put_bytes(self, uri: str, data: bytes, content_type: str | None = None) -> None: ...

    async def presign(self, uri: str, expires_seconds: int = 3600) -> str: ...
