from pathlib import Path
import json

app_dir = Path(__file__).resolve().parent.parent
skills_json = app_dir/ "data" / "skills.json"

with open(skills_json, "r", encoding="utf-8") as file:
    skill_list = json.load(file)

skills_by_class: dict[int,list[dict]] = {}

for skill in skill_list:
    class_id = skill["class_id"]

    if class_id not in skills_by_class:
        skills_by_class[class_id] = []

    skills_by_class[class_id].append(skill)


def get_skills_by_class(class_id: int) -> list[dict]:
    return skills_by_class.get(class_id, [])

def find_skill_by_id_and_class_id( class_id: int, skill_id: int) -> dict | None:
    class_skills = get_skills_by_class(class_id)

    for skill in class_skills:
        if skill["id"] == skill_id:
            return skill

    return None

def find_skill_by_id(skill_id: int) -> dict | None:
    for skill in skill_list:
        if skill["id"] == skill_id:
            return skill

    return None
