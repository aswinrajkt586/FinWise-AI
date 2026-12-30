# Chat API endpoints.
# The route receives an HTTP request and delegates AI work to the service layer.

from fastapi import APIRouter
from pydantic import BaseModel
from services.llm import generate_answer

router = APIRouter(tags=["chat"])

class ChatRequest(BaseModel):
    message: str

@router.post("/chat")
def chat(request: ChatRequest):
    # Later: load conversation history from MySQL and pass it to the LLM.
    answer = generate_answer(request.message)
    return {"answer": answer}
