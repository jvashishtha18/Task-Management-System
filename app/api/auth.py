# This file exposes endpoints.

from fastapi import APIRouter , HTTPException
from app.schemas.user_schema import (
    UserCreate
)
from app.schemas.auth_schema import (
    LoginRequest
)
from app.services.auth_service import (
    AuthService
)

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

service = AuthService()


@router.post("/register")
def register(
    payload: UserCreate
):

    return service.register(
        payload
    )


@router.post("/login")
def login(
    payload: LoginRequest
):

    token = service.login(
        payload.username,
        payload.password
    )

    return {
        "access_token":
            token,
        "token_type":
            "bearer"
    }
@router.post("/refresh")
def refresh_token(refresh_token: str):

    from app.core.security import decode_token, create_access_token

    payload = decode_token(refresh_token)

    if not payload:
        raise HTTPException(status_code=401, detail="Invalid refresh token")

    if payload.get("type") != "refresh":
        raise HTTPException(status_code=401, detail="Not a refresh token")

    new_access_token = create_access_token({
        "sub": payload["sub"],
        "role": payload["role"]
    })

    return {
        "access_token": new_access_token
    }