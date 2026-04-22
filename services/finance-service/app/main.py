from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .router import router
from .db import engine
from common.models import Base

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Finance Service",
    docs_url="/api/v1/finance/docs",
    openapi_url="/api/v1/finance/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api/v1/finance", tags=["finance"])

@app.get("/api/v1/finance/health")
def health():
    return {"service": "finance-service", "status": "ok"}
