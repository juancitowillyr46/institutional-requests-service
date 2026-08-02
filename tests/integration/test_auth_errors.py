def test_unauthorized_error_contract(client):
    response = client.get("/api/v1/requests")
    assert response.status_code == 401
    assert response.json()["error"]["code"] == "AUTH_UNAUTHORIZED"

