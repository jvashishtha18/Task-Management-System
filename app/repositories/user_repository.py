# Repository talks directly to MongoDB.
# operation perfomed
# Database logic stays in one place.
from app.core.database import mongo_db


class UserRepository:

    def __init__(self):
       self.collection = mongo_db.users

    def create_user(self,user):
        return self.collection.insert_one(
            user.to_dict()
        )

    def get_by_username(self, username):
        return self.collection.find_one(
            {
                "username": username
            }
        )

    def get_by_email(self,email):
        return self.collection.find_one(
            {
                "email": email
            }
        )