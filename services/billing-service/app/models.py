import uuid
from enum import Enum
from datetime import datetime, timedelta
from sqlalchemy import String, ForeignKey, Numeric, DateTime, Boolean, Enum as SAEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from common.models import Base, TimestampMixin, UUIDMixin

class TransactionStatus(str, Enum):
    PENDING = "pending"
    SUCCESS = "success"
    FAILED = "failed"
    CANCELED = "canceled"

class SubscriptionStatus(str, Enum):
    ACTIVE = "active"
    EXPIRED = "expired"
    TRIAL = "trial"

class Plan(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "plans"
    
    name_uz: Mapped[str] = mapped_column(String(100), unique=True)
    name_ru: Mapped[str] = mapped_column(String(100), unique=True)
    
    price: Mapped[float] = mapped_column(Numeric(10, 2))
    billing_cycle_days: Mapped[int] = mapped_column(default=30)
    
    max_branches: Mapped[int] = mapped_column(default=1)
    max_users: Mapped[int] = mapped_column(default=5)
    
    description_uz: Mapped[str] = mapped_column(String(500), nullable=True)
    description_ru: Mapped[str] = mapped_column(String(500), nullable=True)

class Company(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "companies"
    name: Mapped[str] = mapped_column(String(255), index=True)
    subdomain: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    owner_id: Mapped[uuid.UUID] = mapped_column(index=True)
    
    subscription: Mapped["Subscription"] = relationship(back_populates="company", uselist=False)

class Subscription(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "subscriptions"
    
    company_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("companies.id"), unique=True)
    plan_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("plans.id"))
    
    status: Mapped[SubscriptionStatus] = mapped_column(
        SAEnum(SubscriptionStatus), default=SubscriptionStatus.TRIAL
    )
    is_active: Mapped[bool] = mapped_column(default=True)
    
    expires_at: Mapped[datetime] = mapped_column(DateTime, index=True)
    last_payment_at: Mapped[datetime] = mapped_column(DateTime, nullable=True)
    
    company: Mapped["Company"] = relationship(back_populates="subscription")
    plan: Mapped["Plan"] = relationship()

class PaymentTransaction(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "payment_transactions"
    
    company_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("companies.id"))
    external_id: Mapped[str] = mapped_column(String(100), unique=True, nullable=True) # QulayPay UUID
    
    amount: Mapped[float] = mapped_column(Numeric(10, 2))
    currency: Mapped[str] = mapped_column(String(10), default="UZS")
    
    status: Mapped[TransactionStatus] = mapped_column(
        SAEnum(TransactionStatus), default=TransactionStatus.PENDING
    )
    provider: Mapped[str] = mapped_column(String(50), nullable=True) # click, payme
    
    payment_url: Mapped[str] = mapped_column(String(500), nullable=True)
