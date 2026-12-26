from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import router as api_router
from app.config import settings
from app.services.scraper import fetch_webpage

def create_app() -> FastAPI:
    application = FastAPI(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        debug=settings.DEBUG,
    )

    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=settings.CORS_ORIGINS != ["*"],
        allow_methods=["*"],
        allow_headers=["*"],
    )

    application.include_router(api_router)

    @application.get("/", tags=["Root"])
    def home() -> dict[str, str]:
        return {"message": "Competitor Analyzer API is running!"}

    # ===== Temporary Test =====
    html = fetch_webpage("https://practicepaper.in/")
    print("\n===== FIRST 500 CHARACTERS OF HTML =====\n")
    print(html[:500])
    print("\n========================================\n")
    # ==========================

    return application



app = create_app()
