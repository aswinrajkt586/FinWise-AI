
import logging

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from database.connection import get_db
from database.models import Conversation, Message
from services.llm import generate_answer
from schemas import ChatRequest, ChatResponse

router = APIRouter(tags=["chat"])


@router.post(
    "/chat",
    response_model=ChatResponse,
    responses={
        400: {"description": "Message cannot be empty"},
        404: {"description": "Conversation not found"},
        500: {"description": "AI service unavailable"}
    }
)
def chat(request: ChatRequest, db: Session = Depends(get_db)):

    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty."
        )

    conversation = db.query(Conversation).filter(
        Conversation.id == request.conversation_id
    ).first()

    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found.")


    try:
        user_message = Message(
            conversation_id=request.conversation_id,
            role="user",
            content=request.message
        )
        db.add(user_message)
        db.flush()

        answer = generate_answer(request.message)

        assistant_message = Message(
            conversation_id=request.conversation_id,
            role="assistant",
            content=answer
        )
        db.add(assistant_message)

        db.commit()

        return {"reply": answer}



    except Exception as error:
        db.rollback()
        logging.exception("Chat processing failed: %s", error)
        raise HTTPException(
            status_code=500,
            detail="Unable to process chat request."
        )