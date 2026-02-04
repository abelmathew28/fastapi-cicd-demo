from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routers import health, items
from app.core.config import settings


app = FastAPI(
    title="FastAPI CI/CD Demo",
    version="0.1.0",
    description=(
        "A recruiter-friendly FastAPI project demonstrating CI/CD, testing, "
        "linting, Docker builds, and GitHub Pages docs."
    ),
    openapi_url="/openapi.json",
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router)
app.include_router(items.router, prefix=f"/api/{settings.api_version}")


@app.get("/")
def root() -> dict:
    return {
        "message": "FastAPI CI/CD Demo",
        "docs": "/docs",
        "health": "/health",
        "items": f"/api/{settings.api_version}/items",
    }
