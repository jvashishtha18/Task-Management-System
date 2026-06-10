from app.exceptions.tenant_exception import *
from app.repositories.tenant_repository import TenantRepository
from app.models.tenant import Tenant


class TenantService:

    def __init__(self):
        self.repository = TenantRepository()

    def create_tenant(self, data):
        tenant = Tenant(
            tenant_id=data.tenant_id,
            name=data.name,
            phone=data.phone,
            email=data.email,
            address=data.address
            )
        existing = (
            self.repository.get_by_id(
                tenant._person_id
            )
        )
        if existing:
            raise Exception(
                "Tenant Already Exists"
            )
        result = self.repository.create(tenant)
        return str(result.inserted_id)

    def get_tenant(self, tenant_id):
        return (self.repository.get_by_id(tenant_id))
    
    def get_all_tenants(self):
        return self.repository.get_all()

    def update_tenant(self, tenant_id: str, data):
        update_data = data.dict(exclude_none=True)
        return self.repository.update(tenant_id, update_data)

    def delete_tenant(self, tenant_id: str):
        return self.repository.delete(tenant_id)