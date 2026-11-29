from domain import TaskAnalysis
from typing import Protocol
from task_analyzer import analyze_task_text


class TaskProvider(Protocol):
    def analyze(self, task: str) -> TaskAnalysis:
        ...


class RealProvider:
    def analyze(self, task: str) -> TaskAnalysis:
        category, recommendation = analyze_task_text(task)
        return TaskAnalysis(category, recommendation)


class MockProvider:
    def analyze(self, task: str) -> TaskAnalysis:
        return TaskAnalysis(
            "Тестова категорія",
            "Тестова рекомендація. Пріоритет: Середній."
        )
