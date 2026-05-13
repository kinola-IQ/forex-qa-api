from pydantic import BaseModel

class UserRequest(BaseModel):
    query: str

class ModelResponse(BaseModel):
    response: str