from app.models.property import Property

from app.repositories.property_repository import (
    PropertyRepository
)


class PropertyService:

    def __init__(self):
        self.repo = PropertyRepository()

    def create_property(self, payload):

        property_obj = Property(
            property_code=payload.property_code,
            property_name=payload.property_name,
            property_type=payload.property_type.value,
            address=payload.address,
            rent_amount=payload.rent_amount,
            deposit_amount=payload.deposit_amount,
            owner_id=payload.owner_id
        )

        result = self.repo.create(
            property_obj
        )

        return str(
            result.inserted_id
        )

    def get_all_properties(self):

        data = self.repo.get_all()

        for item in data:
            item["_id"] = str(item["_id"])

        return data

    def get_property(self, property_id):

        data = self.repo.get_by_id(
            property_id
        )

        if data:
            data["_id"] = str(data["_id"])

        return data

    def update_property(
        self,
        property_id,
        payload
    ):

        update_data = (
            payload.model_dump(
                exclude_none=True
            )
        )

        self.repo.update(
            property_id,
            update_data
        )

    def delete_property(
        self,
        property_id
    ):
        self.repo.delete(
            property_id
        )