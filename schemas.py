from pydantic import BaseModel
from typing import List, Optional


class JobRoleCreate(BaseModel):
    title:            str
    category:         Optional[str] = None
    required_skills:  str
    preferred_skills: Optional[str] = None
    description:      Optional[str] = None
    experience_level: Optional[str] = "Entry Level"


class JobRoleOut(JobRoleCreate):
    id: int

    class Config:
        from_attributes = True
