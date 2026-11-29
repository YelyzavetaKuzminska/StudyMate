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


@pytest.mark.parametrize("error_type", [ConnectionError, TimeoutError])
def test_specific_provider_errors(error_type):
    class TestProvider:
        def analyze(self, task: str):
            raise error_type("Provider failure")

    service = TaskService(TestProvider())

    with pytest.raises(ProviderUnavailableError):
        service.analyze("Тестове завдання")


def test_unexpected_error_is_not_hidden():
    class TestProvider:
        def analyze(self, task: str):
            raise ValueError("Unexpected error")

    service = TaskService(TestProvider())

    with pytest.raises(ValueError):
        service.analyze("Тестове завдання")
