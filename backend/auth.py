from datetime import datetime, timedelta
from typing import Optional

import jwt
from fastapi import HTTPException, status
from pydantic import BaseModel


class TokenPayload(BaseModel):
    sub: str
    email: Optional[str] = None
    exp: int


def create_demo_token(subject: str, email: Optional[str], secret: str) -> str:
    """Create a short-lived demo JWT token.

    In a production system this would be replaced by Google Identity / OIDC
    verification, not local signing.
    """
    exp = datetime.utcnow() + timedelta(hours=1)
    payload = {"sub": subject, "email": email, "exp": int(exp.timestamp())}
    return jwt.encode(payload, secret, algorithm="HS256")


def verify_token(token: str, secret: str) -> TokenPayload:
    try:
        decoded = jwt.decode(token, secret, algorithms=["HS256"])
        return TokenPayload(**decoded)
    except jwt.ExpiredSignatureError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token expired",
        ) from exc
    except jwt.InvalidTokenError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token",
        ) from exc
