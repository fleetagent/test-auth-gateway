from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, EmailStr
from app.services.jwt import create_access_token, verify_token
from app.services.password import hash_password, verify_password

router = APIRouter()


class LoginRequest(BaseModel):
    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    expires_in: int = 3600


class RefreshRequest(BaseModel):
    refresh_token: str


@router.post("/login", response_model=TokenResponse)
async def login(body: LoginRequest):
    # In production, look up user from DB
    if body.email == "test@example.com" and verify_password(body.password, "$2b$12$mock"):
        token = create_access_token({"sub": body.email, "role": "user"})
        return TokenResponse(access_token=token)
    raise HTTPException(status_code=401, detail="Invalid credentials")


@router.post("/refresh", response_model=TokenResponse)
async def refresh(body: RefreshRequest):
    payload = verify_token(body.refresh_token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid refresh token")
    token = create_access_token({"sub": payload["sub"], "role": payload.get("role", "user")})
    return TokenResponse(access_token=token)


@router.post("/logout")
async def logout():
    return {"message": "Logged out"}
