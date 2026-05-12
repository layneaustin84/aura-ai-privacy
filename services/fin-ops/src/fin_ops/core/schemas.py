"""Common Pydantic schemas reused across agents."""

from __future__ import annotations

from datetime import date
from decimal import Decimal
from enum import Enum
from typing import Any

from pydantic import BaseModel, ConfigDict, Field


class StrictModel(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True, str_strip_whitespace=True)


class Currency(str, Enum):
    USD = "USD"
    EUR = "EUR"
    GBP = "GBP"
    JPY = "JPY"
    CHF = "CHF"


class Money(StrictModel):
    amount: Decimal
    currency: Currency = Currency.USD


class DateRange(StrictModel):
    start: date
    end: date


class Ticker(StrictModel):
    symbol: str = Field(min_length=1, max_length=12)
    exchange: str | None = None


class AgentInvocation(StrictModel):
    """Envelope used by the Managed Agents API."""

    agent: str
    actor: str
    entry_point: str = "api"
    payload: dict[str, Any]
