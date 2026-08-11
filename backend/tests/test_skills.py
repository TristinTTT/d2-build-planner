from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

def test_get_class_skills_amazon() -> None:
    response = client.get("/classes/1/skills")

    assert response.status_code == 200
    assert response.json() == [
        {
            "id": 1,
            "class_id": 1,
            "name": "Magic Arrow",
        },
        {
            "id": 2,
            "class_id": 1,
            "name": "Fire Arrow",
        },
    ]

def test_get_class_skills_nonexistant() -> None:
    response = client.get("/classes/999/skills")

    assert response.status_code == 404
    assert response.json() == {
        "detail":"Class with ID 999 not found"
    }

def test_get_specific_class_skill() -> None:
    response = client.get("/classes/1/skills/1")

    assert response.status_code == 200
    assert response.json() == {
            "id": 1,
            "class_id": 1,
            "name": "Magic Arrow",
        }
    

def test_get_missing_skill() -> None:
    response = client.get("/classes/1/skills/999")

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Skill 999 was not found for class 1",
    }


def test_skill_cannot_be_retrieved_from_wrong_class() -> None:
    response = client.get("/classes/2/skills/1")

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Skill 1 was not found for class 2",
    }


def test_get_skills_for_class_with_no_loaded_skills() -> None:
    response = client.get("/classes/7/skills")

    assert response.status_code == 200
    assert response.json() == []