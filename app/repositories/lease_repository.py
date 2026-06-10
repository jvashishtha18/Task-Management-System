from bson import ObjectId
from app.core.database import mongo_db


class LeaseRepository:

    def __init__(self):
        self.collection = mongo_db.leases

    def create(self, lease):
        return self.collection.insert_one(lease)

    def get_all(self):
        return list(
            self.collection.find()
        )

    def get_by_id(self, lease_id):

        return self.collection.find_one(
            {
                "_id": ObjectId(lease_id)
            }
        )

    def update(self, lease_id, data):

        return self.collection.update_one(
            {
                "_id": ObjectId(lease_id)
            },
            {
                "$set": data
            }
        )

    def delete(self, lease_id):

        return self.collection.delete_one(
            {
                "_id": ObjectId(lease_id)
            }
        )