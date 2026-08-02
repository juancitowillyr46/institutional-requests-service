def test_request_id_is_propagated_in_api_responses(client):
    response = client.get("/api/v1/requests")
    assert response.status_code == 401
    assert response.headers["x-request-id"]


def test_request_id_header_can_be_supplied_and_echoed(client):
    response = client.get("/api/v1/health", headers={"X-Request-ID": "abcd1234"})
    assert response.status_code == 200
    assert response.headers["x-request-id"] == "abcd1234"
