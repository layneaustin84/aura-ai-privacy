"""Data masking helpers for PII and material non-public information."""

from __future__ import annotations

import re
from typing import Any

_EMAIL = re.compile(r"([A-Za-z0-9._%+-]+)@([A-Za-z0-9.-]+\.[A-Za-z]{2,})")
_SSN = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")
_ACCOUNT = re.compile(r"\b\d{8,17}\b")

_SENSITIVE_KEYS = {"ssn", "tax_id", "account_number", "routing_number", "password", "secret"}


def mask_text(value: str) -> str:
    value = _EMAIL.sub(lambda m: f"{m.group(1)[0]}***@{m.group(2)}", value)
    value = _SSN.sub("***-**-****", value)
    value = _ACCOUNT.sub(lambda m: "*" * (len(m.group(0)) - 4) + m.group(0)[-4:], value)
    return value


def mask_payload(payload: Any) -> Any:
    if isinstance(payload, dict):
        return {
            k: ("***" if k.lower() in _SENSITIVE_KEYS else mask_payload(v))
            for k, v in payload.items()
        }
    if isinstance(payload, list):
        return [mask_payload(item) for item in payload]
    if isinstance(payload, str):
        return mask_text(payload)
    return payload
