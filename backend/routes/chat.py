
import logging

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from database.connection import get_db
from database.models import Conversation, Message
from services.llm import generate_answer
from services.rag import search_similar_chunks
from schemas import ChatRequest, ChatResponse

router = APIRouter(tags=["chat"])


@router.post(
    "/chat",
    response_model=ChatResponse,
    responses={
        400: {"description": "Message cannot be empty"},
        404: {"description": "Conversation not found"},
        500: {"description": "Chat processing failed"},
        503: {"description": "AI service temporarily unavailable"}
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
        raise HTTPException(
            status_code=404,
            detail="Conversation not found."
        )

    try:
        # Save the user's message
        user_message = Message(
            conversation_id=request.conversation_id,
            role="user",
            content=request.message
        )

        db.add(user_message)
        db.flush()

        # Improve retrieval for general summary requests
        retrieval_query = request.message

        if any(
            word in request.message.lower()
            for word in ["summarise", "summarize", "summary"]
        ):
            retrieval_query = (
                "Summarize all uploaded financial documents, "
                "bills, receipts, expenses, vendors, dates and amounts."
            )

        # Retrieve relevant document chunks from FAISS
        document_context = search_similar_chunks(
            conversation_id=request.conversation_id,
            query=retrieval_query,
            top_k=5
        )

        # Generate an answer using the retrieved context
        answer = generate_answer(
            question=request.message,
            context=document_context
        )

        # Save the assistant's response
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
