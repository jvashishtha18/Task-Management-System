from pydantic import BaseModel
from app.models.property import PropertyType


class PropertyCreate(BaseModel):
    property_code: str
    property_name: str
    property_type: PropertyType
    address: str
    rent_amount: float
    deposit_amount: float
    owner_id: str


class PropertyUpdate(BaseModel):
    property_name: str | None = None
    address: str | None = None
    rent_amount: float | None = None
    deposit_amount: float | None = None


class AssignTenantRequest(BaseModel):
    tenant_id: str