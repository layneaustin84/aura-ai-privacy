"""OCR connector (AWS Textract / Azure DI / GCP Document AI / Anthropic vision)."""

from __future__ import annotations

from typing import Protocol


class OCRPage(Protocol):
    page_number: int
    text: str
    tables: list[list[list[str]]]


class OCRConnector(Protocol):
    async def extract(self, document_uri: str) -> list[OCRPage]: ...
