from __future__ import annotations

import json
import logging
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from consumer.client import ConsumerClient
from consumer.config import get_settings
from consumer.logging import configure_logging


class ConsumerHTTPHandler(BaseHTTPRequestHandler):
    result = {"status": "starting", "detail": "consumer not started yet"}
    logger = logging.getLogger("consumer.http")

    def do_GET(self) -> None:  # noqa: N802
        body = json.dumps(self.result, ensure_ascii=False).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args) -> None:  # noqa: A003
        return


def _run_consumer() -> None:
    configure_logging()
    settings = get_settings()
    client = ConsumerClient(settings.api_base_url, settings.http_timeout_seconds)
    logging.getLogger("consumer.worker").info(
        "starting_consumer base_url=%s timeout=%.1f",
        settings.api_base_url,
        settings.http_timeout_seconds,
        extra={"component": "consumer"},
    )
    result = client.run(settings.root_username, settings.root_password)

    ConsumerHTTPHandler.result = {
        "status": result.status,
        "detail": result.detail,
        "request_id": result.request_id,
        "protected_status": result.protected_status,
        "protected_body": result.protected_body,
    }
    logging.getLogger("consumer.worker").info(
        "consumer_finished status=%s detail=%s",
        result.status,
        result.detail,
        extra={"component": "consumer"},
    )


def main() -> None:
    settings = get_settings()
    configure_logging()
    thread = threading.Thread(target=_run_consumer, daemon=True)
    thread.start()

    server = ThreadingHTTPServer(("0.0.0.0", settings.consumer_port), ConsumerHTTPHandler)
    server.serve_forever()


if __name__ == "__main__":
    main()
