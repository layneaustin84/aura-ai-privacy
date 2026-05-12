"""CRM connector (Salesforce / HubSpot / Microsoft Dynamics)."""

from __future__ import annotations

from typing import Any, Protocol


class CRMConnector(Protocol):
    async def get_opportunity(self, opportunity_id: str) -> dict[str, Any]: ...

    async def get_account(self, account_id: str) -> dict[str, Any]: ...

    async def append_note(self, opportunity_id: str, note: str) -> None: ...
