from app.core.database import mongo_db
from bson import ObjectId

class TenantRepository():

    def __init__(self):
        self.collection = mongo_db.tenants

    # def add(self, tenant):
    #     self.tenants[
    #         tenant.person_id
    #     ] = tenant

    # def get_by_id(self, tenant_id):
    #     return self.tenants.get(
    #         tenant_id
    #     )
    def create(self, tenant):
        return self.collection.insert_one(
            tenant.to_dict()
        )
    def get_by_id(self, tenant_id):
        return self.collection.find_one(
            {"_id": ObjectId(tenant_id)}
        )
    def get_all(self):
        return list(
            self.collection.find()
        )
    def update(self, tenant_id: str, data: dict):
        return self.collection.update_one(
            {"_id": ObjectId(tenant_id)},
            {"$set": data}
        )
    def delete( self, tenant_id):
        return self.collection.delete_one(
            {
                "_id": tenant_id
            }
        )

