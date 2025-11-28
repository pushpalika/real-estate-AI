from backend.models import UserContext, QueryRequest


def test_models_create():
    user = UserContext(user_id="u1", email="u1@example.com")
    req = QueryRequest(query="What is this system?", user=user)
    assert req.user.user_id == "u1"
