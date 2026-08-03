from __future__ import annotations

import logging
import uuid
from time import perf_counter

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware


class CorrelationIdMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        request_id = request.headers.get("X-Request-ID") or uuid.uuid4().hex[:8]
        request.state.request_id = request_id

        logger = logging.getLogger("app.request")
        started_at = perf_counter()
        logger.info(
            "request_started method=%s path=%s",
            request.method,
            request.url.path,
            extra={"request_id": request_id, "component": "http"},
        )

        response = await call_next(request)
        response.headers["X-Request-ID"] = request_id
        duration_ms = round((perf_counter() - started_at) * 1000, 2)

        logger.info(
            "request_finished method=%s path=%s status=%s duration_ms=%.2f",
            request.method,
            request.url.path,
            response.status_code,
            duration_ms,
            extra={"request_id": request_id, "component": "http"},
        )
        return response
