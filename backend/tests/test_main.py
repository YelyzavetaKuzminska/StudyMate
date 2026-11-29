import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.parametrize("task, category, priority", [
    ("Терміново здати лабораторну роботу",
     "Практичне завдання", "Високий"),
    ("Підготувати презентацію цього тижня",
     "Загальне навчальне завдання", "Середній"),
    ("Прочитати книгу у вільний час",
     "Читання та опрацювання матеріалу", "Низький"),
    ("Підготуватися до іспиту",
     "Підготовка до перевірки знань", "Середній"),
    ("Завдання не термінове",
     "Загальне навчальне завдання", "Низький"),
])
def test_analyze(task, category, priority):
    response = client.post("/analyze", json={"task": task})
    assert response.status_code == 200
    data = response.json()
    assert data["category"] == category
    assert f"Пріоритет: {priority}." in data["recommendation"]


@pytest.mark.parametrize("task", ["", "   "])
def test_empty_task(task):
    response = client.post("/analyze", json={"task": task})
    assert response.status_code == 400
