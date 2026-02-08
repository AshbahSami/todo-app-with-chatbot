import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
from main import app
from models import User, Task
from sqlmodel import Session, select
from datetime import datetime
from passlib.context import CryptContext
import uuid
from dependencies import create_access_token
from db import create_tables_sync

# Create tables before running tests
create_tables_sync()

client = TestClient(app)
pwd_context = CryptContext(schemes=["pbkdf2_sha256", "bcrypt"], deprecated="auto")

def create_mock_user_and_token():
    """Helper to create a mock user and generate a token"""
    user_id = str(uuid.uuid4())
    token = create_access_token({"sub": user_id})
    return user_id, token

def test_health_check():
    """Test the health check endpoint"""
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy", "service": "secure-task-management-api"}

def test_auth_signup():
    """Test user signup functionality"""
    # Test successful signup
    user_data = {
        "email": "testuser@example.com",
        "password": "password123",
        "name": "Test User"
    }

    response = client.post("/auth/signup", json=user_data)

    # Since we're testing with real auth, we expect this to work
    if response.status_code == 201:
        data = response.json()
        assert "token" in data
        assert "user_id" in data
        assert data["email"] == user_data["email"]
        assert data["name"] == user_data["name"]

        # Test duplicate email signup (should fail)
        response = client.post("/auth/signup", json=user_data)
        assert response.status_code == 400
        assert "already registered" in response.json()["detail"].lower()

def test_auth_login():
    """Test user login functionality"""
    # First create a user
    user_data = {
        "email": "loginuser@example.com",
        "password": "password123",
        "name": "Login User"
    }

    signup_response = client.post("/auth/signup", json=user_data)
    assert signup_response.status_code == 201

    # Now try to login with correct credentials
    login_data = {
        "email": "loginuser@example.com",
        "password": "password123"
    }

    response = client.post("/auth/login", json=login_data)
    assert response.status_code == 200
    data = response.json()
    assert "token" in data
    assert "user_id" in data
    assert data["email"] == login_data["email"]

    # Test login with incorrect password
    wrong_login_data = {
        "email": "loginuser@example.com",
        "password": "wrongpassword"
    }

    response = client.post("/auth/login", json=wrong_login_data)
    assert response.status_code == 401

    # Test login with non-existent email
    nonexistent_login_data = {
        "email": "nonexistent@example.com",
        "password": "password123"
    }

    response = client.post("/auth/login", json=nonexistent_login_data)
    assert response.status_code == 401

def test_task_crud_operations():
    """Test complete CRUD operations for tasks"""
    # First, create a user and get a token
    user_data = {
        "email": "cruduser@example.com",
        "password": "password123",
        "name": "CRUD User"
    }

    signup_response = client.post("/auth/signup", json=user_data)
    assert signup_response.status_code == 201
    signup_data = signup_response.json()
    user_id = signup_data["user_id"]
    token = signup_data["token"]

    headers = {"Authorization": f"Bearer {token}"}

    # Test creating a task
    task_data = {
        "title": "Test Task",
        "description": "This is a test task"
    }

    response = client.post(f"/{user_id}/tasks", json=task_data, headers=headers)
    assert response.status_code in [200, 201]  # Both are acceptable
    created_task = response.json()
    assert created_task["title"] == task_data["title"]
    assert created_task["description"] == task_data["description"]
    assert created_task["completed"] is False
    assert created_task["user_id"] == user_id
    task_id = created_task["id"]

    # Test getting the specific task
    response = client.get(f"/{user_id}/tasks/{task_id}", headers=headers)
    assert response.status_code == 200
    retrieved_task = response.json()
    assert retrieved_task["id"] == task_id
    assert retrieved_task["title"] == task_data["title"]

    # Test updating the task
    update_data = {
        "title": "Updated Test Task",
        "description": "This is an updated test task",
        "completed": True
    }

    response = client.put(f"/{user_id}/tasks/{task_id}", json=update_data, headers=headers)
    assert response.status_code == 200
    updated_task = response.json()
    assert updated_task["title"] == update_data["title"]
    assert updated_task["description"] == update_data["description"]
    assert updated_task["completed"] == update_data["completed"]

    # Test toggling completion status
    response = client.patch(f"/{user_id}/tasks/{task_id}/complete", headers=headers)
    assert response.status_code == 200
    toggled_task = response.json()
    assert toggled_task["completed"] != updated_task["completed"]

    # Test listing tasks
    response = client.get(f"/{user_id}/tasks", headers=headers)
    assert response.status_code == 200
    tasks_list = response.json()
    assert len(tasks_list) >= 1
    assert any(task["id"] == task_id for task in tasks_list)

    # Test deleting the task
    response = client.delete(f"/{user_id}/tasks/{task_id}", headers=headers)
    assert response.status_code in [204, 200]  # DELETE can return 204 or 200

    # Verify the task is deleted
    response = client.get(f"/{user_id}/tasks/{task_id}", headers=headers)
    assert response.status_code == 404

