"""GLReconciler: matches custodian transactions to general-ledger entries."""

from __future__ import annotations

from datetime import date

from fin_ops.core.base_agent import AgentContext, BaseAgent
from fin_ops.core.schemas import DateRange, Money, StrictModel


class GLReconcilerInput(StrictModel):
    custodian_file_id: str
    gl_account: str
    period: DateRange


class Break(StrictModel):
    side: str  # "custodian_only" | "gl_only" | "amount_mismatch"
    custodian_amount: Money | None = None
    gl_amount: Money | None = None
    posted_on: date | None = None
    note: str | None = None


class GLReconcilerOutput(StrictModel):
    matched: int
    breaks: list[Break]


class GLReconciler(BaseAgent[GLReconcilerInput, GLReconcilerOutput]):
    name = "gl_reconciler"
    description = "Match custodian-file transactions to general-ledger entries."
    InputModel = GLReconcilerInput
    OutputModel = GLReconcilerOutput

    async def execute_internal(
        self, payload: GLReconcilerInput, context: AgentContext
    ) -> GLReconcilerOutput:
        # TODO: fetch custodian file from object_store; load GL entries; match
        # on (trade_date, amount, security_id) with tolerance.
        raise NotImplementedError("GLReconciler.execute_internal is a scaffold stub.")
