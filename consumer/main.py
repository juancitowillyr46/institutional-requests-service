from __future__ import annotations

import json
import os
import threading
import time
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.error import URLError
from urllib.request import urlopen


def poll_api(api_url: str, interval_seconds: int = 10) -> None:
    while True:
        try:
            with urlopen(f"{api_url}/api/v1/health", timeout=5) as response:
                response.read()
        except URLError:
            pass
        time.sleep(interval_seconds)


class ConsumerHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:  # noqa: N802
        body = json.dumps({"status": "consumer-ready"}).encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format: str, *args) -> None:  # noqa: A003
        return


def main() -> None:
    api_url = os.getenv("API_BASE_URL", "http://api:8000")
    consumer_port = int(os.getenv("CONSUMER_PORT", "8001"))

    thread = threading.Thread(target=poll_api, args=(api_url,), daemon=True)
    thread.start()

    server = HTTPServer(("0.0.0.0", consumer_port), ConsumerHandler)
    server.serve_forever()


if __name__ == "__main__":
    main()
