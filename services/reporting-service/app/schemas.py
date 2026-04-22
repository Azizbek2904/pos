import uuid
from typing import Optional, List
from pydantic import BaseModel
from datetime import date, datetime

class DailySalesSummaryBase(BaseModel):
    branch_id: uuid.UUID
    report_date: date
    total_sales_count: int = 0
    total_revenue: float = 0.0
    total_tax: float = 0.0
    total_discount: float = 0.0
    company_id: uuid.UUID

class DailySalesSummaryRead(DailySalesSummaryBase):
    id: uuid.UUID
    created_at: datetime

    class Config:
        from_attributes = True

class ProductPerformanceBase(BaseModel):
    product_id: uuid.UUID
    report_date: date
    quantity_sold: float = 0.0
    revenue_generated: float = 0.0
    company_id: uuid.UUID

class ProductPerformanceRead(ProductPerformanceBase):
    id: uuid.UUID
    created_at: datetime

    class Config:
        from_attributes = True
