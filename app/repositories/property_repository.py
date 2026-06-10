from app.core.database import mongo_db
from bson import ObjectId

class PropertyRepository:

    def __init__(self):
        self.collection = mongo_db.properties

    def create(self, property_obj):
        return self.collection.insert_one(
            property_obj.to_dict()
        )

    def get_all(self):
        return list(
            self.collection.find()
        )

    def get_by_id(self, property_id):
        return self.collection.find_one(
            {
                "_id": ObjectId(property_id)
            }
        )

    def update(self, property_id, data):

        return self.collection.update_one(
            {
                "_id": ObjectId(property_id)
            },
            {
                "$set": data
            }
        )

    def delete(self, property_id):

        return self.collection.delete_one(
            {
                "_id": ObjectId(property_id)
            }
        )