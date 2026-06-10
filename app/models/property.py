from enum import Enum


class PropertyType(str, Enum):
    APARTMENT = "APARTMENT"
    HOUSE = "HOUSE"
    VILLA = "VILLA"
    COMMERCIAL = "COMMERCIAL"

class Property:
    def __init__(
        self,
        property_code,
        property_name,
        property_type,
        address,
        rent_amount,
        deposit_amount,
        owner_id
    ):
        self.property_code = property_code
        self.property_name = property_name
        self.property_type = property_type
        self.address = address
        self.rent_amount = rent_amount
        self.deposit_amount = deposit_amount
        self.owner_id = owner_id
        self.tenant_id = None
        self.is_occupied = False

    def to_dict(self):

        return {
            "property_code": self.property_code,
            "property_name": self.property_name,
            "property_type": self.property_type,
            "address": self.address,
            "rent_amount": self.rent_amount,
            "deposit_amount": self.deposit_amount,
            "owner_id": self.owner_id,
            "tenant_id": self.tenant_id,
            "is_occupied": self.is_occupied
        }