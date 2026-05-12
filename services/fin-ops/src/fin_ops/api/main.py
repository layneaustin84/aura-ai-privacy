"""FastAPI application entry point. Run with: uvicorn fin_ops.api.main:app."""

from __future__ import annotations

from fastapi import FastAPI

from fin_ops.api.routes import router as agents_router
from fin_ops.core.logging import configure_logging


def create_app() -> FastAPI:
    configure_logging()
    app = FastAPI(
        title="Financial Operations Agents",
        version="0.1.0",
        description="Managed Agents API for headless invocation of fin-ops agents.",
    )

    @app.get("/healthz", tags=["health"])
    async def healthz() -> dict[str, str]:
        return {"status": "ok"}

    app.include_router(agents_router)
    return app


app = create_app()
