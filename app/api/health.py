# Purpose:check if application is running.

# Why useful?
# Before debugging authentication or MongoDB:
# Check if server is alive.
from fastapi import APIRouter

router = APIRouter(tags=["Health"])


@router.get("/health")
def health_check():

    return {
        "status": "healthy"
    }