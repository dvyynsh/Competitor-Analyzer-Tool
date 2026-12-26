from fastapi import APIRouter, HTTPException, status

from app.config import settings
from app.schemas import AnalyzeRequest, AnalyzeResponse
from app.services import (
    InvalidURLError,
    ScraperTimeoutError,
    WebsiteUnreachableError,
    scrape_webpage,
)

router = APIRouter(prefix=settings.API_PREFIX, tags=["API"])


@router.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "healthy"}


@router.post("/analyze", response_model=AnalyzeResponse)
def analyze_url(payload: AnalyzeRequest) -> AnalyzeResponse:
    try:
        result = scrape_webpage(payload.url)
    except InvalidURLError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc
    except ScraperTimeoutError as exc:
        raise HTTPException(
            status_code=status.HTTP_504_GATEWAY_TIMEOUT,
            detail=str(exc),
        ) from exc
    except WebsiteUnreachableError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=str(exc),
        ) from exc

    return AnalyzeResponse(**result)
