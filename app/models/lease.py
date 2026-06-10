from enum import Enum


class LeaseStatus(str, Enum):
    ACTIVE = "ACTIVE"
    EXPIRED = "EXPIRED"
    TERMINATED = "TERMINATED"


class Lease:

    def __init__(
        self,
        tenant_id,
        property_id,
        start_date,
        end_date,
        monthly_rent,
        security_deposit
    ):
        self.tenant_id = tenant_id
        self.property_id = property_id
        self.start_date = start_date
        self.end_date = end_date
        self.monthly_rent = monthly_rent
        self.security_deposit = security_deposit
        self.status = LeaseStatus.ACTIVE.value

    def to_dict(self):

        return {
            "tenant_id": self.tenant_id,
            "property_id": self.property_id,
            "start_date": self.start_date,
            "end_date": self.end_date,
            "monthly_rent": self.monthly_rent,
            "security_deposit": self.security_deposit,
            "status": self.status
        }