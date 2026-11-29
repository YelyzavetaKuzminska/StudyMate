from providers import TaskProvider, RealProvider
from fastapi import FastAPI, HTTPException, Depends
from models import TaskRequest, TaskResponse

app = FastAPI(title="StudyMate AI API")


@app.get("/health")
def health():
    return {"status": "ok"}


def get_provider() -> TaskProvider:
    return RealProvider()


@app.post("/analyze", response_model=TaskResponse)
def analyze_task(
    request: TaskRequest,
    provider: TaskProvider = Depends(get_provider)
):
    task = request.task.strip()

    if not task:
        raise HTTPException(
            status_code=400,
            detail="Введіть навчальне завдання"
        )

    result = provider.analyze(task)

    return TaskResponse(
        category=result.category,
        recommendation=result.recommendation
    )