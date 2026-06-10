from fastapi import (
    APIRouter,
    Depends
)

from app.services.lease_service import (
    LeaseService
)

from app.schemas.lease_schema import (
    LeaseCreate
)

from app.core.role_dependency import (
    require_role
)

router = APIRouter(
    prefix="/leases",
    tags=["Leases"]
)

service = LeaseService()


@router.post("/")
def create_lease(
    payload: LeaseCreate,
    user=Depends(
        require_role(["ADMIN", "OWNER"])
    )
):

    lease_id = (
        service.create_lease(
            payload
        )
    )

    return {
        "lease_id":
            lease_id
    }


@router.get("/")
def get_all_leases():

    return service.get_all_leases()


@router.put(
    "/terminate/{lease_id}"
)
def terminate_lease(
    lease_id: str,
    user=Depends(
        require_role(["ADMIN", "OWNER"])
    )
):

    service.terminate_lease(
        lease_id
    )

    return {
        "message":
            "Lease terminated"
    }