"""Chat API endpoint for the Todo AI Chatbot."""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session
from typing import Dict, Any, Optional
from datetime import datetime
from db import get_db, get_db_sync
from dependencies import get_current_user
from models import User, Conversation, Message
from services.chat_service import ChatService
from pydantic import BaseModel


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    response: str
    conversation_id: str


router = APIRouter()


@router.post("/{user_id}/chat", response_model=ChatResponse)
async def chat(
    user_id: str,
    chat_request: ChatRequest,
    conversation_id: Optional[str] = Query(None, description="Existing conversation ID to continue"),
    current_user: User = Depends(get_current_user),
    session: Session = Depends(get_db_sync)
) -> ChatResponse:
    """
    Chat endpoint that processes user input through the AI agent.

    Args:
        user_id: The ID of the user in the path
        chat_request: The chat message from the user
        conversation_id: Optional existing conversation ID to continue
        current_user: The authenticated user (from JWT)
        session: Database session

    Returns:
        ChatResponse with the AI's response and conversation ID
    """
    # Verify that the user_id in the path matches the authenticated user
    if current_user.id != user_id:
        raise HTTPException(status_code=403, detail="Forbidden: user_id mismatch")

    # Load or create conversation
    if conversation_id:
        # Try to load existing conversation
        conversation = session.get(Conversation, conversation_id)

        # Verify that the conversation belongs to the user
        if not conversation or conversation.user_id != user_id:
            raise HTTPException(status_code=403, detail="Forbidden: conversation does not belong to user")
    else:
        # Create or get the most recent conversation for the user
        conversation = session.query(Conversation).filter(
            Conversation.user_id == user_id
        ).order_by(Conversation.created_at.desc()).first()

    if not conversation:
        # Create a new conversation if none exists
        conversation = Conversation(user_id=user_id)
        session.add(conversation)
        session.commit()
        session.refresh(conversation)

    # Create message in the conversation
    user_message = Message(
        conversation_id=conversation.id,
        role="user",
        content=chat_request.message
    )
    session.add(user_message)
    session.commit()

    # Process the message using the chat service
    chat_service = ChatService()
    result = chat_service.process_user_message(session, user_id, chat_request.message)

    # Create response message
    response_message = Message(
        conversation_id=conversation.id,
        role="assistant",
        content=result["response"]
    )
    session.add(response_message)
    session.commit()

    # Update conversation's updated_at timestamp
    conversation.updated_at = datetime.utcnow()
    session.add(conversation)
    session.commit()

    return ChatResponse(
        response=result["response"],
        conversation_id=conversation.id
    )