"""All financial operations agents. The registry below is the single source of
truth consumed by both the Claude plugin manifest and the Managed Agents API."""

from fin_ops.agents.comps_analyst import CompsAnalyst
from fin_ops.agents.compliance_checker import ComplianceChecker
from fin_ops.agents.deal_memo_drafter import DealMemoDrafter
from fin_ops.agents.earnings_reviewer import EarningsReviewer
from fin_ops.agents.gl_reconciler import GLReconciler
from fin_ops.agents.kyc_screener import KYCScreener
from fin_ops.agents.pitch_agent import PitchAgent
from fin_ops.agents.portfolio_summarizer import PortfolioSummarizer
from fin_ops.agents.risk_monitor import RiskMonitor
from fin_ops.agents.statement_auditor import StatementAuditor
from fin_ops.core.base_agent import BaseAgent

AGENT_CLASSES: list[type[BaseAgent]] = [
    PitchAgent,
    EarningsReviewer,
    GLReconciler,
    StatementAuditor,
    CompsAnalyst,
    KYCScreener,
    DealMemoDrafter,
    RiskMonitor,
    PortfolioSummarizer,
    ComplianceChecker,
]

AGENT_REGISTRY: dict[str, BaseAgent] = {cls.name: cls() for cls in AGENT_CLASSES}

__all__ = ["AGENT_CLASSES", "AGENT_REGISTRY"]
