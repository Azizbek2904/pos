from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from .core.config import settings
from .db import get_db
from . import schemas, models
from .router import router as catalog_router

app = FastAPI(
    title="Catalog Service",
    docs_url="/api/v1/catalog/docs",
    openapi_url="/api/v1/catalog/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(catalog_router, prefix="/api/v1/catalog", tags=["catalog"])

@app.get("/api/v1/catalog/health")
def health():
    return {"service": "catalog-service", "status": "ok"}

@app.get("/api/v1/catalog/products/barcode/{code}", response_model=schemas.ProductRead)
def get_product_by_barcode(
    code: str,
    db: Session = Depends(get_db)
):
    product = db.query(models.Product).filter(models.Product.barcode == code).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found with this barcode")
    return product
