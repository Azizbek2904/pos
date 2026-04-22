from common.models import Base, UUIDMixin, TimestampMixin

# AI Service might not have persistent models yet,
# but we keep this for consistency with other services.
class AIInsight(Base, UUIDMixin, TimestampMixin):
    __tablename__ = "ai_insights"
    # Placeholder
