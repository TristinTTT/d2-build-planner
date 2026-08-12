from fastapi import APIRouter, HTTPException

from app.models.build import Build, BuildCreate
from app.services.build_service import validate_build, save_build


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