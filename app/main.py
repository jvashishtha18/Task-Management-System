from fastapi import FastAPI
from app.core.config import (settings)
from app.api.health import (router as health_router)
from app.api.auth import (router as auth_router)
from app.api.tenant import (router as tenant_router)
from app.api.property import (router as property_router)
from app.api.lease import (router as lease_router)

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION
)
app.include_router(
    health_router
)
app.include_router(auth_router)
app.include_router(tenant_router)
app.include_router(property_router)
app.include_router(lease_router)