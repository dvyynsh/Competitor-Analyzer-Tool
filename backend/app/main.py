from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import analyze_router, router as api_router
from app.config import settings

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
    application.include_router(analyze_router)

    @application.get("/", tags=["Root"])
    def home() -> dict[str, str]:
        return {"message": "Competitor Analyzer API is running!"}

    return application



app = create_app()
