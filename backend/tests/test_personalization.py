import pytest
import re
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


@pytest.mark.parametrize("minutes", [15, 30, 60])
def test_personalized_plan(minutes):
    task = "Терміново здати лабораторну роботу"

    original = client.post(
        "/analyze", json={"task": task}
    ).json()

    response = client.post(
        "/analyze",
        json={
            "task": task,
            "available_minutes": minutes
        }
    )

    assert response.status_code == 200
    result = response.json()
    assert result["category"] == original["category"]

    recommendation = result["recommendation"]
    assert f"План на {minutes} хв:" in recommendation
    assert "Пріоритет: Високий." in recommendation

    durations = re.findall(r"(\d+) хв —", recommendation)
    assert len(durations) == 3
    assert sum(map(int, durations)) == minutes


@pytest.mark.parametrize("minutes", [0, -15, 45, 120])
def test_invalid_minutes(minutes):
    response = client.post(
        "/analyze",
        json={
            "task": "Прочитати книгу",
            "available_minutes": minutes
        }
    )
    assert response.status_code == 422


def test_original_behavior():
    task = "Прочитати книгу у вільний час"

    original = client.post(
        "/analyze", json={"task": task}
    )

    explicit_null = client.post(
        "/analyze",
        json={"task": task, "available_minutes": None}
    )

    assert original.status_code == 200
    assert explicit_null.status_code == 200
    assert original.json() == explicit_null.json()
    assert "План на" not in original.json()["recommendation"]


def test_category_specific_plan():
    response = client.post(
        "/analyze",
        json={
            "task": "Прочитати книгу",
            "available_minutes": 30
        }
    )

    assert response.status_code == 200
    assert "прочитай матеріал" in response.json()["recommendation"]
