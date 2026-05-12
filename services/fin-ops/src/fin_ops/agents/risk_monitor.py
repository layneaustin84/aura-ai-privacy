"""RiskMonitor: evaluates portfolio exposures against limit policies."""

from __future__ import annotations

from fin_ops.core.base_agent import AgentContext, BaseAgent
from fin_ops.core.schemas import Money, StrictModel


class RiskMonitorInput(StrictModel):
    portfolio_id: str
    policy_id: str
    as_of: str  # ISO datetime


class LimitBreach(StrictModel):
    limit_name: str
    threshold: Money | float
    observed: Money | float
    severity: str  # "warn" | "breach"


class RiskMonitorOutput(StrictModel):
    portfolio_id: str
    breaches: list[LimitBreach]
    clean: bool


class RiskMonitor(BaseAgent[RiskMonitorInput, RiskMonitorOutput]):
    name = "risk_monitor"
    description = "Check portfolio exposures against the configured limit policy."
    InputModel = RiskMonitorInput
    OutputModel = RiskMonitorOutput

    async def execute_internal(
        self, payload: RiskMonitorInput, context: AgentContext
    ) -> RiskMonitorOutput:
        # TODO: load positions snapshot; pull policy from object_store; evaluate
        # gross/net exposure, concentration, VaR vs. thresholds.
        raise NotImplementedError("RiskMonitor.execute_internal is a scaffold stub.")
