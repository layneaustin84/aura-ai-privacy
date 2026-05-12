"""Smoke tests for the shared core: validation, authorization, audit flow."""

from __future__ import annotations

import pytest

from fin_ops.core.base_agent import AgentContext, BaseAgent
from fin_ops.core.errors import NotAuthorized, ValidationFailed
from fin_ops.core.schemas import StrictModel
from fin_ops.core.security import Principal


class _Echo(StrictModel):
    value: int


class _EchoAgent(BaseAgent[_Echo, _Echo]):
    name = "pitch_agent"  # reuse an authorized role set
    description = "Test agent that echoes its input."
    InputModel = _Echo
    OutputModel = _Echo

    async def execute_internal(self, payload: _Echo, context: AgentContext) -> _Echo:
        return _Echo(value=payload.value * 2)


def _principal(roles: set[str]) -> Principal:
    return Principal(subject="tester", roles=frozenset(roles), entry_point="api")


@pytest.mark.asyncio
async def test_happy_path_returns_validated_output() -> None:
    agent = _EchoAgent()
    result = await agent.invoke({"value": 21}, AgentContext(_principal({"analyst"}), {}))
    assert result.output.value == 42
    assert result.invocation_id


@pytest.mark.asyncio
async def test_unauthorized_role_is_rejected() -> None:
    agent = _EchoAgent()
    with pytest.raises(NotAuthorized):
        await agent.invoke({"value": 1}, AgentContext(_principal({"intern"}), {}))


@pytest.mark.asyncio
async def test_invalid_input_is_rejected() -> None:
    agent = _EchoAgent()
    with pytest.raises(ValidationFailed):
        await agent.invoke({"value": "not-an-int"}, AgentContext(_principal({"analyst"}), {}))
