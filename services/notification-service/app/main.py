from fastapi import FastAPI, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from .router import router

app = FastAPI(
    title="Notification & Communications Service",
    docs_url="/api/v1/notifications/docs",
    openapi_url="/api/v1/notifications/openapi.json"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router, prefix="/api/v1/notifications", tags=["notifications"])

@app.get("/api/v1/notifications/health")
def health():
    return {"service": "notification-service", "status": "ok"}
