"""M2M auth for the Managed Agents API.

Placeholder: real deployments should validate a JWT or mTLS identity and map
the principal to the role set defined in fin_ops.core.security.
"""

from __future__ import annotations

import os

from fastapi import Header, HTTPException, status

from fin_ops.core.security import Principal


async def authenticate(
    authorization: str | None = Header(default=None),
    x_actor: str | None = Header(default=None, alias="X-Actor"),
    x_roles: str | None = Header(default=None, alias="X-Roles"),
) -> Principal:
    expected = os.getenv("FIN_OPS_API_TOKEN")
    if not expected:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="FIN_OPS_API_TOKEN is not configured.",
        )
    if authorization != f"Bearer {expected}":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token.")
    if not x_actor or not x_roles:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="X-Actor and X-Roles headers are required.",
        )
    return Principal(
        subject=x_actor,
        roles=frozenset(r.strip() for r in x_roles.split(",") if r.strip()),
        entry_point="api",
    )
