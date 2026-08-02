from __future__ import annotations

import logging
import uuid

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware


class CorrelationIdMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        request_id = request.headers.get("X-Request-ID") or uuid.uuid4().hex[:8]
        request.state.request_id = request_id

        logger = logging.getLogger("app.request")
        logger.info(
            "request_started method=%s path=%s",
            request.method,
            request.url.path,
            extra={"request_id": request_id, "component": "http"},
        )

        response = await call_next(request)
        response.headers["X-Request-ID"] = request_id

        logger.info(
            "request_finished method=%s path=%s status=%s",
            request.method,
            request.url.path,
            response.status_code,
            extra={"request_id": request_id, "component": "http"},
        )
        return response
