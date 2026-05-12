"""Authorization guardrails. Configured once, enforced at every entry point."""

from __future__ import annotations

from dataclasses import dataclass

from fin_ops.core.errors import NotAuthorized


@dataclass(frozen=True)
class Principal:
    """Identity of the caller (human via plugin, or service via M2M token)."""

    subject: str
    roles: frozenset[str]
    entry_point: str  # "plugin" | "api"


# Role required to invoke each agent. Tighten in production.
_AGENT_ROLES: dict[str, frozenset[str]] = {
    "pitch_agent": frozenset({"analyst", "associate", "vp", "md"}),
    "earnings_reviewer": frozenset({"analyst", "research"}),
    "gl_reconciler": frozenset({"ops", "controller"}),
    "statement_auditor": frozenset({"ops", "auditor", "compliance"}),
    "comps_analyst": frozenset({"analyst", "associate"}),
    "kyc_screener": frozenset({"compliance", "ops"}),
    "deal_memo_drafter": frozenset({"associate", "vp", "md"}),
    "risk_monitor": frozenset({"risk", "compliance"}),
    "portfolio_summarizer": frozenset({"analyst", "pm", "ops"}),
    "compliance_checker": frozenset({"compliance"}),
}


def authorize(principal: Principal, agent_name: str) -> None:
    allowed = _AGENT_ROLES.get(agent_name)
    if allowed is None:
        raise NotAuthorized(f"Unknown agent: {agent_name}")
    if not (principal.roles & allowed):
        raise NotAuthorized(
            f"Principal {principal.subject!r} lacks any of {sorted(allowed)} for agent {agent_name!r}"
        )
