# Competitor Analyzer Tool - Backend

FastAPI backend service for the Competitor Analyzer Tool.

## What It Currently Does

- Provides a structured, modular FastAPI backend with environment-based configuration
- Exposes a health check endpoint
- Downloads a target webpage over HTTP/HTTPS and parses its HTML using `requests` and `beautifulsoup4`
- Extracts basic page information:
  - Page `<title>` (or `null` if missing)
  - Meta description `<meta name="description" ...>` (or `null` if missing)
  - All non-empty `<h1>` headings
- Validates input URLs and handles invalid URLs, connection timeouts, and unreachable websites cleanly

## Project Structure

```text
backend/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── scraper.py
│   ├── models/
│   │   └── __init__.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── analyze.py
│   └── utils/
│       └── __init__.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

From the `backend/` directory:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Environment Variables

Configure runtime values in `backend/.env`:

- `APP_NAME`: Application title
- `APP_VERSION`: API version
- `APP_ENV`: Runtime environment (`development`, `production`)
- `DEBUG`: Enable debug mode (`true` / `false`)
- `API_PREFIX`: Base prefix for API routes (default: `/api`)
- `HOST`: Server host
- `PORT`: Server port
- `REQUEST_TIMEOUT`: HTTP timeout in seconds for webpage scraping (default: `10`)
- `USER_AGENT`: User-Agent header sent during scraping requests
- `CORS_ORIGINS`: Comma-separated list of allowed origins

## Run

From the `backend/` directory:

```powershell
uvicorn app.main:app --reload
```

## Available API Endpoints

- `GET /` — Service status message
- `GET /api/health` — Health check endpoint
- `POST /api/analyze` — Scrape a URL and extract page title, meta description, and H1 headings
- `GET /docs` — Interactive Swagger UI
- `GET /redoc` — ReDoc API documentation

## Example Request & Response

### `POST /api/analyze`

Request:

```json
{
    "url": "https://example.com"
}
```

Response (`200 OK`):

```json
{
    "title": "Example Domain",
    "description": null,
    "headings": [
        "Example Domain"
    ]
}
```

Error Responses:

- `400 Bad Request` — Invalid URL
- `422 Unprocessable Entity` — Request validation error (e.g., malformed or missing `url`)
- `502 Bad Gateway` — Website unreachable or returned an HTTP error status
- `504 Gateway Timeout` — Connection timed out while fetching the website

## Project Roadmap

### Completed

- [x] Production-ready FastAPI project structure and router setup
- [x] Environment variable configuration with `python-dotenv`
- [x] Health check endpoint (`GET /api/health`)
- [x] Webpage scraping service (`requests` + `beautifulsoup4`)
- [x] URL analysis endpoint (`POST /api/analyze`) extracting title, meta description, and H1 headings
- [x] Pydantic request/response schemas and error handling

### Upcoming

- [ ] Extract additional SEO signals (H2/H3 headings, canonical URL, Open Graph tags, image alt attributes, links)
- [ ] Keyword extraction and readability/content analysis
- [ ] Multi-competitor comparison endpoint
- [ ] JavaScript-rendered page support (e.g., Playwright)
- [ ] Database persistence and historical snapshot tracking
- [ ] AI-powered competitor insights and recommendations
- [ ] Automated test suite (unit and integration tests)
- [ ] Rate limiting, caching, and SSRF protection
