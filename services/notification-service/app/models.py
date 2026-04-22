import uuid
from sqlalchemy import String, Text, Boolean, JSON
from sqlalchemy.orm import Mapped, mapped_column
from common.models import Base, TimestampMixin, UUIDMixin, TenantMixin

class Notification(Base, UUIDMixin, TimestampMixin, TenantMixin):
    __tablename__ = "notifications"
    
    recipient: Mapped[str] = mapped_column(String(255), index=True) # email or phone
    type: Mapped[str] = mapped_column(String(50)) # email, sms, push
    title: Mapped[str] = mapped_column(String(255), nullable=True)
    message: Mapped[str] = mapped_column(Text)
    
    is_sent: Mapped[bool] = mapped_column(default=False)
    sent_at: Mapped[str] = mapped_column(String(50), nullable=True)
    
    meta: Mapped[dict] = mapped_column(JSON, default=dict)
