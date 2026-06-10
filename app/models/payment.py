from app.interfaces.payment_interface import PaymentProcessor
from datetime import datetime

class Payment(PaymentProcessor):

    payment_count = 0

    def __init__(
            self,
            tenant,
            amount):

        self.tenant = tenant
        self.amount = amount
        self.payment_date = datetime.now()

    # def process_payment(self, amount):
    #     print(
    #         f"Processing ₹{amount}"
    #     )
    # @classmethod
    # def total_payments(cls):
    #     return cls.payment_count

    # @staticmethod
    # def validate(amount):
    #     return amount > 0

    def to_dict(self):

        return {
            "tenant_id": self.tenant_id,
            "amount": self.amount,
            "payment_date": self.payment_date
        }
