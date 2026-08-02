from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ConsumerSettings:
    api_base_url: str
    consumer_port: int
    root_username: str
    root_password: str
    http_timeout_seconds: float


def get_settings() -> ConsumerSettings:
    return ConsumerSettings(
        api_base_url=os.getenv("API_BASE_URL", "http://api:8000").rstrip("/"),
        consumer_port=int(os.getenv("CONSUMER_PORT", "8001")),
        root_username=os.getenv("ROOT_USERNAME", "root"),
        root_password=os.getenv("ROOT_PASSWORD", "change-me"),
        http_timeout_seconds=float(os.getenv("CONSUMER_HTTP_TIMEOUT", "5")),
    )
