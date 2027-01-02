from urllib.parse import urlparse

from pydantic import BaseModel, Field, field_validator


class AnalyzeRequest(BaseModel):
    url: str = Field(..., examples=["https://example.com"])

    @field_validator("url")
    @classmethod
    def validate_url(cls, value: str) -> str:
        cleaned = value.strip()
        parsed = urlparse(cleaned)
        if (
            not cleaned
            or any(ch.isspace() for ch in cleaned)
            or parsed.scheme not in ("http", "https")
            or not parsed.hostname
        ):
            raise ValueError("URL must be a valid http or https address.")
        return cleaned


class AnalyzeResponse(BaseModel):
    title: str | None = None
    description: str | None = None
    headings: list[str] = Field(default_factory=list)


class PageInfoResponse(BaseModel):
    title: str | None = None
    meta_description: str | None = None
    headings: list[str] = Field(default_factory=list)
