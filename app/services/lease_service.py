from app.models.lease import Lease

from app.repositories.lease_repository import (
    LeaseRepository
)

from app.repositories.property_repository import (
    PropertyRepository
)


class LeaseService:

    def __init__(self):

        self.repo = LeaseRepository()

        self.property_repo = (
            PropertyRepository()
        )

    def create_lease(self, payload):

        property_data = (
            self.property_repo.get_by_id(
                payload.property_id
            )
        )

        if not property_data:
            raise Exception(
                "Property not found"
            )

        if property_data.get(
            "is_occupied"
        ):
            raise Exception(
                "Property already occupied"
            )

        lease = Lease(
            tenant_id=payload.tenant_id,
            property_id=payload.property_id,
            start_date=str(
                payload.start_date
            ),
            end_date=str(
                payload.end_date
            ),
            monthly_rent=payload.monthly_rent,
            security_deposit=payload.security_deposit
        )

        result = self.repo.create(
            lease.to_dict()
        )

        self.property_repo.update(
            payload.property_id,
            {
                "tenant_id":
                    payload.tenant_id,
                "is_occupied":
                    True
            }
        )

        return str(
            result.inserted_id
        )

    def get_all_leases(self):

        data = self.repo.get_all()

        for item in data:
            item["_id"] = str(item["_id"])

        return data

    def terminate_lease(
        self,
        lease_id
    ):

        lease = (
            self.repo.get_by_id(
                lease_id
            )
        )

        if not lease:
            raise Exception(
                "Lease not found"
            )

        self.repo.update(
            lease_id,
            {
                "status":
                    "TERMINATED"
            }
        )

        self.property_repo.update(
            lease["property_id"],
            {
                "tenant_id": None,
                "is_occupied": False
            }
        )