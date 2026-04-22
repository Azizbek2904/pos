from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .router import router
from .db import engine
from common.models import Base

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Customer & CRM Service",
    docs_url="/api/v1/customers/docs",
    openapi_url="/api/v1/customers/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api/v1/customers", tags=["customers"])

@app.get("/api/v1/customers/health")
def health():
    return {"service": "customer-service", "status": "ok"}
