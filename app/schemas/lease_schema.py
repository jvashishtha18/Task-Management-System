from pydantic import BaseModel
from datetime import date


class LeaseCreate(BaseModel):
    tenant_id: str
    property_id: str
    start_date: date
    end_date: date
    monthly_rent: float
    security_deposit: float


class LeaseUpdate(BaseModel):
    monthly_rent: float | None = None
    security_deposit: float | None = None


class LeaseTerminate(BaseModel):
    reason: str