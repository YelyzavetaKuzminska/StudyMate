from domain import TaskAnalysis
from providers import TaskProvider


class TaskService:
    def __init__(self, provider: TaskProvider):
        self.provider = provider

    def analyze(self, task: str) -> TaskAnalysis:
        return self.provider.analyze(task)
