from __future__ import annotations


def assert_error_code(response_json: dict, code: str) -> None:
    assert response_json["error"]["code"] == code


def assert_status_field(response_json: dict, status: str) -> None:
    assert response_json["status"] == status

