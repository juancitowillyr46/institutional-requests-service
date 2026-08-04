from __future__ import annotations

import logging
import os
import socket
import time


logger = logging.getLogger(__name__)


def wait_for_host(host: str, port: int, timeout_seconds: int = 60) -> None:
    deadline = time.time() + timeout_seconds
    last_error: OSError | None = None

    while time.time() < deadline:
        try:
            with socket.create_connection((host, port), timeout=2):
                return
        except OSError as exc:
            last_error = exc
            time.sleep(2)

    raise TimeoutError(f"Timeout esperando {host}:{port}") from last_error


if __name__ == "__main__":
    host = os.getenv("DATABASE_HOST", "db")
    port = int(os.getenv("DATABASE_PORT", "5432"))
    timeout_seconds = int(os.getenv("DATABASE_WAIT_TIMEOUT", "60"))

    try:
        wait_for_host(host, port, timeout_seconds=timeout_seconds)
    except TimeoutError as exc:
        logger.error("%s", exc)
        raise SystemExit(1) from exc
