from pydantic import BaseModel, Field, model_validator


class ProjectAnalyticsRequest(BaseModel):
    project_id: str
    title: str
    total_tasks: int = Field(ge=0, description="Total de tareas (debe ser >= 0)")
    completed_tasks: int = Field(ge=0, description="Tareas completadas (debe ser >= 0)")
    inprogress_tasks: int = Field(ge=0, description="Tareas en progreso (debe ser >= 0)")

    @model_validator(mode="after")
    def validate_completed_tasks_le_total(self):
        if (self.completed_tasks + self.inprogress_tasks) > self.total_tasks:
            raise ValueError(
                "Las tareas completadas no pueden ser mayores que el total de tareas"
            )
        return self


class ProjectAnalyticsResponse(BaseModel):
    project_id: str
    title: str
    total_tasks: int
    completed_tasks: int
    pending_tasks: float
    completion_rate: float
    status: str
    health: str