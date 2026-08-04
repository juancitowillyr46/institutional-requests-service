from __future__ import annotations

import logging
import os
import socket
from collections.abc import Callable

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse

from app.api.routes.auth import router as auth_router
from app.api.routes.requests import router as requests_router
from app.core.config import get_settings
from app.core.exceptions import invalid_credentials, unauthorized
from app.core.logging import configure_logging
from app.middleware.correlation_id import CorrelationIdMiddleware

settings = get_settings()
configure_logging()
logger = logging.getLogger("app.main")
PUBLIC_OPENAPI_PATHS = {"/api/v1/health", "/api/v1/health/ready", "/api/v1/auth/token"}


def create_app() -> FastAPI:
    application = FastAPI(title=settings.app_name)
    application.add_middleware(CorrelationIdMiddleware)
    application.include_router(auth_router, prefix=settings.api_prefix)
    application.include_router(requests_router, prefix=settings.api_prefix)
    application.openapi = _custom_openapi(application.openapi)  # type: ignore[method-assign]
    _register_exception_handlers(application)
    return application


def _custom_openapi(original_openapi: Callable[[], dict]) -> Callable[[], dict]:
    def generate_openapi() -> dict:
        if app.openapi_schema:
            return app.openapi_schema

        schema = original_openapi()
        schema.setdefault("components", {}).setdefault("securitySchemes", {})["BearerAuth"] = {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
        }
        for path, operations in schema.get("paths", {}).items():
            if path in PUBLIC_OPENAPI_PATHS:
                continue
            for operation in operations.values():
                if isinstance(operation, dict):
                    operation.setdefault("security", [{"BearerAuth": []}])
        app.openapi_schema = schema
        return app.openapi_schema

    return generate_openapi


def _register_exception_handlers(application: FastAPI) -> None:
    @application.exception_handler(HTTPException)
    def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:
        payload = exc.detail if isinstance(exc.detail, dict) else {"message": str(exc.detail)}
        request_id = getattr(getattr(request, "state", None), "request_id", "-")
        logger.warning(
            "http_exception status=%s code=%s",
            exc.status_code,
            payload.get("code", "UNKNOWN"),
            extra={"component": "errors", "request_id": request_id},
        )
        return JSONResponse(
            status_code=exc.status_code,
            content={"error": payload},
            headers=getattr(exc, "headers", None),
        )

    @application.exception_handler(Exception)
    def generic_exception_handler(request: Request, _: Exception) -> JSONResponse:
        request_id = getattr(getattr(request, "state", None), "request_id", "-")
        logger.exception(
            "unhandled_exception",
            extra={"component": "errors", "request_id": request_id},
        )
        return JSONResponse(status_code=500, content={"detail": "Internal Server Error"})

    @application.exception_handler(type(invalid_credentials()))
    def invalid_credentials_handler(_: Request, exc):
        return JSONResponse(status_code=exc.status_code, content={"error": exc.detail})

    @application.exception_handler(type(unauthorized()))
    def unauthorized_handler(_: Request, exc):
        return JSONResponse(status_code=exc.status_code, content={"error": exc.detail})


app = create_app()


@app.get("/api/v1/health")
def health() -> dict:
    logger.info("health_check_ok", extra={"component": "health", "request_id": "-"})
    return {"status": "ok"}


@app.get("/api/v1/health/ready")
def ready() -> dict:
    database_host = os.getenv("DATABASE_HOST", "db")
    database_port = int(os.getenv("DATABASE_PORT", "5432"))
    try:
        with socket.create_connection((database_host, database_port), timeout=2):
            pass
    except OSError as exc:
        logger.warning(
            "readiness_check_failed host=%s port=%s",
            database_host,
            database_port,
            extra={"component": "health", "request_id": "-"},
        )
        raise HTTPException(status_code=503, detail={"message": "PostgreSQL no disponible"}) from exc

    logger.info("readiness_check_ok", extra={"component": "health", "request_id": "-"})
    return {"status": "ready"}
