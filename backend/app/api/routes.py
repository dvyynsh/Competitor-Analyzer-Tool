from fastapi import APIRouter

from app.config import settings

router = APIRouter(prefix=settings.API_PREFIX, tags=["API"])


@router.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "healthy"}
