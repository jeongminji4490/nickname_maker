from typing import TypedDict

class NicknameItem(TypedDict):
    name: str
    description: str

class NicknameCategory(TypedDict):
    theme: str
    nicknames: list[NicknameItem]

class NicknameInput(TypedDict):
    name: str
    vibe: str
    age: int | None
    gender: str | None
    interests: list[str]
    mbti: str | None
    purpose: str | None