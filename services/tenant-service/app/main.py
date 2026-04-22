from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .router import router
from .db import engine
from common.models import Base

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Tenant & Organization Service",
    docs_url="/api/v1/tenants/docs",
    openapi_url="/api/v1/tenants/openapi.json"
)

app.include_router(router, prefix="/api/v1/tenants", tags=["tenants"])

@app.get("/api/v1/tenants/health")
def health():
    return {"service": "tenant-service", "status": "ok"}
