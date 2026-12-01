from personalization import personalize_recommendation
from domain import TaskAnalysis
from providers import TaskProvider
from errors import ProviderUnavailableError


class TaskService:
    def __init__(self, provider: TaskProvider):
        self.provider = provider

    def analyze(self, task: str, available_minutes: int | None = None) -> TaskAnalysis:
        try:
            result = self.provider.analyze(task)
            return TaskAnalysis(
                category=result.category,
                recommendation=personalize_recommendation(
                    result.category,
                    result.recommendation,
                    available_minutes
                )
            )
        except (RuntimeError, ConnectionError, TimeoutError) as exc:
            raise ProviderUnavailableError(
                "Analysis provider unavailable"
            ) from exc
