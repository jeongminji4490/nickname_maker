from pydantic import BaseModel

from typing import Literal
from pydantic import BaseModel, Field, field_validator

MbtiType = Literal[
    "INTJ", "INTP", "ENTJ", "ENTP",
    "INFJ", "INFP", "ENFJ", "ENFP",
    "ISTJ", "ISFJ", "ESTJ", "ESFJ",
    "ISTP", "ISFP", "ESTP", "ESFP",
]

class NicknameRequest(BaseModel):
    # Required
    name: str = Field(..., min_length=1, max_length=50)
    vibe: str = Field(..., min_length=1, max_length=100)

    # Optional
    age: int | None = Field(default=None, ge=1, le=120)
    gender: str | None = Field(default=None, max_length=30)
    interests: list[str] = Field(default_factory=list, max_length=20)
    mbti: MbtiType | None = None
    purpose: str | None = Field(default=None, max_length=100)

    @field_validator("name", "vibe")
    @classmethod
    def strip_required_text(cls, value: str) -> str:
        cleaned = value.strip()
        if not cleaned:
            raise ValueError("must not be blank")
        return cleaned

    @field_validator("gender", "purpose", mode="before")
    @classmethod
    def normalize_optional_str(cls, value: object) -> str | None:
        if value is None:
            return None
        cleaned = str(value).strip()
        return cleaned or None

    @field_validator("mbti", mode="before")
    @classmethod
    def normalize_mbti(cls, value: object) -> str | None:
        if value is None:
            return None
        cleaned = str(value).strip().upper()
        return cleaned or None

    @field_validator("interests", mode="before")
    @classmethod
    def normalize_interests(cls, value: object) -> list[str]:
        if value is None:
            return []
        raw_items = value.split(",") if isinstance(value, str) else list(value)
        seen: set[str] = set()
        result: list[str] = []
        for item in raw_items:
            cleaned = str(item).strip()
            if cleaned and cleaned.lower() not in seen:
                seen.add(cleaned.lower())
                result.append(cleaned[:30])
        return result

class NickName(BaseModel):
    name: str
    description: str

class NicknameCategory(BaseModel):
    nicknames: list[NickName]
    theme: str

class NicknameInputSummary(BaseModel):
    name: str
    vibe: str
    age: int | None = None
    gender: str | None = None
    interests: list[str] = Field(default_factory=list)
    mbti: str | None = None
    purpose: str | None = None

class NicknameResponse(BaseModel):
    input: NicknameInputSummary
    categories: list[NicknameCategory]