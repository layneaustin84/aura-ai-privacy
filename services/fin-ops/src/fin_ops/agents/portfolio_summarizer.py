"""PortfolioSummarizer: produces a period-end summary for a portfolio."""

from __future__ import annotations

from fin_ops.core.base_agent import AgentContext, BaseAgent
from fin_ops.core.schemas import DateRange, Money, StrictModel


class PortfolioSummarizerInput(StrictModel):
    portfolio_id: str
    period: DateRange
    benchmark: str | None = None


class PerformanceLeg(StrictModel):
    name: str
    return_pct: float
    contribution_pct: float


class PortfolioSummarizerOutput(StrictModel):
    portfolio_id: str
    nav: Money
    period_return_pct: float
    top_contributors: list[PerformanceLeg]
    top_detractors: list[PerformanceLeg]


class PortfolioSummarizer(BaseAgent[PortfolioSummarizerInput, PortfolioSummarizerOutput]):
    name = "portfolio_summarizer"
    description = "Generate a period-end performance summary for a portfolio."
    InputModel = PortfolioSummarizerInput
    OutputModel = PortfolioSummarizerOutput

    async def execute_internal(
        self, payload: PortfolioSummarizerInput, context: AgentContext
    ) -> PortfolioSummarizerOutput:
        # TODO: pull positions/transactions; compute period return,
        # contributions, attribution vs benchmark.
        raise NotImplementedError("PortfolioSummarizer.execute_internal is a scaffold stub.")
