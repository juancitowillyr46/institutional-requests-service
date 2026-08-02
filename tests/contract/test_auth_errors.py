def test_auth_error_contract(client):
    response = client.post(
        "/api/v1/auth/token",
        json={"username": "root", "password": "wrong"},
    )
    assert response.status_code == 401
    assert response.json()["error"]["code"] == "AUTH_INVALID_CREDENTIALS"

