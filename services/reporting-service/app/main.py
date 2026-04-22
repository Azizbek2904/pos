from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from .router import router
from .db import get_db, engine
from common.models import Base

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Reporting Service",
    docs_url="/api/v1/reporting/docs",
    openapi_url="/api/v1/reporting/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api/v1/reporting", tags=["reporting"])

@app.get("/api/v1/reporting/health")
def health():
    return {"service": "reporting-service", "status": "ok"}

@app.get("/api/v1/reporting/dashboard/summary")
def get_daily_summary(branch_id: str, db=Depends(get_db)):
    # Summary of sales for the day
    return {
        "branch_id": branch_id,
        "total_revenue": 0.0,
        "total_sales": 0,
        "low_stock_alerts": 0,
        "expiry_warnings": 0
    }
