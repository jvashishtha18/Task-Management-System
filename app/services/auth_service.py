from app.core.security import (
    verify_password,
    create_access_token,
    create_refresh_token
)

from app.repositories.user_repository import UserRepository


class AuthService:

    def __init__(self):
        self.repo = UserRepository()

    def login(self, username, password):

        user = self.repo.get_by_username(username)

        if not user:
            raise Exception("User not found")

        if not verify_password(password, user["password"]):
            raise Exception("Invalid password")

        payload = {
            "sub": user["username"],
            "role": user["role"]
        }

        access_token = create_access_token(payload)
        refresh_token = create_refresh_token(payload)

        return {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "token_type": "bearer"
        }