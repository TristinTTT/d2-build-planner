from fastapi import APIRouter, HTTPException

from app.models.build import Build, BuildCreate
from app.services.build_service import validate_build, save_build, update_build as update_saved_build, find_build_by_id


router = APIRouter(
    prefix="/builds",
    tags=["builds"],
)

@router.post("", response_model=Build, status_code=201)
def create_build(build: BuildCreate) -> Build:
    error = validate_build(build)

    if error is not None:
        raise HTTPException(
            status_code=error.status_code,
            detail=error.detail,
        )

    return save_build(build)

@router.put("/{build_id}", response_model=Build)
def update_build(build_id: int, build: BuildCreate) -> Build:
    error = validate_build(build)

    if error is not None:
        raise HTTPException(
            status_code=error.status_code,
            detail=error.detail,
        )

    updated_build = update_saved_build(build_id, build)

    if updated_build is None:
        raise HTTPException(
            status_code=404,
            detail=f"Build with ID {build_id} not found",
        )

    return updated_build

@router.get("/{build_id}", response_model= Build, status_code = 202)
def get_build_by_id(build_id: int) -> Build:
    build = find_build_by_id(build_id)
    
    if build is None:
        raise HTTPException(
            status_code=404,
            detail= f"Build with ID {build_id} not found"
        )
    
    return build
        