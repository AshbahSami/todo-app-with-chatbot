"""Tests for the chat API endpoint."""
import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select
from main import app  # Adjust the import based on your app structure
from models import User, Task, Conversation, Message
from db import engine
from unittest.mock import patch
import os


@pytest.fixture
def client():
    """Create a test client for the API."""
    return TestClient(app)


@pytest.fixture
def db_session():
    """Create a database session for testing."""
    with Session(engine) as session:
        yield session


def test_chat_endpoint_requires_auth(client):
    """Test that the chat endpoint requires authentication."""
    response = client.post("/api/user123/chat", json={"message": "Hello"})
    assert response.status_code in [401, 403]  # Either unauthenticated or forbidden


@patch.dict(os.environ, {"GOOGLE_GEMINI_API_KEY": "fake-key-for-testing"})
def test_chat_endpoint_success(client, db_session):
    """Test successful chat interaction."""
    # Create a test user
    user = User(
        id="test_user_123",
        email="test@example.com",
        name="Test User",
        hashed_password="hashed_fake_password"
    )
    db_session.add(user)
    db_session.commit()

    # Mock the agent response
    with patch('backend.agents.runner.ChatAgent.process_message') as mock_process:
        mock_process.return_value = {
            "response": "Task 'Buy groceries' added ✓",
            "tool_calls": [],
            "user_id": "test_user_123"
        }

        # Make a request to the chat endpoint
        headers = {"Authorization": "Bearer fake_jwt_token"}
        response = client.post(
            f"/api/{user.id}/chat",
            json={"message": "add task Buy groceries"},
            headers=headers
        )

        # Assertions
        assert response.status_code == 200
        response_data = response.json()
        assert "response" in response_data
        assert "conversation_id" in response_data


def test_chat_endpoint_user_isolation(client, db_session):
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

    # Attempt to access user2's endpoint with user1's ID
    headers = {"Authorization": "Bearer fake_jwt_token_for_user1"}
    response = client.post(
        f"/api/{user2.id}/chat",  # Trying to access user2's endpoint
        json={"message": "Hello"},
        headers=headers
    )

    # Should be forbidden since the token doesn't match the path user_id
    assert response.status_code == 403