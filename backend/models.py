from pydantic import BaseModel


class TaskRequest(BaseModel):
    task: str


class TaskResponse(BaseModel):
    category: str
    recommendation: str


class BatchTaskRequest(BaseModel):
    tasks: list[str]


class BatchTaskResponse(BaseModel):
    results: list[TaskResponse]
