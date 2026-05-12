"""KYCScreener: screens an entity against sanctions / PEP / adverse-media lists."""

from __future__ import annotations

from fin_ops.core.base_agent import AgentContext, BaseAgent
from fin_ops.core.schemas import StrictModel


class KYCScreenerInput(StrictModel):
    legal_name: str
    country: str
    aliases: list[str] = []
    date_of_birth: str | None = None  # ISO date for individuals


class Hit(StrictModel):
    list_name: str  # "OFAC SDN", "EU Consolidated", "PEP", "AdverseMedia"
    score: float
    matched_field: str
    details: str


class KYCScreenerOutput(StrictModel):
    cleared: bool
    hits: list[Hit]


class KYCScreener(BaseAgent[KYCScreenerInput, KYCScreenerOutput]):
    name = "kyc_screener"
    description = "Screen an entity against sanctions, PEP, and adverse-media lists."
    InputModel = KYCScreenerInput
    OutputModel = KYCScreenerOutput

    async def execute_internal(
        self, payload: KYCScreenerInput, context: AgentContext
    ) -> KYCScreenerOutput:
        # TODO: query screening connector(s); normalize names; apply fuzzy match
        # thresholds; aggregate hits.
        raise NotImplementedError("KYCScreener.execute_internal is a scaffold stub.")
