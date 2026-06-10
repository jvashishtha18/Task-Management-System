from fastapi import APIRouter, Depends, HTTPException
from app.schemas.tenant_schema import (
    TenantCreate,
    TenantUpdate
)
from app.services.tenant_service import TenantService
from app.core.role_dependency import require_role

router = APIRouter(prefix="/tenants", tags=["Tenants"])
service = TenantService()

# ADMIN ONLY - Create Tenant
@router.post("/")
def create_tenant(
    payload: TenantCreate,
    user=Depends(require_role(["ADMIN", "OWNER"]))
):
    tenant_id = service.create_tenant(payload)
    return {
        "message": "Tenant created",
        "tenant_id": tenant_id
    }

# GET ALL (ADMIN or OWNER)
@router.get("/")
def get_all_tenants(user=Depends(require_role(["ADMIN", "OWNER"]))):
    return service.get_all_tenants()

# GET BY ID
@router.get("/{tenant_id}")
def get_tenant(tenant_id: str):
    data = service.get_tenant(tenant_id)
    if not data:
        raise HTTPException(
            status_code=404,
            detail="Tenant not found"
        )
    data["_id"] = str(data["_id"])
    return data

# UPDATE
@router.put("/{tenant_id}")
def update_tenant(
    tenant_id: str,
    payload: TenantUpdate,
    user=Depends(require_role(["ADMIN", "OWNER"]))
):
    service.update_tenant(tenant_id, payload)
    return {"message": "Tenant updated"}

# DELETE
@router.delete("/{tenant_id}")
def delete_tenant(
    tenant_id: str,
    user=Depends(require_role(["ADMIN", "OWNER"]))
):
    service.delete_tenant(tenant_id)
    return {"message": "Tenant deleted"}

