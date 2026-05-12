"""CompsAnalyst: pulls multiples for a peer set and computes summary statistics."""

from __future__ import annotations

from fin_ops.core.base_agent import AgentContext, BaseAgent
from fin_ops.core.schemas import StrictModel, Ticker


class CompsAnalystInput(StrictModel):
    peers: list[Ticker]
    metrics: list[str]  # e.g. ["EV/EBITDA", "P/E", "EV/Sales"]


class MetricSummary(StrictModel):
    metric: str
    median: float
    mean: float
    p25: float
    p75: float
    n: int


class CompsAnalystOutput(StrictModel):
    summaries: list[MetricSummary]
    excluded: list[Ticker]


class CompsAnalyst(BaseAgent[CompsAnalystInput, CompsAnalystOutput]):
    name = "comps_analyst"
    description = "Compute peer-set multiples and summary statistics."
    InputModel = CompsAnalystInput
    OutputModel = CompsAnalystOutput

    async def execute_internal(
        self, payload: CompsAnalystInput, context: AgentContext
    ) -> CompsAnalystOutput:
        # TODO: pull fundamentals + market caps; compute multiples; drop NMs
        # and outliers via modified Z-score.
        raise NotImplementedError("CompsAnalyst.execute_internal is a scaffold stub.")
