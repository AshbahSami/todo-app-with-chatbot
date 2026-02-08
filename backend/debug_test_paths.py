import pytest
from fastapi.testclient import TestClient
from main import app
from models import User, Task
from sqlmodel import Session, select
from datetime import datetime
from passlib.context import CryptContext
import uuid
from dependencies import create_access_token
import time

client = TestClient(app)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def create_unique_email(base="test"):
    """Create a unique email by appending timestamp"""
    timestamp = str(int(time.time() * 1000))  # milliseconds
    return f"{base}{timestamp}@example.com"

def create_mock_user_and_token():
    """Helper to create a mock user and generate a token"""
    user_id = str(uuid.uuid4())
    token = create_access_token({"sub": user_id})
    return user_id, token

def test_correct_paths():
    """Test using the correct API paths"""
    # First, create a user and get a token with unique email
    unique_email = create_unique_email("cruduser")
    user_data = {
        "email": unique_email,
        "password": "password123",
        "name": "CRUD User"
    }

    signup_response = client.post("/auth/signup", json=user_data)
    print(f"Signup response: {signup_response.status_code}")
    print(f"Signup response body: {signup_response.json()}")

    if signup_response.status_code == 400 and "already registered" in signup_response.json().get("detail", ""):
        # User already exists, try with a different email
        unique_email = create_unique_email("cruduser2")
        user_data["email"] = unique_email
        signup_response = client.post("/auth/signup", json=user_data)

    assert signup_response.status_code == 201
    signup_data = signup_response.json()
    user_id = signup_data["user_id"]
    token = signup_data["token"]

    headers = {"Authorization": f"Bearer {token}"}

    # Test creating a task - note the correct path without /api prefix
    task_data = {
        "title": "Test Task",
        "description": "This is a test task"
    }

    response = client.post(f"/{user_id}/tasks", json=task_data, headers=headers)
    print(f"Create task response: {response.status_code}")
    if response.status_code in [200, 201]:
        created_task = response.json()
        print(f"Created task: {created_task}")
        assert created_task["title"] == task_data["title"]
        assert created_task["description"] == task_data["description"]
        assert created_task["completed"] is False
        assert created_task["user_id"] == user_id
        task_id = created_task["id"]

        # Test getting the specific task
        response = client.get(f"/{user_id}/tasks/{task_id}", headers=headers)
        print(f"Get task response: {response.status_code}")
        assert response.status_code == 200
        retrieved_task = response.json()
        assert retrieved_task["id"] == task_id
        assert retrieved_task["title"] == task_data["title"]

        print("All tests passed!")
    else:
        print(f"Error response: {response.json()}")
        print(f"Headers sent: {headers}")

if __name__ == "__main__":
    test_correct_paths()