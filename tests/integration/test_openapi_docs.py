def test_openapi_schema_is_available(client):
    response = client.get("/openapi.json")
    assert response.status_code == 200
    body = response.json()
    assert body["info"]["title"] == "institutional-requests-service"


def test_swagger_ui_is_available(client):
    response = client.get("/docs")
    assert response.status_code == 200