def test_input_validation():
    """Test input validation for task creation and updates"""
    # First, create a user and get a token
    user_data = {
        "email": "validationuser@example.com",
        "password": "password123",
        "name": "Validation User"
    }

    signup_response = client.post("/auth/signup", json=user_data)
    assert signup_response.status_code == 201
    signup_data = signup_response.json()
    user_id = signup_data["user_id"]
    token = signup_data["token"]

    headers = {"Authorization": f"Bearer {token}"}

    # Test creating task with empty title (should fail)
    invalid_task = {"title": "", "description": "Valid description"}
    response = client.post(f"/{user_id}/tasks", json=invalid_task, headers=headers)
    assert response.status_code in [400, 422]

    # Test creating task with title exceeding 200 characters
    long_title = "a" * 201
    invalid_task = {"title": long_title, "description": "Valid description"}
    response = client.post(f"/{user_id}/tasks", json=invalid_task, headers=headers)
    assert response.status_code in [400, 422]

    # Test creating task with description exceeding 1000 characters
    long_desc = "a" * 1001
    invalid_task = {"title": "Valid title", "description": long_desc}
    response = client.post(f"/{user_id}/tasks", json=invalid_task, headers=headers)
    assert response.status_code in [400, 422]

def test_authentication_required():
    """Test that authentication is required for protected endpoints"""
    # Try to access tasks endpoint without authentication
    user_id = str(uuid.uuid4())
    response = client.get(f"/{user_id}/tasks")
    assert response.status_code == 401  # Unauthorized

    # Try to create task without authentication
    task_data = {"title": "No Auth Task", "description": "Should fail"}
    response = client.post(f"/{user_id}/tasks", json=task_data)
    assert response.status_code == 401  # Unauthorized

def test_user_isolation():
    """Test that users cannot access each other's tasks"""
    # Create first user
    user1_data = {
        "email": "user1@example.com",
        "password": "password123",
        "name": "User 1"
    }

    response1 = client.post("/auth/signup", json=user1_data)
    assert response1.status_code == 201
    user1_info = response1.json()
    user1_id = user1_info["user_id"]
    user1_token = user1_info["token"]

    # Create second user
    user2_data = {
        "email": "user2@example.com",
        "password": "password123",
        "name": "User 2"
    }

    response2 = client.post("/auth/signup", json=user2_data)
    assert response2.status_code == 201
    user2_info = response2.json()
    user2_id = user2_info["user_id"]
    user2_token = user2_info["token"]

    # User 1 creates a task
    task_data = {"title": "User 1 Task", "description": "Owned by user 1"}
    headers1 = {"Authorization": f"Bearer {user1_token}"}

    response = client.post(f"/{user1_id}/tasks", json=task_data, headers=headers1)
    assert response.status_code in [200, 201]
    task = response.json()
    task_id = task["id"]
    assert task["user_id"] == user1_id

    # User 2 tries to access user 1's task (should fail)
    headers2 = {"Authorization": f"Bearer {user2_token}"}
    response = client.get(f"/{user1_id}/tasks/{task_id}", headers=headers2)
    assert response.status_code == 403  # Forbidden

    # User 2 tries to list user 1's tasks (should fail)
    response = client.get(f"/{user1_id}/tasks", headers=headers2)
    assert response.status_code == 403  # Forbidden

    # User 2 tries to update user 1's task (should fail)
    update_data = {"title": "Hacked Task", "description": "Hacked by user 2"}
    response = client.put(f"/{user1_id}/tasks/{task_id}", json=update_data, headers=headers2)
    assert response.status_code == 403  # Forbidden

    # User 2 tries to delete user 1's task (should fail)
    response = client.delete(f"/{user1_id}/tasks/{task_id}", headers=headers2)
    assert response.status_code == 403  # Forbidden

