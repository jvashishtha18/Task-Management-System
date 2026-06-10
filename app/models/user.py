from enum import Enum


class UserRole(str, Enum):
    ADMIN = "ADMIN"
    OWNER = "OWNER"
    TENANT = "TENANT"


class User:

    def __init__(
        self,
        username,
        email,
        password,
        role
    ):
        self.username = username
        self.email = email
        self.password = password
        self.role = role

    def to_dict(self):

        return {
            "username": self.username,
            "email": self.email,
            "password": self.password,
            "role": self.role
        }