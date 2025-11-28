from backend.auth import create_demo_token, verify_token


def test_token_roundtrip():
    secret = "test-secret"
    token = create_demo_token("user-123", "user@example.com", secret)
    payload = verify_token(token, secret)
    assert payload.sub == "user-123"
    assert payload.email == "user@example.com"
