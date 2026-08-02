from fastapi import APIRouter, HTTPException
from app.services.class_service import find_class_by_id, get_all_classes


router = APIRouter(
    prefix="/classes",
    tags=["classes"]
)



@router.get("")
def get_classes() -> list[dict]:
    return get_all_classes()

@router.get("/{class_id}")
def get_class(class_id: int) -> dict:
    character_class = find_class_by_id(class_id)

    if character_class is None:
        raise HTTPException(
            status_code=404,
            detail=f"Class with ID {class_id} not found",
        )
    return character_class