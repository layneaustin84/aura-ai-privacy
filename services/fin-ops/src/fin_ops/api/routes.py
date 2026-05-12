"""Agent invocation endpoints for the Managed Agents API."""

from __future__ import annotations

from typing import Any

from fastapi import APIRouter, Depends, HTTPException, status

from fin_ops.agents import AGENT_REGISTRY
from fin_ops.api.auth import authenticate
from fin_ops.api.webhooks import notify
from fin_ops.core.base_agent import AgentContext
from fin_ops.core.errors import NotAuthorized, ValidationFailed
from fin_ops.core.security import Principal

router = APIRouter(prefix="/agents", tags=["agents"])


@router.get("")
async def list_agents() -> list[dict[str, str]]:
    return [
        {"name": agent.name, "description": agent.description}
        for agent in AGENT_REGISTRY.values()
    ]


@router.post("/{agent_name}/invoke")
async def invoke_agent(
    agent_name: str,
    payload: dict[str, Any],
    principal: Principal = Depends(authenticate),
) -> dict[str, Any]:
    agent = AGENT_REGISTRY.get(agent_name)
    if agent is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Unknown agent.")

    context = AgentContext(principal=principal, connectors={})  # wire in real connectors

    try:
        result = await agent.invoke(payload, context)
    except NotAuthorized as exc:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(exc)) from exc
    except ValidationFailed as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY, detail=str(exc)
        ) from exc
    except NotImplementedError as exc:
        await notify("agent.stub", {"agent": agent_name})
        raise HTTPException(
            status_code=status.HTTP_501_NOT_IMPLEMENTED, detail=str(exc)
        ) from exc

    await notify(
        "agent.invocation.ok",
        {"agent": agent_name, "invocation_id": result.invocation_id},
    )
    return {
        "invocation_id": result.invocation_id,
        "output": result.output.model_dump(mode="json"),
    }
