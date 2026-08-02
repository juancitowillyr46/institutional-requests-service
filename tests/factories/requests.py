from __future__ import annotations


def build_request_payload(index: int = 1) -> dict[str, str]:
    suffix = f"{index:04d}"
    return {
        "external_id": f"REQ-{suffix}",
        "request_type": "TECHNICAL_SUPPORT",
        "requester_name": f"Usuario {index}",
        "requester_email": f"usuario{index}@example.com",
        "description": f"Solicitud {index}",
        "priority": "HIGH",
    }
