from service import TaskService
from providers import MockProvider


def test_task_service():
    service = TaskService(MockProvider())
    result = service.analyze("Тестове завдання")

    assert result.category == "Тестова категорія"
    assert result.recommendation == (
        "Тестова рекомендація. Пріоритет: Середній."
    )
