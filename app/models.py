from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Optional

from pydantic import BaseModel, Field, field_validator


class CandidateCreate(BaseModel):
    name: str = Field(min_length=1, max_length=200)
    email: Optional[str] = Field(default=None, max_length=320)

    @field_validator("email")
    @classmethod
    def validate_email(cls, v: Optional[str]) -> Optional[str]:
        if v is None:
            return None
        v = v.strip()
        if "@" not in v or "." not in v.split("@")[-1]:
            raise ValueError("Invalid email")
        return v


class ParsedResume(BaseModel):
    name: str
    email: Optional[str] = None
    skills: list[str] = Field(default_factory=list)


class CandidateInDB(BaseModel):
    id: str
    name: str
    email: Optional[str] = None
    created_at: datetime
    resume_path: Optional[str] = None
    parsed_data: Optional[dict[str, Any]] = None


def utc_now() -> datetime:
    return datetime.now(timezone.utc)

