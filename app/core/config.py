# Purpose:

# Load values from .env.

import os
from dotenv import load_dotenv

load_dotenv()
# Why create Settings?
# Cleaner and easier to maintain.
class Settings:
    APP_NAME = os.getenv(
        "APP_NAME",
        "Tenant Management System"
    )

    APP_VERSION = os.getenv(
        "APP_VERSION",
        "1.0.0"
    )

    MONGO_URI = os.getenv(
        "MONGO_URI"
    )

    DATABASE_NAME = os.getenv(
        "DATABASE_NAME"
    )
    SECRET_KEY = os.getenv("SECRET_KEY", "dev_secret")

    ALGORITHM = os.getenv("ALGORITHM")

    ACCESS_TOKEN_EXPIRE_MINUTES = int(
        os.getenv(
            "ACCESS_TOKEN_EXPIRE_MINUTES",
            60
        )
    )
    REFRESH_TOKEN_EXPIRE_DAYS = 7


settings = Settings()