from pydantic import BaseModel
from app.models.user import UserRole


class UserCreate(BaseModel):
    username: str
    email: str
    password: str
    role: UserRole


class UserResponse(BaseModel):
    username: str
    email: str
    role: UserRole