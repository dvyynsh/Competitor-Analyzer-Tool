import requests
from fastapi import APIRouter, HTTPException, status

from app.schemas import AnalyzeRequest, PageInfoResponse
from app.services import extract_page_info, fetch_webpage

router = APIRouter(tags=["Analyze"])


@router.post("/analyze", response_model=PageInfoResponse)
def analyze_website(payload: AnalyzeRequest) -> PageInfoResponse:
    """Fetch a webpage URL and return its extracted SEO metadata."""
    try:
        html = fetch_webpage(payload.url)
    except (
        requests.exceptions.InvalidURL,
        requests.exceptions.MissingSchema,
        requests.exceptions.InvalidSchema,
    ) as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid URL. Please provide a valid http or https URL.",
        ) from exc
    except requests.exceptions.Timeout as exc:
        raise HTTPException(
            status_code=status.HTTP_504_GATEWAY_TIMEOUT,
            detail="Request timed out while fetching the website.",
        ) from exc
    except requests.exceptions.HTTPError as exc:
        status_code = exc.response.status_code if exc.response is not None else None
        detail = (
            f"Website returned an error response (HTTP {status_code})."
            if status_code is not None
            else "Website returned an error response."
        )
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=detail,
        ) from exc
    except requests.exceptions.ConnectionError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Could not connect to the website. It may be unavailable.",
        ) from exc
    except requests.exceptions.RequestException as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Failed to fetch the requested website.",
        ) from exc

    try:
        page_info = extract_page_info(html)
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred while parsing the webpage.",
        ) from exc

    return PageInfoResponse(**page_info)
