"""EarningsReviewer: scans earnings transcripts for guidance changes."""

from __future__ import annotations

from datetime import date

from fin_ops.core.base_agent import AgentContext, BaseAgent
from fin_ops.core.schemas import StrictModel, Ticker


class EarningsReviewerInput(StrictModel):
    tickers: list[Ticker]
    on_or_after: date
    sectors: list[str] | None = None


class GuidanceChange(StrictModel):
    ticker: Ticker
    direction: str  # "raised" | "lowered" | "reaffirmed" | "withdrawn"
    excerpt: str
    confidence: float


class EarningsReviewerOutput(StrictModel):
    transcripts_scanned: int
    changes: list[GuidanceChange]


class EarningsReviewer(BaseAgent[EarningsReviewerInput, EarningsReviewerOutput]):
    name = "earnings_reviewer"
    description = "Scan earnings call transcripts and flag guidance changes."
    InputModel = EarningsReviewerInput
    OutputModel = EarningsReviewerOutput

    async def execute_internal(
        self, payload: EarningsReviewerInput, context: AgentContext
    ) -> EarningsReviewerOutput:
        # TODO: fetch transcripts from market_data connector; extract guidance
        # statements; compare against last reported guidance.
        raise NotImplementedError("EarningsReviewer.execute_internal is a scaffold stub.")
