from fastapi import FastAPI
from app.routers.analytics_router import router as analytics_router

app = FastAPI(
    title="Task Manager Analytics Service",
    description="Microservicio de analíticas para el ecosistema Task Manager",
    version="1.0.0"
)

app.include_router(analytics_router)

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "task-manager-analytics"}