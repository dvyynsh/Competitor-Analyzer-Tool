from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup

from app.config import settings


class ScraperError(Exception):
    """Base exception for webpage scraping errors."""


class InvalidURLError(ScraperError):
    """Raised when the provided URL is invalid."""


class ScraperTimeoutError(ScraperError):
    """Raised when fetching the target webpage times out."""


class WebsiteUnreachableError(ScraperError):
    """Raised when the target webpage cannot be reached or returns an error status."""


def validate_url(url: str) -> str:
    cleaned = url.strip() if isinstance(url, str) else ""
    parsed = urlparse(cleaned)
    if (
        not cleaned
        or any(ch.isspace() for ch in cleaned)
        or parsed.scheme not in ("http", "https")
        or not parsed.hostname
    ):
        raise InvalidURLError("Invalid URL. Please provide a valid http or https URL.")
    return cleaned


def extract_page_data(html: str) -> dict[str, str | list[str] | None]:
    soup = BeautifulSoup(html, "html.parser")

    title: str | None = None
    if soup.title:
        title_text = soup.title.get_text(" ", strip=True)
        if title_text:
            title = title_text

    description: str | None = None
    meta_desc = soup.find(
        "meta",
        attrs={"name": lambda val: isinstance(val, str) and val.lower() == "description"},
    )
    if meta_desc is not None:
        raw_content = meta_desc.get("content")
        if isinstance(raw_content, str):
            content = raw_content.strip()
            if content:
                description = content

    headings: list[str] = []
    for tag in soup.find_all("h1"):
        text = tag.get_text(" ", strip=True)
        if text:
            headings.append(text)

    return {
        "title": title,
        "description": description,
        "headings": headings,
    }


def fetch_webpage(url: str) -> str:
    """Download the HTML content of a webpage.

    Args:
        url: The HTTP or HTTPS URL of the webpage to fetch.

    Returns:
        The raw HTML content of the webpage as a string.

    Raises:
        requests.exceptions.RequestException: If the request fails, times out,
            or the server responds with an HTTP error status.
    """
    response = requests.get(
        url,
        timeout=10,
        headers={"User-Agent": settings.USER_AGENT},
    )
    response.raise_for_status()
    return response.text


def extract_page_info(html: str) -> dict[str, str | list[str] | None]:
    """Parse raw HTML and extract title, meta description, and H1 headings."""
    if not isinstance(html, str) or not html.strip():
        return {
            "title": None,
            "meta_description": None,
            "headings": [],
        }

    soup = BeautifulSoup(html, "html.parser")

    # 1. Page title
    title: str | None = None
    if soup.title:
        cleaned_title = " ".join(soup.title.get_text(" ", strip=True).split())
        if cleaned_title:
            title = cleaned_title

    # 2. Meta description (<meta name="description" content="...">)
    meta_description: str | None = None
    meta_tag = soup.find(
        "meta",
        attrs={
            "name": lambda val: isinstance(val, str)
            and val.strip().lower() == "description"
        },
    )
    if meta_tag is not None:
        raw_content = meta_tag.get("content")
        if isinstance(raw_content, str):
            cleaned_description = " ".join(raw_content.split())
            if cleaned_description:
                meta_description = cleaned_description

    # 3. All H1 headings
    headings: list[str] = []
    for h1_tag in soup.find_all("h1"):
        cleaned_heading = " ".join(h1_tag.get_text(" ", strip=True).split())
        if cleaned_heading:
            headings.append(cleaned_heading)

    return {
        "title": title,
        "meta_description": meta_description,
        "headings": headings,
    }


def scrape_webpage(
    url: str,
    timeout: int | None = None,
) -> dict[str, str | list[str] | None]:
    validated_url = validate_url(url)

    try:
        if timeout is None:
            html = fetch_webpage(validated_url)
        else:
            response = requests.get(
                validated_url,
                timeout=timeout,
                headers={"User-Agent": settings.USER_AGENT},
            )
            response.raise_for_status()
            html = response.text
    except requests.exceptions.Timeout as exc:
        raise ScraperTimeoutError(
            f"Connection timed out while fetching '{validated_url}'."
        ) from exc
    except (
        requests.exceptions.InvalidURL,
        requests.exceptions.MissingSchema,
        requests.exceptions.InvalidSchema,
    ) as exc:
        raise InvalidURLError(
            "Invalid URL. Please provide a valid http or https URL."
        ) from exc
    except requests.exceptions.HTTPError as exc:
        status_code = exc.response.status_code if exc.response is not None else "unknown"
        raise WebsiteUnreachableError(
            f"Website returned HTTP status {status_code} for '{validated_url}'."
        ) from exc
    except requests.exceptions.ConnectionError as exc:
        raise WebsiteUnreachableError(
            f"Unable to reach website '{validated_url}'."
        ) from exc
    except requests.exceptions.RequestException as exc:
        raise WebsiteUnreachableError(
            f"Failed to fetch website '{validated_url}'."
        ) from exc

    return extract_page_data(html)


if __name__ == "__main__":
    # Local test for fetch_webpage() and extract_page_info()
    sample_url = "https://practicepaper.in/"
    raw_html = fetch_webpage(sample_url)
    page_info = extract_page_info(raw_html)
    print(page_info)
