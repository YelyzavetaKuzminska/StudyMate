from errors import ProviderUnavailableError
from service import TaskService
from providers import TaskProvider, RealProvider
from fastapi import FastAPI, HTTPException, Depends
from models import TaskRequest, TaskResponse

app = FastAPI(title="StudyMate AI API")


@app.get("/health")
def health():
    return {"status": "ok"}


def get_provider() -> TaskProvider:
    return RealProvider()


def get_service(
    provider: TaskProvider = Depends(get_provider)
) -> TaskService:
    return TaskService(provider)


@app.post("/analyze", response_model=TaskResponse)
def analyze_task(
    request: TaskRequest,
    service: TaskService = Depends(get_service)
):
    task = request.task.strip()

    if not task:
        raise HTTPException(
            status_code=400,
            detail="Введіть навчальне завдання"
        )

    try:
        result = service.analyze(task)
    except ProviderUnavailableError as exc:
        raise HTTPException(
            status_code=503,
            detail="Сервіс аналізу тимчасово недоступний"
        ) from exc

    return TaskResponse(
        category=result.category,
        recommendation=result.recommendation
    )

from models import BatchTaskRequest, BatchTaskResponse


@app.post("/analyze/batch", response_model=BatchTaskResponse)
def analyze_batch(
    request: BatchTaskRequest,
    service: TaskService = Depends(get_service)
):
    if not request.tasks or any(not task.strip() for task in request.tasks):
        raise HTTPException(
            status_code=400,
            detail="Введіть навчальні завдання"
        )

    results = [
        analyze_task(TaskRequest(task=task), service)
        for task in request.tasks
    ]

    return BatchTaskResponse(results=results)
