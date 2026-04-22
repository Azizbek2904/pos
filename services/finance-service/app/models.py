import uuid
from enum import Enum
from datetime import datetime
from sqlalchemy import String, ForeignKey, Numeric, DateTime, Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from common.models import Base, UUIDMixin, TimestampMixin, TenantMixin

class ExpenseCategory(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "expense_categories"
    name_uz: Mapped[str] = mapped_column(String(100), index=True)
    name_ru: Mapped[str] = mapped_column(String(100), index=True)
    is_recurring: Mapped[bool] = mapped_column(default=False)

class Expense(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "expenses"
    branch_id: Mapped[uuid.UUID] = mapped_column(index=True)
    category_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("expense_categories.id"))
    
    amount: Mapped[float] = mapped_column(Numeric(12, 2))
    description: Mapped[str] = mapped_column(String(500), nullable=True)
    expense_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    
    payment_method: Mapped[str] = mapped_column(String(50), default="cash") # cash, card, bank_transfer

class ProfitLossSnapshot(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "pl_snapshots"
    branch_id: Mapped[uuid.UUID] = mapped_column(index=True)
    period_start: Mapped[datetime] = mapped_column(DateTime)
    period_end: Mapped[datetime] = mapped_column(DateTime)
    
    total_revenue: Mapped[float] = mapped_column(Numeric(12, 2))
    total_cogs: Mapped[float] = mapped_column(Numeric(12, 2)) # Cost of Goods Sold (purchase price sum)
    total_expenses: Mapped[float] = mapped_column(Numeric(12, 2))
    net_profit: Mapped[float] = mapped_column(Numeric(12, 2))

class CustomerDebt(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "customer_debts"
    branch_id: Mapped[uuid.UUID] = mapped_column(index=True)
    customer_id: Mapped[uuid.UUID] = mapped_column(index=True)
    
    amount: Mapped[float] = mapped_column(Numeric(12, 2)) # Total unpaid debt
    last_payment_at: Mapped[datetime] = mapped_column(DateTime, nullable=True)
    due_date: Mapped[datetime] = mapped_column(DateTime, nullable=True)
    
    status: Mapped[str] = mapped_column(String(50), default="active") # active, settled, overdue
