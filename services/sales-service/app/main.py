from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .core.config import settings
from .router import router as sales_router

app = FastAPI(
    title="Sales Service",
    docs_url="/api/v1/sales/docs",
    openapi_url="/api/v1/sales/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(sales_router, prefix="/api/v1/sales", tags=["sales"])

@app.get("/api/v1/sales/health")
def health():
    return {"service": "sales-service", "status": "ok"}
