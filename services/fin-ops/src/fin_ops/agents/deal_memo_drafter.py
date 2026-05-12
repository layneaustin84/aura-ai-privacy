"""DealMemoDrafter: drafts an investment committee memo from a deal package."""

from __future__ import annotations

from fin_ops.core.base_agent import AgentContext, BaseAgent
from fin_ops.core.schemas import StrictModel


class DealMemoDrafterInput(StrictModel):
    deal_id: str
    crm_opportunity_id: str
    source_doc_uris: list[str]


class DealMemoDrafterOutput(StrictModel):
    memo_uri: str
    sections: list[str]
    word_count: int


class DealMemoDrafter(BaseAgent[DealMemoDrafterInput, DealMemoDrafterOutput]):
    name = "deal_memo_drafter"
    description = "Assemble an IC memo from CRM data and supporting documents."
    InputModel = DealMemoDrafterInput
    OutputModel = DealMemoDrafterOutput

    async def execute_internal(
        self, payload: DealMemoDrafterInput, context: AgentContext
    ) -> DealMemoDrafterOutput:
        # TODO: hydrate from crm connector; pull docs from object_store; draft
        # standard IC sections (situation, thesis, risks, terms, returns).
        raise NotImplementedError("DealMemoDrafter.execute_internal is a scaffold stub.")
