import os
import httpx
import streamlit as st

from datetime import datetime, timedelta
import jwt


BACKEND_URL = os.getenv("BACKEND_URL", "http://localhost:8000")

st.set_page_config(page_title="LLM Doc Assistant", layout="wide")

st.title("LLM Documentation Assistant (Demo)")

st.markdown(
    """This demo Streamlit app talks to a FastAPI backend that exposes a
    documentation Q&A endpoint. Authentication is simulated using a locally
    signed JWT token as a stand-in for Google Identity in a production
    deployment."""
)


def get_or_create_token() -> str:
    if "demo_token" in st.session_state:
        return st.session_state["demo_token"]

    secret = os.getenv("DEMO_JWT_SECRET", "change-me")
    exp = datetime.utcnow() + timedelta(hours=1)
    payload = {"sub": "demo-user", "email": "demo@example.com", "exp": int(exp.timestamp())}
    token = jwt.encode(payload, secret, algorithm="HS256")
    st.session_state["demo_token"] = token
    return token


token = get_or_create_token()

with st.sidebar:
    st.subheader("Authentication")
    st.text_area("Current JWT Token", token, height=150)
    backend_url = st.text_input("Backend URL", BACKEND_URL)

query = st.text_input("Ask a question about the docs:")

if st.button("Submit") and query:
    with st.spinner("Querying backend..."):
        try:
            client = httpx.Client(timeout=30.0)
            response = client.post(
                f"{backend_url}/api/docs/query",
                headers={"Authorization": f"Bearer {token}"},
                json={
                    "query": query,
                    "user": {"user_id": "demo-user", "email": "demo@example.com"},
                },
            )
            response.raise_for_status()
            data = response.json()
        except Exception as exc:
            st.error(f"Request failed: {exc}")
        else:
            st.subheader("Answer")
            st.write(data["answer"]["answer"])
            st.subheader("Context snippets")
            for idx, snippet in enumerate(data["answer"].get("sources", []), start=1):
                st.markdown(f"**Snippet {idx}:** {snippet}")
