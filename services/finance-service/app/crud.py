from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime
import uuid
from . import models, schemas

class CRUDFinance:
    # --- EXPENSE CATEGORIES ---
    def create_category(self, db: Session, obj_in: schemas.ExpenseCategoryCreate) -> models.ExpenseCategory:
        db_obj = models.ExpenseCategory(**obj_in.dict())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_categories(self, db: Session, company_id: uuid.UUID) -> List[models.ExpenseCategory]:
        return db.query(models.ExpenseCategory).filter(models.ExpenseCategory.company_id == company_id).all()

    # --- EXPENSES ---
    def create_expense(self, db: Session, obj_in: schemas.ExpenseCreate) -> models.Expense:
        db_obj = models.Expense(**obj_in.dict())
        db.add(db_obj)
        db.commit()
        db.refresh(db_obj)
        return db_obj

    def get_expenses(self, db: Session, company_id: uuid.UUID, branch_id: Optional[uuid.UUID] = None) -> List[models.Expense]:
        query = db.query(models.Expense).filter(models.Expense.company_id == company_id)
        if branch_id:
            query = query.filter(models.Expense.branch_id == branch_id)
        return query.all()

    # --- PROFIT & LOSS ---
    def create_pl_snapshot(self, db: Session, branch_id: uuid.UUID, company_id: uuid.UUID, period_start: datetime, period_end: datetime) -> models.ProfitLossSnapshot:
        # Sum local expenses
        total_expenses = db.query(func.sum(models.Expense.amount)).filter(
            models.Expense.branch_id == branch_id,
            models.Expense.expense_date >= period_start,
            models.Expense.expense_date <= period_end
        ).scalar() or 0.0
        
        # Placeholder for revenue/cogs aggregation
        total_revenue = 0.0
        total_cogs = 0.0
        
        snapshot = models.ProfitLossSnapshot(
            branch_id=branch_id,
            company_id=company_id,
            period_start=period_start,
            period_end=period_end,
            total_revenue=total_revenue,
            total_cogs=total_cogs,
            total_expenses=total_expenses,
            net_profit=total_revenue - total_cogs - total_expenses
        )
        db.add(snapshot)
        db.commit()
        db.refresh(snapshot)
        return snapshot

finance_crud = CRUDFinance()

