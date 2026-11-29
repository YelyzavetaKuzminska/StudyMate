from fastapi.testclient import TestClient
from main import app, get_provider


class FailingProvider:
    def analyze(self, task: str):
        raise RuntimeError("Provider unavailable")


def test_provider_failure():
    app.dependency_overrides[get_provider] = FailingProvider

    try:
        client = TestClient(app)
        response = client.post(
            "/analyze",
            json={"task": "Тестове завдання"}
        )

        assert response.status_code == 503
        assert response.json()["detail"] == (
            "Сервіс аналізу тимчасово недоступний"
        )
    finally:
        app.dependency_overrides.pop(get_provider, None)
