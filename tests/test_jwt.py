from app.services.jwt import create_access_token, verify_token


def test_create_and_verify_token():
    token = create_access_token({"sub": "user@example.com", "role": "admin"})
    payload = verify_token(token)
    assert payload is not None
    assert payload["sub"] == "user@example.com"
    assert payload["role"] == "admin"


def test_invalid_token_returns_none():
    assert verify_token("invalid.token.here") is None


def test_token_contains_expiry():
    token = create_access_token({"sub": "test"})
    payload = verify_token(token)
    assert "exp" in payload
