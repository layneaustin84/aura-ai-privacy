"""StatementAuditor: runs mathematical and consistency checks on PE/HF statements."""

from __future__ import annotations

from fin_ops.core.base_agent import AgentContext, BaseAgent
from fin_ops.core.schemas import StrictModel


class StatementAuditorInput(StrictModel):
    statement_id: str
    document_uri: str  # S3/Azure URI for the source PDF
    issuer: str


class FindingSeverity:
    INFO = "info"
    WARN = "warn"
    ERROR = "error"


class Finding(StrictModel):
    code: str
    severity: str
    message: str
    page: int | None = None


class StatementAuditorOutput(StrictModel):
    statement_id: str
    findings: list[Finding]
    math_ok: bool
    extracted_nav: str | None = None


class StatementAuditor(BaseAgent[StatementAuditorInput, StatementAuditorOutput]):
    name = "statement_auditor"
    description = "OCR a PE/HF statement and run math/consistency checks."
    InputModel = StatementAuditorInput
    OutputModel = StatementAuditorOutput

    async def execute_internal(
        self, payload: StatementAuditorInput, context: AgentContext
    ) -> StatementAuditorOutput:
        # TODO: pull PDF via object_store; OCR via ocr connector; run formula
        # checks (capital_account_end = begin + contrib - dist + pnl - fees).
        raise NotImplementedError("StatementAuditor.execute_internal is a scaffold stub.")
