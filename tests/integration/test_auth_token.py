from tests.helpers.assertions import assert_error_code


def test_auth_token_success_and_failure(client):
    ok = client.post(
        "/api/v1/auth/token",
        json={"username": "root", "password": "secret"},
    )
    assert ok.status_code == 200
    token = ok.json()["access_token"]
    assert token

    bad = client.post(
        "/api/v1/auth/token",
        json={"username": "root", "password": "wrong"},
    )
    assert bad.status_code == 401
    assert_error_code(bad.json(), "AUTH_INVALID_CREDENTIALS")
