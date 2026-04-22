from common.database import create_session, get_db_dependency
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:2904@db:5432/pos_notification")
SessionLocal, engine = create_session(DATABASE_URL)
get_db = get_db_dependency(SessionLocal)
