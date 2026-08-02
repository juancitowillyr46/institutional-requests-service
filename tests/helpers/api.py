from __future__ import annotations


def auth_headers(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}


def request_payload(
    *,
    external_id: str,
    request_type: str = "TECHNICAL_SUPPORT",
    requester_name: str = "Juan Perez",
    requester_email: str = "juan@example.com",
    description: str = "Problema de acceso",
    priority: str = "HIGH",
) -> dict[str, str]:
    return {
        "external_id": external_id,
        "request_type": request_type,
        "requester_name": requester_name,
        "requester_email": requester_email,
        "description": description,
        "priority": priority,
    }

