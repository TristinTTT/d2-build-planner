from app.models.build import Build, BuildCreate, SkillAllocation
from app.services.class_service import find_class_by_id
from app.services.skill_service import find_skill_by_id_and_class_id, find_skill_by_id

builds: dict[int, Build] = {}
next_build_id = 1

def save_build(build_data:BuildCreate) ->    Build:
    global next_build_id

    build = Build(
        id = next_build_id,
        **build_data.model_dump(),
        )

    builds[next_build_id] = build
    next_build_id += 1

    return build

def is_valid_class(class_id: int) -> bool:
    return find_class_by_id(class_id) is not None

def is_valid_skill(skill_id: int) -> bool:
    return find_skill_by_id(skill_id) is not None

def is_valid_class_skill(class_id: int, skill_id: int) -> bool:
    return find_skill_by_id_and_class_id(class_id,skill_id) is not None

def is_valid_skill_points(points:int) -> bool:
    return 1 <= points <= 20

def is_valid_skillallocation(class_id: int,skill: SkillAllocation) -> bool:
    return is_valid_class_skill(class_id, skill.skill_id) and is_valid_skill_points(skill.points)

def check_valid_skills(class_id: int,skills: list[SkillAllocation]) -> bool:
    return all(
        is_valid_skillallocation(class_id, skill)
        for skill in skills
    )