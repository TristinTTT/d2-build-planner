from pydantic import BaseModel

class SkillAllocation(BaseModel):
    skill_id: int
    points: int

class BuildCreate(BaseModel):
    name: str
    class_id: int
    skills: list[SkillAllocation]

class Build(BuildCreate):
    id: int