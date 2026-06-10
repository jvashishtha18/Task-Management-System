from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from app.services.property_service import (
    PropertyService
)

from app.schemas.property_schema import (
    PropertyCreate,
    PropertyUpdate
)

from app.core.role_dependency import (
    require_role
)

router = APIRouter(
    prefix="/properties",
    tags=["Properties"]
)

service = PropertyService()


@router.post("/")
def create_property(
    payload: PropertyCreate,
    user=Depends(
        require_role(["ADMIN", "OWNER"])
    )
):

    property_id = (
        service.create_property(
            payload
        )
    )

    return {
        "property_id":
            property_id
    }


@router.get("/")
def get_properties():

    return service.get_all_properties()


@router.get("/{property_id}")
def get_property(
    property_id: str
):

    property_data = (
        service.get_property(
            property_id
        )
    )

    if not property_data:

        raise HTTPException(
            status_code=404,
            detail="Property not found"
        )

    return property_data


@router.put("/{property_id}")
def update_property(
    property_id: str,
    payload: PropertyUpdate,
    user=Depends(
        require_role(["ADMIN", "OWNER"])
    )
):

    service.update_property(
        property_id,
        payload
    )

    return {
        "message":
            "Property updated"
    }


@router.delete("/{property_id}")
def delete_property(
    property_id: str,
    user=Depends(
        require_role(["ADMIN", "OWNER"])
    )
):

    service.delete_property(
        property_id
    )

    return {
        "message":
            "Property deleted"
    }