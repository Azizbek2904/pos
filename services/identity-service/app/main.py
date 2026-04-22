from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from common.config import settings
from .auth.router import router as auth_router
from .db import engine
from .models import Base

# Create tables if they don't exist
Base.metadata.create_all(bind=engine)

# Manual Prefix Method: The most transparent way to handle behind-gateway routing.
app = FastAPI(
    title="Identity Service",
    docs_url="/api/v1/auth/docs",
    openapi_url="/api/v1/auth/openapi.json"
)

# We use the prefix in the router so FastAPI matches /api/v1/auth/...
app.include_router(auth_router, prefix="/api/v1/auth", tags=["auth"])

@app.get("/api/v1/auth/health")
async def health():
    return {"service": "identity-service", "status": "ok"}
