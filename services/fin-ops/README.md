# Financial Operations Agents

A two-entry-point platform for ten financial-ops agents (pitches, comps,
earnings, reconciliations, statement audits, KYC, IC memos, risk, portfolio
summaries, compliance). Both entry points share one core, so business logic
lives in exactly one place.

## Entry points

1. **Interactive — Claude plugin (`ai-plugin.json`)** lets analysts call an
   agent directly from chat (`@PitchAgent`, `@EarningsReviewer`, ...). The
   plugin routes the user's intent to the same core that the API uses.
2. **Headless — Managed Agents API (`fin_ops.api.main:app`)** exposes
   `POST /agents/{name}/invoke` for schedulers, event streams, and
   machine-to-machine integrations.

Both paths go through `BaseAgent.invoke`, which enforces:

- Pydantic input/output validation
- Role-based authorization (`fin_ops.core.security.authorize`)
- Structured audit records (`fin_ops.core.audit`)
- PII / account-number masking before anything is logged
  (`fin_ops.core.masking`)

## Layout

```
services/fin-ops/
├── ai-plugin.json                 # Claude Cowork manifest skeleton
├── pyproject.toml
├── src/fin_ops/
│   ├── core/                      # base_agent, schemas, audit, masking,
│   │                              # logging, security, errors
│   ├── agents/                    # 10 agents, one file each
│   ├── connectors/                # Protocol stubs: market_data, crm, ocr,
│   │                              # object_store
│   └── api/                       # FastAPI app, routes, auth, webhooks
└── tests/                         # base agent smoke tests
```

## Agents

| Name | Purpose | Authorized roles |
| --- | --- | --- |
| `pitch_agent` | Pull comps, refresh deck | analyst / associate / vp / md |
| `earnings_reviewer` | Flag guidance changes | analyst / research |
| `gl_reconciler` | Match custodian → GL | ops / controller |
| `statement_auditor` | Math + consistency checks on PE/HF statements | ops / auditor / compliance |
| `comps_analyst` | Peer-set multiples | analyst / associate |
| `kyc_screener` | Sanctions / PEP / adverse-media | compliance / ops |
| `deal_memo_drafter` | Draft IC memo from CRM + docs | associate / vp / md |
| `risk_monitor` | Exposure vs limit policy | risk / compliance |
| `portfolio_summarizer` | Period-end performance | analyst / pm / ops |
| `compliance_checker` | Workflow vs policy bundle | compliance |

## Local development

```sh
cd services/fin-ops
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env

uvicorn fin_ops.api.main:app --reload
# In another shell:
curl http://localhost:8000/agents
```

A call into a stub agent returns HTTP 501 (`NotImplementedError`) — by design.
That's the signal to wire up the connector and fill in `execute_internal`.

## Production roadmap

1. **Connectors**: implement `MarketDataConnector`, `CRMConnector`,
   `OCRConnector`, `ObjectStoreConnector` against your vendor of choice and
   inject them into `AgentContext.connectors`.
2. **Runtime**: containerize and deploy `fin_ops.api.main:app` to ECS / EKS /
   Cloud Run. Front with API Gateway for M2M auth.
3. **Plugin**: replace the `REPLACE-ME` URLs in `ai-plugin.json`, generate a
   real OpenAPI from the FastAPI app, and register the manifest in the
   enterprise Claude console.

## Status

Scaffold only. Every `execute_internal` raises `NotImplementedError`. Use the
test in `tests/` as a starting point for behavioral tests.
