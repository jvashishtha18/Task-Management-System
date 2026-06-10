from app.repositories.payment_repository import (
    PaymentRepository
)

class PaymentService:

    def __init__(self):

        self.repository = (
            PaymentRepository()
        )

    def make_payment(
        self,
        payment
    ):

        if payment.amount <= 0:

            raise Exception(
                "Invalid Amount"
            )

        self.repository.create(
            payment
        )