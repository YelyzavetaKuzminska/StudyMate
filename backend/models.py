from typing import Literal
from pydantic import BaseModel


class TaskRequest(BaseModel):
    task: str
    available_minutes: Literal[15, 30, 60] | None = None


class TaskResponse(BaseModel):
    category: str
    recommendation: str


class BatchTaskRequest(BaseModel):
    tasks: list[str]


class BatchTaskResponse(BaseModel):
    results: list[TaskResponse]
