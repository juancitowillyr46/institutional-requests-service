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


def test_create_request_rejects_invalid_payload(client):
    token = client.post(
        "/api/v1/auth/token",
        json={"username": "root", "password": "secret"},
    ).json()["access_token"]

    response = client.post(
        "/api/v1/requests",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "external_id": "",
            "request_type": "INVALID_TYPE",
            "requester_name": "",
            "requester_email": "not-an-email",
            "description": "",
            "priority": "INVALID_PRIORITY",
        },
    )

    assert response.status_code == 422


def test_get_request_returns_404_when_not_found(client):
    token = client.post(
        "/api/v1/auth/token",
        json={"username": "root", "password": "secret"},
    ).json()["access_token"]

    response = client.get(
        "/api/v1/requests/does-not-exist",
        headers={"Authorization": f"Bearer {token}"},
    )

    assert response.status_code == 404
    assert response.json()["error"]["code"] == "REQUEST_NOT_FOUND"
