from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .router import router
from .db import engine
from common.models import Base

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Supplier & Procurement Service",
    docs_url="/api/v1/suppliers/docs",
    openapi_url="/api/v1/suppliers/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api/v1/suppliers", tags=["suppliers"])

@app.get("/api/v1/suppliers/health")
def health():
    return {"service": "supplier-service", "status": "ok"}
