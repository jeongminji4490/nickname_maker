from fastapi import FastAPI
from nickname_maker.models.nickname import NicknameRequest, NicknameResponse
from nickname_maker.services.nickname_api import generate_nickname

app = FastAPI()

@app.post("/nickname", response_model=NicknameResponse)
def recommend_nickname(input: NicknameRequest):
    gpt_result = generate_nickname(input.model_dump())
    
    return {
        "input": input,
        "categories": gpt_result["categories"]
    }