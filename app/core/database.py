# Singleton Pattern : to create only one MongoDB connection.
from pymongo import MongoClient
from app.core.config import (
    settings
)


class MongoConnection:

    _instance = None

    def __new__(cls):

        if cls._instance is None:

            cls._instance = super(
                MongoConnection,
                cls
            ).__new__(cls)

            cls._instance.client = (
                MongoClient(
                    settings.MONGO_URI
                )
            )

            cls._instance.db = (
                cls._instance.client[
                    settings.DATABASE_NAME
                ]
            )

        return cls._instance

    def get_database(self):
        return self.db
    
mongo_db = MongoConnection().get_database()