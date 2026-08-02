def test_protected_routes_require_token(client):
    response = client.get("/api/v1/requests")
    assert response.status_code == 401
    assert response.json()["error"]["code"] == "AUTH_UNAUTHORIZED"

