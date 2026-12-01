from errors import ProviderUnavailableError
from service import TaskService
from providers import TaskProvider, RealProvider, MockProvider
from config import PROVIDER
from fastapi.responses import JSONResponse
from fastapi import FastAPI, HTTPException, Depends
from models import TaskRequest, TaskResponse

app = FastAPI(title="StudyMate AI API")


@app.exception_handler(ProviderUnavailableError)
async def provider_error_handler(request, exc):
    return JSONResponse(
        status_code=503,
        content={"detail": "Сервіс аналізу тимчасово недоступний"}
    )


@app.get("/health")
def health():
    return {"status": "ok"}


def get_provider() -> TaskProvider:
    if PROVIDER == "mock":
        return MockProvider()
    if PROVIDER == "real":
        return RealProvider()
    raise ValueError("Unknown provider configuration")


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

    result = service.analyze(task, request.available_minutes)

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
