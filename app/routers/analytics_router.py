from fastapi import APIRouter
from app.schemas.analytics import ProjectAnalyticsRequest, ProjectAnalyticsResponse
from app.services.analytics_service import AnalyticsService

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"]
)

@router.post("/project", response_model=ProjectAnalyticsResponse)
async def analyze_project(data: ProjectAnalyticsRequest):
    return AnalyticsService.calculate_project_metrics(data)