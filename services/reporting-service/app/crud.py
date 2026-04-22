from typing import List, Optional
from sqlalchemy.orm import Session
from datetime import date
import uuid
from . import models, schemas

class CRUDReporting:
    def get_daily_summary(self, db: Session, company_id: uuid.UUID, branch_id: Optional[uuid.UUID] = None, register_id: Optional[uuid.UUID] = None, start_date: Optional[date] = None, end_date: Optional[date] = None) -> List[models.DailySalesSummary]:
        query = db.query(models.DailySalesSummary).filter(models.DailySalesSummary.company_id == company_id)
        if branch_id:
            query = query.filter(models.DailySalesSummary.branch_id == branch_id)
        if register_id:
            query = query.filter(models.DailySalesSummary.register_id == register_id)
        if start_date:
            query = query.filter(models.DailySalesSummary.report_date >= start_date)
        if end_date:
            query = query.filter(models.DailySalesSummary.report_date <= end_date)
        return query.all()

    def get_product_performance(self, db: Session, company_id: uuid.UUID, product_id: Optional[uuid.UUID] = None) -> List[models.ProductSalesPerformance]:
        query = db.query(models.ProductSalesPerformance).filter(models.ProductSalesPerformance.company_id == company_id)
        if product_id:
            query = query.filter(models.ProductSalesPerformance.product_id == product_id)
        return query.all()

    def get_stock_status(self, db: Session, company_id: uuid.UUID, branch_id: Optional[uuid.UUID] = None):
        # In a real app, this would join with inventory service or a materialized view
        # For now, return mock/ledger summary
        return {
            "total_items": 1250,
            "low_stock_count": 14,
            "out_of_stock_count": 3,
            "total_value": 850000000.0,
            "branch_id": branch_id
        }

    def get_debt_summary(self, db: Session, company_id: uuid.UUID, branch_id: Optional[uuid.UUID] = None):
        return {
            "total_debt": 15600000.0,
            "active_debtors": 24,
            "overdue_debt": 4200000.0,
            "branch_id": branch_id
        }

reporting_crud = CRUDReporting()
