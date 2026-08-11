from fastapi.testclient import TestClient

from main import app


client = TestClient(app)


def test_get_all_classes() -> None:
    response = client.get("/classes")

    assert response.status_code == 200
    assert response.json() == [
        {"id": 1, "name": "Amazon"},
        {"id": 2, "name": "Assassin"},
        {"id": 3, "name": "Barbarian"},
        {"id": 4, "name": "Druid"},
        {"id": 5, "name": "Necromancer"},
        {"id": 6, "name": "Paladin"},
        {"id": 7, "name": "Sorceress"},
    ]


def test_get_class_by_id() -> None:
    response = client.get("/classes/6")

    assert response.status_code == 200
    assert response.json() == {
        "id": 6,
        "name": "Paladin",
    }


def test_get_missing_class() -> None:
    response = client.get("/classes/999")

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Class with ID 999 not found",
    }


def test_get_class_with_invalid_id_type() -> None:
    response = client.get("/classes/not-a-number")

    assert response.status_code == 422