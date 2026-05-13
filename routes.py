from fastapi import APIRouter

import model_state
from prompt import chat_prompt
from schema import ModelResponse, UserRequest

bot = APIRouter()


@bot.post("/analyse", response_model=ModelResponse)
def analyse(request: UserRequest):
    response_chain = chat_prompt | model_state.MODEL
    response = response_chain.invoke({"input": request.query})
    return ModelResponse(response=response.content)
