from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, TYPE_CHECKING
from datetime import datetime, timedelta
import uuid
from passlib.context import CryptContext

# Create password context - using pbkdf2_sha256 as primary for better compatibility
pwd_context = CryptContext(schemes=["pbkdf2_sha256", "bcrypt"], deprecated="auto")

if TYPE_CHECKING:
    from .schemas.task import TaskRead, TaskUpdate


class User(SQLModel, table=True):
    """User model representing an authenticated user identified by user_id from JWT token"""
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True, description="Unique identifier for the user from JWT token")
    email: str = Field(sa_column_kwargs={"unique": True}, description="Email address of the user")
    name: str = Field(sa_column_kwargs={"nullable": False}, description="Display name of the user")
    hashed_password: str = Field(description="Hashed password for the user")

    # Relationships to tasks and conversations
    tasks: list["Task"] = Relationship(back_populates="user")
    conversations: list["Conversation"] = Relationship(back_populates="user")

    def verify_password(self, plain_password: str) -> bool:
        return pwd_context.verify(plain_password, self.hashed_password)


class Task(SQLModel, table=True):
    """Task model representing a user's todo item with title, description, completion status, timestamps, and user_id foreign key"""
    id: int = Field(default=None, primary_key=True, description="Unique identifier for the task")
    title: str = Field(min_length=1, max_length=200, description="Task title (1-200 characters)")
    description: Optional[str] = Field(default=None, max_length=1000, description="Optional task description (≤1000 characters)")
    completed: bool = Field(default=False, description="Whether the task is completed", sa_column_kwargs={"index": True})
    user_id: str = Field(description="ID of the user who owns this task", foreign_key="user.id", sa_column_kwargs={"index": True})
    created_at: datetime = Field(default_factory=datetime.utcnow, description="When the task was created", sa_column_kwargs={"index": True})
    updated_at: datetime = Field(default_factory=datetime.utcnow, description="When the task was last updated", sa_column_kwargs={"index": True})

    # Relationship to user
    user: Optional[User] = Relationship(back_populates="tasks")


class Conversation(SQLModel, table=True):
    """Conversation model representing a chat session with user_id foreign key and timestamps"""
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True, description="Unique identifier for the conversation")
    user_id: str = Field(description="ID of the user who owns this conversation", foreign_key="user.id", sa_column_kwargs={"index": True})
    title: Optional[str] = Field(default=None, max_length=200, description="Auto-generated title based on conversation content")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="When the conversation was created", sa_column_kwargs={"index": True})
    updated_at: datetime = Field(default_factory=datetime.utcnow, description="When the conversation was last updated", sa_column_kwargs={"index": True})

    # Relationship to user and messages
    user: Optional[User] = Relationship(back_populates="conversations")
    messages: list["Message"] = Relationship(back_populates="conversation")

    @property
    def is_expired(self) -> bool:
        """Check if the conversation is older than 30 days."""
        return (datetime.utcnow() - self.updated_at) > timedelta(days=30)


class Message(SQLModel, table=True):
    """Message model representing a chat message with role, content, timestamps, and conversation_id foreign key"""
    id: str = Field(default_factory=lambda: str(uuid.uuid4()), primary_key=True, description="Unique identifier for the message")
    conversation_id: str = Field(description="ID of the conversation this message belongs to", foreign_key="conversation.id", sa_column_kwargs={"index": True})
    role: str = Field(max_length=20, description="Role of the message sender (user/system/assistant)", sa_column_kwargs={"index": True})
    content: str = Field(description="Text content of the message")
    message_type: str = Field(default="text", max_length=20, description="Type of message (text/command/action_confirmation)")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Time when the message was created", sa_column_kwargs={"index": True})

    # Relationship to conversation
    conversation: Optional[Conversation] = Relationship(back_populates="messages")