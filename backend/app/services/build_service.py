from dataclasses import dataclass

from app.models.build import Build, BuildCreate, SkillAllocation
from app.services.class_service import find_class_by_id
from app.services.skill_service import find_skill_by_id_and_class_id, find_skill_by_id


builds: dict[int, Build] = {}
next_build_id = 1

@dataclass
class ValidationError:
    status_code: int
    detail: str

def save_build(build_data: BuildCreate) -> Build:
    global next_build_id

    build = Build(
        id=next_build_id,
        **build_data.model_dump(),
    )

    builds[next_build_id] = build
    next_build_id += 1

    return build

def update_build(
    build_id: int,
    build_data: BuildCreate,
) -> Build | None:
    if build_id not in builds:
        return None

    build = Build(
        id=build_id,
        **build_data.model_dump(),
    )

    builds[build_id] = build

    return build

def find_build_by_id(build_id: int) -> Build | None:
    return builds.get(build_id)

def is_valid_class(class_id: int) -> bool:
    return find_class_by_id(class_id) is not None

def is_valid_skill(skill_id: int) -> bool:
    return find_skill_by_id(skill_id) is not None

def is_valid_class_skill(class_id: int, skill_id: int) -> bool:
    return find_skill_by_id_and_class_id(class_id,skill_id) is not None

def is_valid_skill_points(points:int) -> bool:
    return 1 <= points <= 20

def validate_skill_allocation(class_id: int,skill: SkillAllocation) -> ValidationError | None:
     if not is_valid_skill(skill.skill_id):
        return ValidationError(
            status_code=404,
            detail=f"Skill with ID {skill.skill_id} not found",
        )
     
     if not is_valid_class_skill(class_id, skill.skill_id):
        return ValidationError(
            status_code=422,
            detail=f"Skill {skill.skill_id} does not belong to class {class_id}",
        )
     
     if not is_valid_skill_points(skill.points):
        return ValidationError(
            status_code=422,
            detail="Skill points must be between 1 and 20",
        )
     
     return None

def validate_build(build: BuildCreate) -> ValidationError | None:
    if not is_valid_class(build.class_id):
        return ValidationError(
            status_code=404,
            detail=f"Class with ID {build.class_id} not found",
        )

    for skill in build.skills:
        error = validate_skill_allocation(build.class_id, skill)

        if error is not None:
            return error

    return None
