from typing import Annotated
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session


from database.connection import Base, engine, get_db
from database import models
from schemas import ConversationCreate, ConversationResponse, ConversationUpdate, MessageCreate, MessageResponse,ChatRequest , ChatResponse
from routes.chat import router as chat_router
from routes.documents import router as documents_router

app = FastAPI(title="FinWise AI")


app.include_router(chat_router)
app.include_router(documents_router)



# Create database tables
Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"message": "FinWise AI backend is running"}


DbSession = Annotated[Session, Depends(get_db)]


@app.get("/db-health")
def database_health(db: DbSession):
    db.execute(text("SELECT 1"))
    return {"database": "connected"}


@app.post("/conversations", response_model=ConversationResponse)
def create_conversation(conversation: ConversationCreate, db: DbSession):
    new_conversation = models.Conversation(
        title=conversation.title,
        user_id=1  # Placeholder for user_id; replace with actual user ID in production
     
    )
    db.add(new_conversation)
    db.commit()
    db.refresh(new_conversation)
    return new_conversation

@app.get("/conversations/{user_id}", response_model=list[ConversationResponse])
def get_conversations(user_id: int, db: DbSession):
    conversations = (
        db.query(models.Conversation)
        .filter(models.Conversation.user_id == user_id)
        .all()
    )

    return conversations


@app.put("/conversations/{conversation_id}",
            response_model=ConversationResponse,
            responses={404: {"description": "Conversation not found"}})
def update_conversation(
    conversation_id: int,
    conversation: ConversationUpdate,
    db: DbSession
):
    existing_conversation = (
        db.query(models.Conversation)
        .filter(models.Conversation.id == conversation_id)
        .first()
    )

    if existing_conversation is None:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    existing_conversation.title = conversation.title

    db.commit()
    db.refresh(existing_conversation)

    return existing_conversation


@app.delete(
    "/conversations/{conversation_id}",
    responses={
        404: {"description": "Conversation not found"}
    }
)
def delete_conversation(
    conversation_id: int,
    db: DbSession
):
    existing_conversation = (
        db.query(models.Conversation)
        .filter(models.Conversation.id == conversation_id)
        .first()
    )

    if existing_conversation is None:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    db.delete(existing_conversation)
    db.commit()

    return {
        "message": "Conversation deleted successfully"
    }


@app.post(
    "/messages",
    response_model=MessageResponse,
    responses={
        404: {"description": "Conversation not found"}
    }
)
def create_message(
    message: MessageCreate,
    db: DbSession
):
    existing_conversation = (
        db.query(models.Conversation)
        .filter(
            models.Conversation.id == message.conversation_id
        )
        .first()
    )

    if existing_conversation is None:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    new_message = models.Message(
        conversation_id=message.conversation_id,
        role=message.role,
        content=message.content
    )

    db.add(new_message)
    db.commit()
    db.refresh(new_message)

    return new_message


@app.get(
    "/messages/{conversation_id}",
    response_model=list[MessageResponse],
    responses={
            404: {"description": "Conversation not found"}
    }
)
def get_messages(
    conversation_id: int,
    db: DbSession
):
    
    conversation = (
        db.query(models.Conversation)
        .filter(models.Conversation.id == conversation_id)
        .first()
    )

    if not conversation:
        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )


    messages = (
        db.query(models.Message)
        .filter(
            models.Message.conversation_id == conversation_id
        )
        .order_by(models.Message.created_at.asc())
        .all()
    )

    return messages


def chat(request: ChatRequest):
    user_message = request.message.strip()

    if not user_message:
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    return {
        "reply": f"FinWise received your message: {user_message}. Gemini integration is coming next."
    }