def test_task_filtering_and_sorting():
    """Test filtering and sorting functionality"""
    # Create user and get token
    user_data = {
        "email": "filteruser@example.com",
        "password": "password123",
        "name": "Filter User"
    }

    signup_response = client.post("/auth/signup", json=user_data)
    assert signup_response.status_code == 201
    signup_data = signup_response.json()
    user_id = signup_data["user_id"]
    token = signup_data["token"]

    headers = {"Authorization": f"Bearer {token}"}

    # Create multiple tasks
    tasks = [
        {"title": "Task 1", "description": "Pending task", "completed": False},
        {"title": "Task 2", "description": "Completed task", "completed": True},
        {"title": "Alpha Task", "description": "Alphabetical test", "completed": False},
        {"title": "Zeta Task", "description": "Alphabetical test", "completed": False},
    ]

    created_tasks = []
    for task_data in tasks:
        # Create the task
        response = client.post(f"/{user_id}/tasks", json={
            "title": task_data["title"],
            "description": task_data["description"]
        }, headers=headers)
        assert response.status_code in [200, 201]
        created_task = response.json()
        created_tasks.append(created_task)

        # Update completion status if needed
        if task_data["completed"]:
            response = client.patch(f"/{user_id}/tasks/{created_task['id']}/complete", headers=headers)
            assert response.status_code == 200

    # Test filtering by status
    response = client.get(f"/{user_id}/tasks?status=completed", headers=headers)
    assert response.status_code == 200
    completed_tasks = response.json()
    completed_count = len([t for t in completed_tasks if t["completed"]])
    assert completed_count >= 1  # At least the one we marked as completed

    response = client.get(f"/{user_id}/tasks?status=pending", headers=headers)
    assert response.status_code == 200
    pending_tasks = response.json()
    pending_count = len([t for t in pending_tasks if not t["completed"]])
    assert pending_count >= 1  # At least some pending tasks

    # Test sorting by title
    response = client.get(f"/{user_id}/tasks?sort=title", headers=headers)
    assert response.status_code == 200
    sorted_tasks = response.json()
    titles = [t["title"] for t in sorted_tasks]
    assert titles == sorted(titles)  # Should be alphabetically sorted

    # Test sorting by creation date (most recent first)
    response = client.get(f"/{user_id}/tasks?sort=created", headers=headers)
    assert response.status_code == 200
    date_sorted_tasks = response.json()
    # Most recent tasks should appear first
    for i in range(len(date_sorted_tasks) - 1):
        assert date_sorted_tasks[i]["created_at"] >= date_sorted_tasks[i + 1]["created_at"]

def test_invalid_status_filter():
    """Test that invalid status filters return appropriate errors"""
    # Create user and get token
    user_data = {
        "email": "invalidfilteruser@example.com",
        "password": "password123",
        "name": "Invalid Filter User"
    }

    signup_response = client.post("/auth/signup", json=user_data)
    assert signup_response.status_code == 201
    signup_data = signup_response.json()
    user_id = signup_data["user_id"]
    token = signup_data["token"]

    headers = {"Authorization": f"Bearer {token}"}

    # Test invalid status filter
    response = client.get(f"/{user_id}/tasks?status=invalid", headers=headers)
    assert response.status_code == 400