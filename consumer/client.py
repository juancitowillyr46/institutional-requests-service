from __future__ import annotations

import json
import uuid
from dataclasses import dataclass
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


@dataclass(frozen=True, slots=True)
class TokenResponse:
    access_token: str
    token_type: str
    expires_in: int


@dataclass(frozen=True, slots=True)
class ConsumerResult:
    status: str
    detail: str
    request_id: str | None = None
    token: str | None = None
    protected_status: int | None = None
    protected_body: dict[str, Any] | None = None


class ConsumerClient:
    def __init__(self, api_base_url: str, timeout_seconds: float) -> None:
        self._api_base_url = api_base_url.rstrip("/")
        self._timeout_seconds = timeout_seconds
        self._request_id = uuid.uuid4().hex[:8]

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

    def call_protected_endpoint(self, token: str) -> tuple[int, dict[str, Any]]:
        request = Request(
            f"{self._api_base_url}/api/v1/requests",
            headers={"Authorization": f"Bearer {token}", "X-Request-ID": self._request_id},
            method="GET",
        )

        with urlopen(request, timeout=self._timeout_seconds) as response:
            body = response.read().decode("utf-8")
            return response.status, json.loads(body)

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

        try:
            protected_status, protected_body = self.call_protected_endpoint(token_response.access_token)
        except HTTPError as exc:
            return ConsumerResult(
                status="error",
                detail=f"protected_request_failed:{exc.code}",
                request_id=self._request_id,
                token=token_response.access_token,
            )
        except URLError as exc:
            return ConsumerResult(
                status="error",
                detail=f"protected_connection_failed:{exc.reason}",
                request_id=self._request_id,
                token=token_response.access_token,
            )

        return ConsumerResult(
            status="ok",
            detail="consumer_completed",
            request_id=self._request_id,
            token=token_response.access_token,
            protected_status=protected_status,
            protected_body=protected_body,
        )
