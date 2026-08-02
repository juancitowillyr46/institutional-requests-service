from tests.helpers.assertions import assert_error_code


def test_protected_routes_allow_valid_token(client):
    token_response = client.post(
        "/api/v1/auth/token",
        json={"username": "root", "password": "secret"},
    )
    token = token_response.json()["access_token"]

    response = client.get(
        "/api/v1/requests",
        headers={"Authorization": f"Bearer {token}"},
    )
    assert response.status_code == 200
    assert response.json()["meta"]["auth_subject"] == "root"
