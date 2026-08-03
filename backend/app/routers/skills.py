from fastapi import APIRouter, HTTPException
from app.services.skill_service import get_skills_by_class, find_skill_by_id_and_class_id
from app.services.class_service import find_class_by_id

router = APIRouter(
    prefix="/classes/{class_id}/skills",
    tags=["skills"]
)

@router.get("")
def get_class_skills(class_id: int) -> list[dict]:
    if find_class_by_id(class_id) is None:
        raise HTTPException(
            status_code=404,
            detail=f"Class with ID {class_id} not found",
        )

    return get_skills_by_class(class_id)

@router.get("/{skill_id}")
def get_skill_from_class(class_id: int, skill_id: int) -> dict:
    skill = find_skill_by_id_and_class_id(class_id, skill_id)

    if skill == None:
         raise HTTPException(
                    status_code=404,
                    detail=f"Skill {skill_id} was not found for class {class_id}",
                )
    return skill

