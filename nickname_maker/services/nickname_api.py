import json
import os
import re
from openai import OpenAI

MODEL_NAME = os.getenv("NICKNAME_MODEL", "gpt-6-luna")

client = OpenAI()


def _format_optional(value: object, fallback: str = "Not specified") -> str:
    if value is None:
        return fallback
    if isinstance(value, list):
        cleaned = [str(v).strip() for v in value if str(v).strip()]
        return ", ".join(cleaned) if cleaned else fallback
    text = str(value).strip()
    return text if text else fallback


def _extract_json(raw_text: str) -> dict:
    cleaned = raw_text.strip()
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    return json.loads(cleaned)


def generate_nickname(input_data: dict) -> dict:
    name = _format_optional(input_data.get("name"), "Anonymous")
    vibe = _format_optional(input_data.get("vibe"), "unique")
    age = _format_optional(input_data.get("age"))
    gender = _format_optional(input_data.get("gender"))
    mbti = _format_optional(input_data.get("mbti"))
    purpose = _format_optional(input_data.get("purpose"))
    interests = _format_optional(input_data.get("interests"))

    prompt = f"""
You are a nickname recommendation API.

Return ONLY valid JSON matching the schema below.
Do not include explanations, markdown fences, or extra keys.
If optional fields are "Not specified", do not force assumptions about them.
Reflect MBTI, purpose, and interests naturally in the themes and descriptions.

JSON schema:
{{
  "categories": [
    {{
      "theme": "string",
      "nicknames": [
        {{
          "name": "string",
          "description": "string"
        }}
      ]
    }}
  ]
}}

User input:
- Name: {name}
- Desired Vibe: {vibe}
- Age: {age}
- Gender: {gender}
- MBTI: {mbti}
- Purpose: {purpose}
- Interests: {interests}
""".strip()

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"},
    )

    content = response.choices[0].message.content or "{}"
    return _extract_json(content)