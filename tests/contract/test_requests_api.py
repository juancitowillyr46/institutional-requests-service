def test_create_request_contract(client):
    token = client.post(
        "/api/v1/auth/token",
        json={"username": "root", "password": "secret"},
    ).json()["access_token"]

    response = client.post(
        "/api/v1/requests",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "external_id": "REQ-0001",
            "request_type": "TECHNICAL_SUPPORT",
            "requester_name": "Juan Perez",
            "requester_email": "juan@example.com",
            "description": "Problema de acceso",
            "priority": "HIGH",
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body["external_id"] == "REQ-0001"
    assert body["status"] == "RECEIVED"

