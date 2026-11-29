import pytest

from errors import ProviderUnavailableError
from service import TaskService


class FailingProvider:
    def analyze(self, task: str):
        raise RuntimeError("Provider unavailable")


def test_provider_unavailable_error():
    service = TaskService(FailingProvider())

    with pytest.raises(ProviderUnavailableError):
        service.analyze("Тестове завдання")
