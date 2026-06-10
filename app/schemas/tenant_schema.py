from pydantic import BaseModel


class TenantCreate(BaseModel):
    name: str
    phone: str
    email: str
    address: str


class TenantUpdate(BaseModel):
    name: str | None = None
    phone: str | None = None
    email: str | None = None
    address: str | None = None


class TenantResponse(BaseModel):
    id: str
    name: str
    phone: str
    email: str
    address: str