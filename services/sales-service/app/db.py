from common.database import create_session, get_db_dependency
from .core.config import settings

SessionLocal, engine = create_session(settings.DATABASE_URL)
get_db = get_db_dependency(SessionLocal)
