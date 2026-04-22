from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .core.config import settings
from .router import router as billing_router

app = FastAPI(
    title="Billing Service",
    docs_url="/api/v1/billing/docs",
    openapi_url="/api/v1/billing/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(billing_router, prefix="/api/v1/billing", tags=["billing"])

@app.get("/api/v1/billing/health")
def health():
    return {"service": "billing-service", "status": "ok"}
