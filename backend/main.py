from task_analyzer import analyze_task_text
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="StudyMate AI API")


class TaskRequest(BaseModel):
    task: str


class TaskResponse(BaseModel):
    category: str
    recommendation: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/analyze", response_model=TaskResponse)
def analyze_task(request: TaskRequest):
    task = request.task.strip()

    if not task:
        raise HTTPException(
            status_code=400,
            detail="Введіть навчальне завдання"
        )

    category, recommendation = analyze_task_text(task)

    return TaskResponse(
        category=category,
        recommendation=recommendation
    )