from __future__ import annotations

import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

from consumer.client import ConsumerClient
from consumer.config import get_settings


class ConsumerHTTPHandler(BaseHTTPRequestHandler):
    result = {"status": "starting", "detail": "consumer not started yet"}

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
    settings = get_settings()
    client = ConsumerClient(settings.api_base_url, settings.http_timeout_seconds)
    result = client.run(settings.root_username, settings.root_password)

    ConsumerHTTPHandler.result = {
        "status": result.status,
        "detail": result.detail,
        "protected_status": result.protected_status,
        "protected_body": result.protected_body,
    }


def main() -> None:
    settings = get_settings()
    thread = threading.Thread(target=_run_consumer, daemon=True)
    thread.start()

    server = HTTPServer(("0.0.0.0", settings.consumer_port), ConsumerHTTPHandler)
    server.serve_forever()


if __name__ == "__main__":
    main()
