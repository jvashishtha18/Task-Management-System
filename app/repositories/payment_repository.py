from app.core.database import mongo_db

class PaymentRepository():

    def __init__(self):
        self.collection = mongo_db.payments
    def create(self, tenant):
        return self.collection.insert_one(
            tenant.to_dict()
        )