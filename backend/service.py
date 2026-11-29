from domain import TaskAnalysis
from providers import TaskProvider
from errors import ProviderUnavailableError


class TaskService:
    def __init__(self, provider: TaskProvider):
        self.provider = provider

    def analyze(self, task: str) -> TaskAnalysis:
        try:
            return self.provider.analyze(task)
        except (RuntimeError, ConnectionError, TimeoutError) as exc:
            raise ProviderUnavailableError(
                "Analysis provider unavailable"
            ) from exc
