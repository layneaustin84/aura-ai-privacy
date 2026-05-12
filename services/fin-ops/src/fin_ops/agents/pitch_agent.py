"""PitchAgent: assembles trading comps and updates pitch deck templates."""

from __future__ import annotations

from fin_ops.core.base_agent import AgentContext, BaseAgent
from fin_ops.core.schemas import StrictModel, Ticker


class PitchAgentInput(StrictModel):
    target: Ticker
    peers: list[Ticker]
    template_id: str


class PitchAgentOutput(StrictModel):
    deck_url: str
    comps_count: int
    outliers_excluded: int


class PitchAgent(BaseAgent[PitchAgentInput, PitchAgentOutput]):
    name = "pitch_agent"
    description = "Pull trading comps for a target, exclude outliers, refresh the pitch deck."
    InputModel = PitchAgentInput
    OutputModel = PitchAgentOutput

    async def execute_internal(
        self, payload: PitchAgentInput, context: AgentContext
    ) -> PitchAgentOutput:
        # TODO: wire market_data + object_store connectors; apply modified Z-score
        # outlier filtering; clone template and inject comps table.
        raise NotImplementedError("PitchAgent.execute_internal is a scaffold stub.")
