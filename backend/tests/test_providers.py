from fastapi.testclient import TestClient
from main import app, get_provider
from providers import MockProvider


def test_mock_provider():
    app.dependency_overrides[get_provider] = MockProvider

    try:
        client = TestClient(app)
        response = client.post(
            "/analyze",
            json={"task": "Тестове завдання"}
        )

        assert response.status_code == 200
        assert response.json() == {
            "category": "Тестова категорія",
            "recommendation": "Тестова рекомендація. Пріоритет: Середній."
        }
    finally:
        app.dependency_overrides.pop(get_provider, None)
