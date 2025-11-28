import os
from datetime import datetime

from fastapi import FastAPI, Depends, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from .auth import verify_token
from .gcp_clients import get_firestore_client, get_bigquery_client
from .llm import retrieve_relevant_chunks, generate_answer
from .models import QueryRequest, QueryResponse, Answer, UserContext

app = FastAPI(title="GCP LLM Documentation Assistant")

# CORS for local Streamlit dev
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DEMO_JWT_SECRET = os.getenv("DEMO_JWT_SECRET", "change-me")


def get_user_from_auth_header(
    authorization: str = Header(..., description="Bearer <token>"),
) -> UserContext:
    if not authorization.startswith("Bearer "):
        raise HTTPException(status_code=401, detail="Missing Bearer token")
    token = authorization.split(" ", 1)[1]
    payload = verify_token(token, DEMO_JWT_SECRET)
    return UserContext(user_id=payload.sub, email=payload.email)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/api/docs/query", response_model=QueryResponse)
def query_docs(
    request: QueryRequest,
    user: UserContext = Depends(get_user_from_auth_header),
) -> QueryResponse:
    # Retrieve and generate answer
    chunks = retrieve_relevant_chunks(request.query)
    answer_text = generate_answer(request.query, chunks)
    answer = Answer(answer=answer_text, sources=chunks)
    ts = datetime.utcnow()

    # Persist audit trail where possible
    fs = get_firestore_client()
    if fs is not None:
        fs.collection("doc_queries").add(
            {
                "user_id": user.user_id,
                "email": user.email,
                "query": request.query,
                "answer_preview": answer_text[:500],
                "timestamp": ts,
            }
        )

    bq = get_bigquery_client()
    if bq is not None:
        table_id = os.getenv("BQ_AUDIT_TABLE_ID")
        if table_id:
            errors = bq.insert_rows_json(
                table_id,
                [
                    {
                        "user_id": user.user_id,
                        "email": user.email,
                        "query": request.query,
                        "timestamp": ts.isoformat(),
                    }
                ],
            )
            if errors:
                #  Log but do not fail the request 
                print("BigQuery insert errors", errors)

    return QueryResponse(query=request.query, answer=answer, timestamp=ts)
