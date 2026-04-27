from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr

router = APIRouter()


class CreateUserRequest(BaseModel):
    email: EmailStr
    password: str
    name: str


class UserResponse(BaseModel):
    id: str
    email: str
    name: str
    role: str = "user"


@router.post("/", response_model=UserResponse, status_code=201)
async def create_user(body: CreateUserRequest):
    return UserResponse(id="usr_001", email=body.email, name=body.name)


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: str):
    return UserResponse(id=user_id, email="user@example.com", name="Test User")


@router.delete("/{user_id}", status_code=204)
async def delete_user(user_id: str):
    pass
