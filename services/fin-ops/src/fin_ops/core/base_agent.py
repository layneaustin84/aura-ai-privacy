"""Base agent class. Single source of truth for plugin and API invocations.

Each concrete agent defines:
  - name: identifier used in routing, audit, and authorization.
  - InputModel / OutputModel: Pydantic schemas for runtime validation.
  - execute_internal(): the business logic. Connectors are injected via context.

The orchestration (validation, authorization, audit, masking) lives here so it
behaves identically whether the call originates from the Claude plugin or the
Managed Agents API.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any, ClassVar, Generic, TypeVar

from pydantic import BaseModel, ValidationError

from fin_ops.core.audit import record_failure, record_start, record_success
from fin_ops.core.errors import ValidationFailed
from fin_ops.core.logging import get_logger
from fin_ops.core.security import Principal, authorize

TInput = TypeVar("TInput", bound=BaseModel)
TOutput = TypeVar("TOutput", bound=BaseModel)


@dataclass
class AgentContext:
    """Runtime context passed to execute_internal."""

    principal: Principal
    connectors: dict[str, Any]  # name -> connector instance


@dataclass
class AgentResult(Generic[TOutput]):
    invocation_id: str
    output: TOutput


class BaseAgent(ABC, Generic[TInput, TOutput]):
    name: ClassVar[str]
    description: ClassVar[str]
    InputModel: ClassVar[type[BaseModel]]
    OutputModel: ClassVar[type[BaseModel]]

    def __init__(self) -> None:
        self._log = get_logger(f"fin_ops.agents.{self.name}")

    async def invoke(
        self,
        raw_payload: dict[str, Any],
        context: AgentContext,
    ) -> AgentResult[TOutput]:
        authorize(context.principal, self.name)
        record = record_start(
            agent=self.name,
            actor=context.principal.subject,
            entry_point=context.principal.entry_point,
            payload=raw_payload,
        )
        try:
            try:
                payload = self.InputModel.model_validate(raw_payload)
            except ValidationError as exc:
                raise ValidationFailed(str(exc)) from exc

            output = await self.execute_internal(payload, context)  # type: ignore[arg-type]

            try:
                self.OutputModel.model_validate(output.model_dump())
            except ValidationError as exc:
                raise ValidationFailed(f"Output validation failed: {exc}") from exc

            record_success(record, output.model_dump())
            return AgentResult(invocation_id=record.invocation_id, output=output)
        except Exception as exc:
            record_failure(record, exc)
            raise

    @abstractmethod
    async def execute_internal(self, payload: TInput, context: AgentContext) -> TOutput:
        """Business logic. Implementations should call injected connectors only."""
