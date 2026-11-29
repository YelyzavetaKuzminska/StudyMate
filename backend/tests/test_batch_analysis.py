from fastapi.testclient import TestClient
from main import app, get_provider
from providers import MockProvider

client = TestClient(app)


def test_batch_analysis():
    app.dependency_overrides[get_provider] = MockProvider

    try:
        response = client.post(
            "/analyze/batch",
            json={"tasks": ["Завдання 1", "Завдання 2"]}
        )

        assert response.status_code == 200
        assert len(response.json()["results"]) == 2
    finally:
        app.dependency_overrides.pop(get_provider, None)


def test_empty_batch():
    response = client.post(
        "/analyze/batch",
        json={"tasks": []}
    )

    assert response.status_code == 400


def test_batch_with_empty_task():
    response = client.post(
        "/analyze/batch",
        json={"tasks": ["Завдання", ""]}
    )

    assert response.status_code == 400
