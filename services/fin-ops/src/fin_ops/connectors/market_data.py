"""Market data connector (Bloomberg / FactSet / Refinitiv)."""

from __future__ import annotations

from datetime import date
from typing import Protocol


class MarketDataConnector(Protocol):
    async def get_fundamentals(self, ticker: str, as_of: date) -> dict: ...

    async def get_prices(self, ticker: str, start: date, end: date) -> list[dict]: ...

    async def get_transcript(self, ticker: str, on_or_after: date) -> str | None: ...
