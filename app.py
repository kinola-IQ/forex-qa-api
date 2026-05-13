import os

import uvicorn
from fastapi import FastAPI
from contextlib import asynccontextmanager
from langchain_google_genai import ChatGoogleGenAI
from tenacity import (
    retry,
    wait_random_exponential,
    stop_after_attempt,
)

import model_state
from routes import bot


@asynccontextmanager
async def lifespan(_app: FastAPI):
    """Initialize resources on startup."""
    model_state.MODEL = ChatGoogleGenAI(
        model="gemini-2.5-flash",
        api_key=os.environ["GOOGLE_API_KEY"],
    )
    yield


@retry(wait=wait_random_exponential(10, 40), stop=stop_after_attempt(5))
def create_app():
    """Create the FastAPI application and register routes."""
    app = FastAPI(lifespan=lifespan)
    app.include_router(bot, prefix="/v1")
    return app


server = create_app()

if __name__ == "__main__":
    uvicorn.run("app:server", host="0.0.0.0", port=8000, reload=True)
