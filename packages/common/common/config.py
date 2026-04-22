from typing import List, Optional
from pydantic import AnyHttpUrl, validator
from pydantic_settings import BaseSettings

class CommonSettings(BaseSettings):
    PROJECT_NAME: str = "POS SaaS Platform"
    API_V1_STR: str = "/api/v1"
    SECRET_KEY: str = "temporary-secret-key-change-me"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days
    
    # Shared variables that all services might need or override
    DATABASE_URL: Optional[str] = None
    REDIS_URL: Optional[str] = None

    # QulayPay Config
    QULAYPAY_PUBLIC_KEY: str = "d658e93b-956b-4a59-88fd-6b48be770fe9"
    QULAYPAY_SECRET_KEY: str = "d658e93b-956b-4a59-88fd-6b48be770fe9"

    # CORS
    BACKEND_CORS_ORIGINS: List[AnyHttpUrl] = []

    @validator("BACKEND_CORS_ORIGINS", pre=True)
    def assemble_cors_origins(cls, v: str | List[str]) -> List[str] | str:
        if isinstance(v, str) and not v.startswith("["):
            return [i.strip() for i in v.split(",")]
        elif isinstance(v, (list, str)):
            return v
        raise ValueError(v)

    class Config:
        case_sensitive = True
        env_file = ".env"

settings = CommonSettings()
