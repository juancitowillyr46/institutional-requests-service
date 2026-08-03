from __future__ import annotations

import json
import logging
import os
import sys
from pathlib import Path


class RequestContextFilter(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        if not hasattr(record, "request_id"):
            record.request_id = "-"
        if not hasattr(record, "component"):
            record.component = "-"
        if not hasattr(record, "service"):
            record.service = "institutional-requests-api"
        return True


class JsonLogFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        payload = {
            "timestamp": self.formatTime(record, self.datefmt),
            "level": record.levelname,
            "service": getattr(record, "service", "institutional-requests-api"),
            "component": getattr(record, "component", "-"),
            "request_id": getattr(record, "request_id", "-"),
            "message": record.getMessage(),
        }
        return json.dumps(payload, ensure_ascii=False)


def configure_logging() -> None:
    handlers: list[logging.Handler] = []

    stdout_handler = logging.StreamHandler(sys.stdout)
    stdout_handler.setFormatter(JsonLogFormatter())
    stdout_handler.addFilter(RequestContextFilter())
    handlers.append(stdout_handler)

    logs_dir = Path(os.getenv("LOG_DIR", "/tmp/institutional-requests/logs"))
    logs_dir.mkdir(parents=True, exist_ok=True)
    file_handler = logging.FileHandler(logs_dir / "api.log")
    file_handler.setFormatter(JsonLogFormatter())
    file_handler.addFilter(RequestContextFilter())
    handlers.append(file_handler)

    root_logger = logging.getLogger()
    root_logger.handlers.clear()
    for handler in handlers:
        root_logger.addHandler(handler)
    root_logger.setLevel(logging.INFO)
