from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


class UserContext(BaseModel):
    user_id: str = Field(..., description="Opaque user identifier from IdP")
    email: Optional[str] = None


class QueryRequest(BaseModel):
    query: str
    user: UserContext


class Answer(BaseModel):
    answer: str
    sources: Optional[List[str]] = None


class QueryResponse(BaseModel):
    query: str
    answer: Answer
    timestamp: datetime
