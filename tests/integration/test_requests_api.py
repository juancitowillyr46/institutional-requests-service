from tests.factories.requests import build_request_payload


def test_request_crud_flow(client):
    token = client.post(
        "/api/v1/auth/token",
        json={"username": "root", "password": "secret"},
    ).json()["access_token"]

    created = client.post(
        "/api/v1/requests",
        headers={"Authorization": f"Bearer {token}"},
        json=build_request_payload(2)
        | {
            "request_type": "INQUIRY",
            "requester_name": "Maria Gomez",
            "requester_email": "maria@example.com",
            "description": "Consulta general",
            "priority": "MEDIUM",
        },
    )
    assert created.status_code == 200
    request_id = created.json()["id"]

    fetched = client.get(
        f"/api/v1/requests/{request_id}",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert fetched.status_code == 200
    assert fetched.json()["external_id"] == "REQ-0002"

    listed = client.get(
        "/api/v1/requests",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert listed.status_code == 200
    assert listed.json()["meta"]["total"] >= 1

    updated = client.patch(
        f"/api/v1/requests/{request_id}/status",
        headers={"Authorization": f"Bearer {token}"},
        json={"status": "IN_PROGRESS"},
    )
    assert updated.status_code == 200
    assert updated.json()["status"] == "IN_PROGRESS"
