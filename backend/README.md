# Competitor Analyzer Tool - Backend

FastAPI backend service for the Competitor Analyzer Tool.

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
│   │   └── __init__.py
│   ├── models/
│   │   └── __init__.py
│   ├── schemas/
│   │   └── __init__.py
│   └── utils/
│       └── __init__.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup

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
- `CORS_ORIGINS`: Comma-separated list of allowed origins

## Run

From the `backend/` directory:

```powershell
uvicorn app.main:app --reload
```

## Endpoints

- `GET /` — Service status message
- `GET /api/health` — Health check endpoint
- `GET /docs` — Interactive Swagger UI
- `GET /redoc` — ReDoc API documentation
