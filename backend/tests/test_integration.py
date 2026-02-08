"""Integration tests for the Todo AI Chatbot feature."""
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select
from unittest.mock import patch
import os
from main import app  # Adjust based on your app structure
from models import User, Conversation, Message, Task
from db import engine, create_tables_sync

# Create tables before running tests
create_tables_sync()


@pytest.fixture
def client():
    """Create a test client for the API."""
    return TestClient(app)


@pytest.fixture
def db_session():
    """Create a database session for testing."""
    with Session(engine) as session:
        yield session


@patch.dict(os.environ, {"GOOGLE_GEMINI_API_KEY": "fake-key-for-testing"})
def test_complete_chat_flow(client, db_session):
    """Test the complete chat flow from message to response."""
    # Create a test user
    user = User(
        id="test_user_123",
        email="test@example.com",
        name="Test User",
        hashed_password="hashed_fake_password"
    )
    db_session.add(user)
    db_session.commit()

    # Mock the agent response to simulate adding a task
    with patch('backend.agents.runner.ChatAgent.process_message') as mock_process:
        mock_process.return_value = {
            "response": "Task 'Buy groceries' added ✓",
            "tool_calls": [{
                "name": "add_task",
                "arguments": {"title": "Buy groceries"}
            }],
            "user_id": "test_user_123"
        }

        # Make a request to add a task
        headers = {"Authorization": "Bearer fake_jwt_token"}
        response = client.post(
            f"/api/{user.id}/chat",
            json={"message": "add task Buy groceries"},
            headers=headers
        )

        # Verify the response
        assert response.status_code == 200
        response_data = response.json()
        assert "response" in response_data
        assert "conversation_id" in response_data
        assert "Buy groceries" in response_data["response"]

    # Verify that a conversation was created
    conversation = db_session.query(Conversation).filter(
        Conversation.user_id == user.id
    ).first()
    assert conversation is not None

    # Verify that messages were stored
    messages = db_session.query(Message).filter(
        Message.conversation_id == conversation.id
    ).all()
    assert len(messages) == 2  # User message + AI response


@patch.dict(os.environ, {"GOOGLE_GEMINI_API_KEY": "fake-key-for-testing"})
def test_user_isolation(client, db_session):
    """Test that users cannot access each other's conversations."""
    # Create two test users
    user1 = User(
        id="user1",
        email="user1@example.com",
        name="User 1",
        hashed_password="hashed_fake_password"
    )
    user2 = User(
        id="user2",
        email="user2@example.com",
        name="User 2",
        hashed_password="hashed_fake_password"
    )
    db_session.add(user1)
    db_session.add(user2)
    db_session.commit()

    # Mock agent response for both users
    with patch('backend.agents.runner.ChatAgent.process_message'):
        # User 1 creates a conversation
        headers1 = {"Authorization": "Bearer fake_jwt_token_for_user1"}
        response1 = client.post(
            f"/api/{user1.id}/chat",
            json={"message": "Hello, I'm user 1"},
            headers=headers1
        )
        assert response1.status_code == 200
        conv_data = response1.json()
        user1_conversation_id = conv_data["conversation_id"]

        # User 2 tries to access user 1's conversation
        headers2 = {"Authorization": "Bearer fake_jwt_token_for_user2"}
        response2 = client.post(
            f"/api/{user2.id}/chat?conversation_id={user1_conversation_id}",
            json={"message": "Trying to access user 1's conversation"},
            headers=headers2
        )

        # This should fail with a 403 Forbidden error
        assert response2.status_code == 403


def test_conversation_expiry():
    """Test the conversation expiry functionality."""
    # This test would require access to the cleanup function
    # which might need to be imported or tested differently
    pass