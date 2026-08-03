from __future__ import annotations

import json
import uuid
from time import perf_counter
from dataclasses import asdict, dataclass
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


@dataclass(frozen=True, slots=True)
class TokenResponse:
    access_token: str
    token_type: str
    expires_in: int


@dataclass(frozen=True, slots=True)
class BatchItemResult:
    external_id: str
    create_status: int | None = None
    create_body: dict[str, Any] | None = None
    status_status: int | None = None
    status_body: dict[str, Any] | None = None
    error: str | None = None
    attempts: int = 0
    duration_ms: float | None = None


@dataclass(frozen=True, slots=True)
class ConsumerResult:
    status: str
    detail: str
    request_id: str | None = None
    token: str | None = None
    items: list[dict[str, Any]] | None = None


@dataclass(frozen=True, slots=True)
class ConsumerRequestSpec:
    external_id: str
    request_type: str
    requester_name: str
    requester_email: str
    description: str
    priority: str


class ConsumerClient:
    def __init__(self, api_base_url: str, timeout_seconds: float, max_retries: int = 2) -> None:
        self._api_base_url = api_base_url.rstrip("/")
        self._timeout_seconds = timeout_seconds
        self._max_retries = max_retries
        self._request_id = uuid.uuid4().hex[:8]
        self._batch = [
            ConsumerRequestSpec(
                external_id="CONS-001",
                request_type="TECHNICAL_SUPPORT",
                requester_name="Consumer One",
                requester_email="consumer.one@example.com",
                description="Solicitud de prueba uno",
                priority="HIGH",
            ),
            ConsumerRequestSpec(
                external_id="CONS-002",
                request_type="INFORMATION",
                requester_name="Consumer Two",
                requester_email="consumer.two@example.com",
                description="Solicitud de prueba dos",
                priority="MEDIUM",
            ),
            ConsumerRequestSpec(
                external_id="CONS-003",
                request_type="INQUIRY",
                requester_name="Consumer Three",
                requester_email="consumer.three@example.com",
                description="Solicitud de prueba tres",
                priority="LOW",
            ),
        ]

    def _request_json(self, request: Request) -> tuple[int, dict[str, Any]]:
        with urlopen(request, timeout=self._timeout_seconds) as response:
            body = response.read().decode("utf-8")
            return response.status, json.loads(body)

    def _should_retry(self, error: Exception) -> bool:
        if isinstance(error, URLError):
            return True
        if isinstance(error, HTTPError):
            return error.code >= 500
        return False

    def _call_with_retries(self, request: Request) -> tuple[int, dict[str, Any]]:
        last_error: Exception | None = None
        attempts = self._max_retries + 1
        for attempt in range(1, attempts + 1):
            started_at = perf_counter()
            try:
                status, body = self._request_json(request)
                duration_ms = round((perf_counter() - started_at) * 1000, 2)
                print(
                    json.dumps(
                        {
                            "level": "INFO",
                            "service": "institutional-requests-consumer",
                            "component": "consumer",
                            "request_id": self._request_id,
                            "method": request.get_method(),
                            "endpoint": request.full_url,
                            "status": status,
                            "duration_ms": duration_ms,
                            "attempt": attempt,
                            "error": None,
                        },
                        ensure_ascii=False,
                    )
                )
                return status, body
            except (HTTPError, URLError) as exc:
                last_error = exc
                duration_ms = round((perf_counter() - started_at) * 1000, 2)
                print(
                    json.dumps(
                        {
                            "level": "WARNING" if attempt < attempts and self._should_retry(exc) else "ERROR",
                            "service": "institutional-requests-consumer",
                            "component": "consumer",
                            "request_id": self._request_id,
                            "method": request.get_method(),
                            "endpoint": request.full_url,
                            "status": getattr(exc, "code", None),
                            "duration_ms": duration_ms,
                            "attempt": attempt,
                            "error": f"{type(exc).__name__}:{getattr(exc, 'reason', getattr(exc, 'code', 'unknown'))}",
                        },
                        ensure_ascii=False,
                    )
                )
                if not self._should_retry(exc) or attempt == attempts:
                    raise
        assert last_error is not None
        raise last_error

    def obtain_token(self, username: str, password: str) -> TokenResponse:
        payload = json.dumps({"username": username, "password": password}).encode("utf-8")
        request = Request(
            f"{self._api_base_url}/api/v1/auth/token",
            data=payload,
            headers={"Content-Type": "application/json", "X-Request-ID": self._request_id},
            method="POST",
        )

        with urlopen(request, timeout=self._timeout_seconds) as response:
            data = json.loads(response.read().decode("utf-8"))
            return TokenResponse(
                access_token=data["access_token"],
                token_type=data.get("token_type", "Bearer"),
                expires_in=int(data.get("expires_in", 0)),
            )

    def create_request(self, token: str, payload: ConsumerRequestSpec) -> tuple[int, dict[str, Any]]:
        body = json.dumps(asdict(payload)).encode("utf-8")
        request = Request(
            f"{self._api_base_url}/api/v1/requests",
            data=body,
            headers={
                "Authorization": f"Bearer {token}",
                "Content-Type": "application/json",
                "X-Request-ID": self._request_id,
            },
            method="POST",
        )
        return self._call_with_retries(request)

    def fetch_request_status(self, token: str, request_id: str) -> tuple[int, dict[str, Any]]:
        request = Request(
            f"{self._api_base_url}/api/v1/requests/{request_id}",
            headers={"Authorization": f"Bearer {token}", "X-Request-ID": self._request_id},
            method="GET",
        )
        return self._call_with_retries(request)

    def run(self, username: str, password: str) -> ConsumerResult:
        try:
            token_response = self.obtain_token(username, password)
        except HTTPError as exc:
            return ConsumerResult(
                status="error",
                detail=f"authentication_failed:{exc.code}",
                request_id=self._request_id,
            )
        except URLError as exc:
            return ConsumerResult(
                status="error",
                detail=f"auth_connection_failed:{exc.reason}",
                request_id=self._request_id,
            )

        results: list[dict[str, Any]] = []
        for spec in self._batch:
            item_result = BatchItemResult(external_id=spec.external_id)
            item_started = perf_counter()
            try:
                create_status, create_body = self.create_request(token_response.access_token, spec)
                item_result = BatchItemResult(
                    external_id=spec.external_id,
                    create_status=create_status,
                    create_body=create_body,
                    attempts=1,
                )
                request_id = create_body.get("id")
                if request_id:
                    status_status, status_body = self.fetch_request_status(token_response.access_token, request_id)
                    item_result = BatchItemResult(
                        external_id=spec.external_id,
                        create_status=create_status,
                        create_body=create_body,
                        status_status=status_status,
                        status_body=status_body,
                        attempts=1,
                    )
            except HTTPError as exc:
                item_result = BatchItemResult(
                    external_id=spec.external_id,
                    error=f"http_error:{exc.code}",
                )
            except URLError as exc:
                item_result = BatchItemResult(
                    external_id=spec.external_id,
                    error=f"connection_error:{exc.reason}",
                )
            item_result = BatchItemResult(
                external_id=item_result.external_id,
                create_status=item_result.create_status,
                create_body=item_result.create_body,
                status_status=item_result.status_status,
                status_body=item_result.status_body,
                error=item_result.error,
                attempts=item_result.attempts,
                duration_ms=round((perf_counter() - item_started) * 1000, 2),
            )

            results.append(
                {
                    "external_id": item_result.external_id,
                    "create_status": item_result.create_status,
                    "status_status": item_result.status_status,
                    "error": item_result.error,
                    "duration_ms": item_result.duration_ms,
                }
            )

        return ConsumerResult(
            status="ok",
            detail="consumer_completed",
            request_id=self._request_id,
            token=token_response.access_token,
            items=results,
        )
