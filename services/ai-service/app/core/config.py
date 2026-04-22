from common.config import CommonSettings
import os

class Settings(CommonSettings):
    SERVICE_NAME: str = "ai-service"
    GOOGLE_API_KEY: str = os.getenv("GOOGLE_API_KEY", "")

settings = Settings()
