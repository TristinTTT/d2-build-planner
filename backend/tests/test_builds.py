from fastapi.testclient import TestClient

from main import app


client = TestClient(app)

def test_proper_build() -> None:
    response = client.post(
        "/builds",
        json={
            "name": "Bowazon",
            "class_id": 1,
            "skills": [
                {
                    "skill_id": 1,
                    "points": 10,
                }
            ],
        },
    )

    assert response.status_code == 201
    assert response.json() == {
            "name": "Bowazon",
            "class_id": 1,
            "skills": [
                {
                    "skill_id": 1,
                    "points": 10,
                }
            ],
            "id": 1,
        }

def test_inproper_build() -> None:
    response = client.post(
        "/builds",
        json={
            "namee": "Bowazon",
            "class_id": 1,
            "skills": [
                {
                    "skill_id": 1,
                    "points": 10,
                }
            ],
        },
    )

    assert response.status_code == 422
    errors = response.json()["detail"]
    assert errors[0]["loc"] == ["body", "name"]

def test_build_with_invalid_class() -> None:
    response = client.post(
        "/builds",
        json={
            "name": "Impossible Build",
            "class_id": 999,
            "skills": [],
        },
    )

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Class with ID 999 not found",
    }

def test_build_with_nonexistent_skill() -> None:
    response = client.post(
        "/builds",
        json={
            "name": "Bad Bowazon",
            "class_id": 1,
            "skills": [
                {
                    "skill_id": 999,
                    "points": 10,
                }
            ],
        },
    )

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Skill with ID 999 not found",
    }

def test_build_with_wrong_class_skill() -> None:
    response = client.post(
            "/builds",
            json={
                "name": "Amazon, Not Assassin",
                "class_id": 1,
                "skills": [
                    {
                        "skill_id": 3,
                        "points": 10,
                    }
                ],
            },
        )

    assert response.status_code == 422 
    assert response.json() == {
        "detail": "Skill 3 does not belong to class 1"
    }

def test_build_with_negative_skill_point_amount() -> None:
    response = client.post(
            "/builds",
            json={
                "name": "Bowless Bowazaon",
                "class_id": 1,
                "skills": [
                    {
                        "skill_id": 2,
                        "points": -1,
                    }
                ],
            },
        )

    assert response.status_code == 422 
    assert response.json() == {
        "detail": "Skill points must be between 1 and 20"
    }

def test_build_with_too_many_skill_points() -> None:
    response = client.post(
            "/builds",
            json={
                "name": "Bowless Bowazaon",
                "class_id": 1,
                "skills": [
                    {
                        "skill_id": 2,
                        "points": 21,
                    }
                ],
            },
        )

    assert response.status_code == 422 
    assert response.json() == {
        "detail": "Skill points must be between 1 and 20"
    }

def test_get_build_by_id() -> None:
    create_responce = client.post(
        "/builds",
        json={
            "name": "Bowazon",
            "class_id": 1,
            "skills": [
                {
                    "skill_id": 1,
                    "points": 10,
                }
            ],
        },
    )

    build_id = create_responce.json()["id"]

    response = client.get(f"/builds/{build_id}")

    assert response.status_code == 202
    assert response.json() == create_responce.json()

def test_get_missing_build() -> None:
    response = client.get("/builds/999")

    assert response.status_code == 404
    assert response.json() == {"detail": "Build with ID 999 not found"}

def test_update_build() -> None:
    create_response = client.post(
        "/builds",
        json={
            "name": "Bowazon",
            "class_id": 1,
            "skills": [
                {
                    "skill_id": 1,
                    "points": 10,
                }
            ],
        },
    )

    build_id = create_response.json()["id"]

    response = client.put(
        f"/builds/{build_id}",
        json={
            "name": "Updated Bowazon",
            "class_id": 1,
            "skills": [
                {
                    "skill_id": 1,
                    "points": 15,
                }
            ],
        },
    )

    assert response.status_code == 200
    assert response.json() == {
        "id": build_id,
        "name": "Updated Bowazon",
        "class_id": 1,
        "skills": [
            {
                "skill_id": 1,
                "points": 15,
            }
        ],
    }

def test_update_missing_build() -> None:
    response = client.put(
        "/builds/999",
        json={
            "name": "Missing",
            "class_id": 1,
            "skills": [],
        },
    )

    assert response.status_code == 404
