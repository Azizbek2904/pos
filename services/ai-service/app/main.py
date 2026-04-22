from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from common.config import settings
from .router import router as ai_router

app = FastAPI(
    title="AI Service",
    docs_url="/api/v1/ai/docs",
    openapi_url="/api/v1/ai/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(ai_router, prefix="/api/v1/ai", tags=["ai"])

@app.get("/api/v1/ai/health")
def health():
    return {"service": "ai-service", "status": "ok"}
