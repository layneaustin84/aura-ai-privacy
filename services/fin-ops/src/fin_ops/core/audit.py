"""Audit trail: every agent invocation emits a structured record."""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any

from fin_ops.core.logging import get_logger
from fin_ops.core.masking import mask_payload

_log = get_logger("fin_ops.audit")


@dataclass
class AuditRecord:
    invocation_id: str
    agent: str
    actor: str
    entry_point: str  # "plugin" | "api"
    started_at: datetime
    finished_at: datetime | None = None
    status: str = "started"  # "started" | "ok" | "error"
    input_summary: dict[str, Any] = field(default_factory=dict)
    output_summary: dict[str, Any] = field(default_factory=dict)
    error: str | None = None


def new_invocation_id() -> str:
    return str(uuid.uuid4())


def record_start(agent: str, actor: str, entry_point: str, payload: dict[str, Any]) -> AuditRecord:
    record = AuditRecord(
        invocation_id=new_invocation_id(),
        agent=agent,
        actor=actor,
        entry_point=entry_point,
        started_at=datetime.now(timezone.utc),
        input_summary=mask_payload(payload),
    )
    _log.info("agent.invocation.start", **_record_fields(record))
    return record


def record_success(record: AuditRecord, output: dict[str, Any]) -> None:
    record.finished_at = datetime.now(timezone.utc)
    record.status = "ok"
    record.output_summary = mask_payload(output)
    _log.info("agent.invocation.ok", **_record_fields(record))


def record_failure(record: AuditRecord, error: BaseException) -> None:
    record.finished_at = datetime.now(timezone.utc)
    record.status = "error"
    record.error = f"{type(error).__name__}: {error}"
    _log.error("agent.invocation.error", **_record_fields(record))


def _record_fields(record: AuditRecord) -> dict[str, Any]:
    return {
        "invocation_id": record.invocation_id,
        "agent": record.agent,
        "actor": record.actor,
        "entry_point": record.entry_point,
        "status": record.status,
        "started_at": record.started_at.isoformat(),
        "finished_at": record.finished_at.isoformat() if record.finished_at else None,
        "input_summary": record.input_summary,
        "output_summary": record.output_summary,
        "error": record.error,
    }
