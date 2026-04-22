from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .core.config import settings
from .router import router as inventory_router

app = FastAPI(
    title="Inventory Service",
    docs_url="/api/v1/inventory/docs",
    openapi_url="/api/v1/inventory/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(inventory_router, prefix="/api/v1/inventory", tags=["inventory"])

@app.get("/api/v1/inventory/health")
def health():
    return {"service": "inventory-service", "status": "ok"}
