import os
import httpx
import reflex as rx
from .schemas import NicknameCategory, NicknameInput

is_prod = os.getenv("APP_ENV") == "prod"
API_URL = "https://getuniquename.com/nickname" if is_prod else "http://fastapi:8000/nickname"

class State(rx.State):
    name: str = ""
    vibe: str = ""
    age_input: str = ""
    gender: str = ""
    interests_input: str = ""
    mbti: str = ""
    purpose: str = ""

    is_loading: bool = False
    error_message: str = ""
    info_message: str = ""
    success_message: str = ""

    has_result: bool = False
    result_input: NicknameInput = {
        "name": "",
        "vibe": "",
        "age": None,
        "gender": None,
        "interests": [],
        "mbti": None,
        "purpose": None,
    }
    categories: list[NicknameCategory] = []

    def set_name(self, value: str):
        self.name = value

    def set_vibe(self, value: str):
        self.vibe = value

    def set_age_input(self, value: str):
        self.age_input = value

    def set_gender(self, value: str):
        self.gender = value

    def set_interests_input(self, value: str):
        self.interests_input = value

    def set_mbti(self, value: str):
        self.mbti = value

    def set_purpose(self, value: str):
        self.purpose = value

    def _parse_age(self) -> tuple[int | None, str | None]:
        raw = self.age_input.strip()
        if not raw:
            return None, None
        try:
            parsed = int(raw)
        except ValueError:
            return None, "Age must be a valid number."
        if not (1 <= parsed <= 120):
            return None, "Age must be between 1 and 120."
        return parsed, None

    def _parse_interests(self) -> list[str]:
        seen: set[str] = set()
        result: list[str] = []
        for token in self.interests_input.split(","):
            cleaned = token.strip()
            if cleaned and cleaned.lower() not in seen:
                seen.add(cleaned.lower())
                result.append(cleaned)
        return result

    @rx.event
    async def submit_form(self):
        self.error_message = ""
        self.info_message = ""
        self.success_message = ""

        if not self.name.strip() or not self.vibe.strip():
            self.error_message = "Name and Desired Vibe are required!"
            return

        parsed_age, age_error = self._parse_age()
        if age_error:
            self.error_message = age_error
            return

        interests = self._parse_interests()
        gender = self.gender.strip() or None
        mbti = self.mbti.strip() or None
        purpose = self.purpose.strip() or None

        payload = {
            "name": self.name.strip(),
            "vibe": self.vibe.strip(),
            "age": parsed_age,
            "gender": gender,
            "interests": interests,
            "mbti": mbti,
            "purpose": purpose,
        }

        self.is_loading = True
        yield

        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(API_URL, json=payload)

            if response.status_code == 200:
                data = response.json()
                raw_input = data.get("input") or {}
                self.result_input = {
                    "name": raw_input.get("name", payload["name"]),
                    "vibe": raw_input.get("vibe", payload["vibe"]),
                    "age": raw_input.get("age", parsed_age),
                    "gender": raw_input.get("gender", gender),
                    "interests": raw_input.get("interests", interests),
                    "mbti": raw_input.get("mbti", mbti),
                    "purpose": raw_input.get("purpose", purpose),
                }
                self.categories = data.get("categories", [])
                self.has_result = True
                self.success_message = "Nicknames generated successfully!"
            else:
                detail = response.text[:200]
                self.error_message = (
                    f"Request failed ({response.status_code}): {detail}"
                )
        except httpx.ConnectError:
            self.error_message = "Cannot connect to FastAPI server."
            self.info_message = "Run `uvicorn main:app --reload` or check Docker network."
        except httpx.TimeoutException:
            self.error_message = "Request timed out while generating nicknames."
        except Exception as e:
            self.error_message = f"Unexpected error: {e}"
        finally:
            self.is_loading = False