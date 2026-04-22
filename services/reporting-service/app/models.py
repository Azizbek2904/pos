import uuid
from datetime import date
from sqlalchemy import String, ForeignKey, Numeric, Date
from sqlalchemy.orm import Mapped, mapped_column
from common.models import Base, TimestampMixin, UUIDMixin, TenantMixin

class DailySalesSummary(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "daily_sales_summary"
    branch_id: Mapped[uuid.UUID] = mapped_column(index=True)
    register_id: Mapped[uuid.UUID] = mapped_column(index=True, nullable=True) # Optional for branch-level rollup
    report_date: Mapped[date] = mapped_column(Date, index=True)
    
    total_sales_count: Mapped[int] = mapped_column(default=0)
    total_revenue: Mapped[float] = mapped_column(Numeric(12, 2), default=0.0)
    total_tax: Mapped[float] = mapped_column(Numeric(12, 2), default=0.0)
    total_discount: Mapped[float] = mapped_column(Numeric(12, 2), default=0.0)

class ProductSalesPerformance(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "product_sales_performance"
    product_id: Mapped[uuid.UUID] = mapped_column(index=True)
    report_date: Mapped[date] = mapped_column(Date, index=True)
    
    quantity_sold: Mapped[float] = mapped_column(Numeric(12, 2), default=0.0)
    revenue_generated: Mapped[float] = mapped_column(Numeric(12, 2), default=0.0)
