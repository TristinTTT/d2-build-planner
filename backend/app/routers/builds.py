from fastapi import APIRouter, HTTPException

from app.models.build import Build, BuildCreate
from app.services.build_service import is_valid_class, is_valid_skill, is_valid_class_skill, is_valid_skill_points, save_build


router = APIRouter(
    prefix="/builds",
    tags=["builds"],
)

@router.post("", response_model=Build, status_code=201)
def create_build(build: BuildCreate) -> Build:
    if not is_valid_class(build.class_id):
        raise HTTPException(
            status_code = 404,
            detail=f"Class with ID {build.class_id} not found",
        )
    for skill in build.skills:
        if not is_valid_skill(skill.skill_id):
            raise HTTPException(
                status_code = 404,
                detail=f"Skill with ID {skill.skill_id} not found",
        )

        if not is_valid_class_skill(build.class_id, skill.skill_id):
            raise HTTPException(
                status_code = 422,
                detail=f"Skill {skill.skill_id} does not belong to class {build.class_id}",
        )

        if not is_valid_skill_points(skill.points):
            raise HTTPException(
                status_code= 422,
                detail="Skill points must be between 1 and 20",
        )
    return save_build(build)