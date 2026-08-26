from app.schemas.analytics import ProjectAnalyticsRequest, ProjectAnalyticsResponse

class AnalyticsService:
    @staticmethod
    def calculate_project_metrics(data: ProjectAnalyticsRequest) -> ProjectAnalyticsResponse:
        pending = max(0, data.total_tasks - data.completed_tasks - (data.inprogress_tasks/2))

        if data.total_tasks == 0:
            rate = 0.0
            status_label = "NO TASKS"
            health_label = "NO TASKS"
        else:
            rate = round((data.completed_tasks + data.inprogress_tasks / 2) / data.total_tasks * 100, 2)
            if rate == 100.0:
                status_label = "COMPLETED"
            elif rate == 0.0:
                status_label = "PENDING"
            else:
                status_label = "IN_PROGRESS"

            if rate >= 75.0:
                health_label = "EXCELLENT"
            elif rate >= 40.0:
                health_label = "GOOD"
            else:
                health_label = "NEEDS ATTENTION"

        return ProjectAnalyticsResponse(
            project_id=data.project_id,
            title=data.title,
            total_tasks=data.total_tasks,
            completed_tasks=data.completed_tasks,
            pending_tasks=pending,
            completion_rate=rate,
            status=status_label,
            health=health_label
        )