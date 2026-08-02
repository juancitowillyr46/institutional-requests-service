def test_auth_token_contract(client):
    response = client.post(
        "/api/v1/auth/token",
        json={"username": "root", "password": "secret"},
    )
    assert response.status_code == 200
    body = response.json()
    assert set(body) == {"access_token", "token_type", "expires_in"}
    assert body["token_type"] == "Bearer"
    assert body["expires_in"] == 3600

