"""FastAPI application entry point."""

import logging
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.config import get_settings
from app.schemas import ValidationRequest, ValidationResponse

logger = logging.getLogger(__name__)
settings = get_settings()


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    """Application lifecycle hook; settings are validated before serving."""
    yield


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    lifespan=lifespan,
)


@app.get("/health", tags=["operations"])
async def health_check() -> dict[str, str]:
    """Return process-level health status for container orchestration."""
    return {"status": "healthy"}


@app.get("/info", tags=["operations"])
async def application_info() -> dict[str, str]:
    """Expose non-sensitive application metadata."""
    return {
        "name": settings.app_name,
        "version": settings.app_version,
        "environment": settings.app_environment,
    }


@app.post(
    f"{settings.api_prefix}/validate",
    response_model=ValidationResponse,
    tags=["validation"],
)
async def validate_payload(payload: ValidationRequest) -> ValidationResponse:
    """Validate a sample customer order payload."""
    return ValidationResponse(
        accepted=True,
        customer_id=payload.customer_id,
        quantity=payload.quantity,
    )


@app.exception_handler(Exception)
async def unexpected_exception_handler(
    _: Request, _exc: Exception
) -> JSONResponse:
    """Return a generic error without exposing internal exception details."""
    # Keep diagnostic details in server logs, never in the HTTP response.
    logger.exception("Unhandled application exception")
    return JSONResponse(
        status_code=500,
        content={"detail": "An unexpected server error occurred."},
    )
