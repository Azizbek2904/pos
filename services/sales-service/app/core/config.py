from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Sales Service"
    API_V1_STR: str = "/api/v1"
    DATABASE_URL: str
    INVENTORY_SERVICE_URL: str

    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
