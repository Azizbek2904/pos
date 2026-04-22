from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .core.config import settings
from .router import router as logistics_router

app = FastAPI(
    title="Logistics Service",
    docs_url="/api/v1/logistics/docs",
    openapi_url="/api/v1/logistics/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(logistics_router, prefix="/api/v1/logistics", tags=["logistics"])

@app.get("/api/v1/logistics/health")
def health():
    return {"service": "logistics-service", "status": "ok"}
