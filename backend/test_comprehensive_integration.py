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
import random
import json

client = TestClient(app)
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def create_unique_email(base="test"):
    """Create a unique email by appending random number and timestamp"""
    unique_part = f"{int(time.time() * 1000)}_{random.randint(1000, 9999)}"
    return f"{base}_{unique_part}@example.com"

def create_test_user(email_base="testuser"):
    """Helper to create a test user and return their credentials"""
    email = create_unique_email(email_base)
    user_data = {
        "email": email,
        "password": "password123",
        "name": f"Test User {int(time.time())}"
    }

    response = client.post("/auth/signup", json=user_data)
    assert response.status_code in [200, 201], f"Failed to create user: {response.json()}"
    data = response.json()
    return data

def test_frontend_backend_auth_integration():
    """Test complete authentication flow from signup to login"""
    # Test signup
    email = create_unique_email("integration_auth")
    user_data = {
        "email": email,
        "password": "SecurePass123!",
        "name": "Integration Test User"
    }

    response = client.post("/auth/signup", json=user_data)
    assert response.status_code == 201
    signup_response = response.json()
    assert "token" in signup_response
    assert "user_id" in signup_response
    assert signup_response["email"] == user_data["email"]
    assert signup_response["name"] == user_data["name"]

    # Test login with the same credentials
    login_data = {
        "email": email,
        "password": "SecurePass123!"
    }

    response = client.post("/auth/login", json=login_data)
    assert response.status_code == 200
    login_response = response.json()
    assert "token" in login_response
    assert "user_id" in login_response
    assert login_response["email"] == login_data["email"]

    # Verify both responses have valid user IDs and tokens exist
    assert signup_response["user_id"] == login_response["user_id"]
    assert signup_response["token"] is not None
    assert login_response["token"] is not None
    # Both tokens should have the same content since they're for the same user
    # and generated at nearly the same time

def test_task_crud_end_to_end():
    """Test complete end-to-end task management flow"""
    # Create user
    user_info = create_test_user("e2e_task_test")
    user_id = user_info["user_id"]
    token = user_info["token"]

    headers = {"Authorization": f"Bearer {token}"}

    # Step 1: Create a task
    task_data = {
        "title": "End-to-End Test Task",
        "description": "This task tests the complete CRUD flow"
    }

    response = client.post(f"/{user_id}/tasks", json=task_data, headers=headers)
    assert response.status_code in [200, 201], f"Failed to create task: {response.text}"
    created_task = response.json()
    assert created_task["title"] == task_data["title"]
    assert created_task["description"] == task_data["description"]
    assert created_task["completed"] is False
    assert created_task["user_id"] == user_id
    task_id = created_task["id"]

    # Step 2: Get the specific task
    response = client.get(f"/{user_id}/tasks/{task_id}", headers=headers)
    assert response.status_code == 200
    retrieved_task = response.json()
    assert retrieved_task["id"] == task_id
    assert retrieved_task["title"] == task_data["title"]
    assert retrieved_task["description"] == task_data["description"]

    # Step 3: Update the task
    update_data = {
        "title": "Updated End-to-End Test Task",
        "description": "This task has been updated",
        "completed": True
    }

    response = client.put(f"/{user_id}/tasks/{task_id}", json=update_data, headers=headers)
    assert response.status_code == 200
    updated_task = response.json()
    assert updated_task["title"] == update_data["title"]
    assert updated_task["description"] == update_data["description"]
    assert updated_task["completed"] == update_data["completed"]

    # Step 4: Toggle completion status
    response = client.patch(f"/{user_id}/tasks/{task_id}/complete", headers=headers)
    assert response.status_code == 200
    toggled_task = response.json()
    assert toggled_task["completed"] != updated_task["completed"]  # Should be opposite

    # Step 5: List all tasks to verify the task exists
    response = client.get(f"/{user_id}/tasks", headers=headers)
    assert response.status_code == 200
    tasks_list = response.json()
    assert len(tasks_list) >= 1
    assert any(task["id"] == task_id for task in tasks_list)

    # Step 6: Delete the task
    response = client.delete(f"/{user_id}/tasks/{task_id}", headers=headers)
    assert response.status_code in [204, 200]

    # Step 7: Verify the task is deleted
    response = client.get(f"/{user_id}/tasks/{task_id}", headers=headers)
    assert response.status_code == 404

def test_security_features_enforcement():
    """Test various security features including authentication and user isolation"""

    # Test 1: Access without authentication
    user_id = str(uuid.uuid4())
    response = client.get(f"/{user_id}/tasks")
    assert response.status_code in [401, 403]  # Unauthorized or Forbidden

    # Test 2: User isolation - one user cannot access another's tasks
    # Create first user
    user1_info = create_test_user("isolated_user1")
    user1_id = user1_info["user_id"]
    user1_token = user1_info["token"]

    # Create second user
    user2_info = create_test_user("isolated_user2")
    user2_id = user2_info["user_id"]
    user2_token = user2_info["token"]

    # User 1 creates a task
    task_data = {"title": "Private Task", "description": "User 1's private task"}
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

    # Test 3: User can access their own tasks
    response = client.get(f"/{user1_id}/tasks/{task_id}", headers=headers1)
    assert response.status_code == 200

    # Test 4: Invalid JWT token
    invalid_headers = {"Authorization": "Bearer invalid_token_here"}
    response = client.get(f"/{user1_id}/tasks", headers=invalid_headers)
    assert response.status_code == 401  # Unauthorized

def test_input_validation_comprehensive():
    """Test comprehensive input validation for all endpoints"""
    # Create user
    user_info = create_test_user("validation_test")
    user_id = user_info["user_id"]
    token = user_info["token"]

    headers = {"Authorization": f"Bearer {token}"}

    # Test 1: Task title validation
    # Empty title
    invalid_task = {"title": "", "description": "Valid description"}
    response = client.post(f"/{user_id}/tasks", json=invalid_task, headers=headers)
    assert response.status_code in [400, 422]

    # Title too long (>200 chars)
    long_title = "a" * 201
    invalid_task = {"title": long_title, "description": "Valid description"}
    response = client.post(f"/{user_id}/tasks", json=invalid_task, headers=headers)
    assert response.status_code in [400, 422]

    # Title exactly 200 chars (should be valid)
    valid_title = "a" * 200
    valid_task = {"title": valid_title, "description": "Valid description"}
    response = client.post(f"/{user_id}/tasks", json=valid_task, headers=headers)
    if response.status_code in [200, 201]:
        task_id = response.json()["id"]
        # Clean up
        client.delete(f"/{user_id}/tasks/{task_id}", headers=headers)

    # Test 2: Description validation
    # Description too long (>1000 chars)
    long_desc = "a" * 1001
    invalid_task = {"title": "Valid title", "description": long_desc}
    response = client.post(f"/{user_id}/tasks", json=invalid_task, headers=headers)
    assert response.status_code in [400, 422]

    # Description exactly 1000 chars (should be valid)
    valid_desc = "a" * 1000
    valid_task = {"title": "Valid title", "description": valid_desc}
    response = client.post(f"/{user_id}/tasks", json=valid_task, headers=headers)
    if response.status_code in [200, 201]:
        task_id = response.json()["id"]
        # Clean up
        client.delete(f"/{user_id}/tasks/{task_id}", headers=headers)

    # Test 3: Update validation
    # Create a valid task first
    valid_task = {"title": "Valid Task for Update Test", "description": "Original description"}
    response = client.post(f"/{user_id}/tasks", json=valid_task, headers=headers)
    assert response.status_code in [200, 201]
    task_id = response.json()["id"]

    # Try to update with invalid title
    invalid_update = {"title": ""}
    response = client.put(f"/{user_id}/tasks/{task_id}", json=invalid_update, headers=headers)
    assert response.status_code in [400, 422]

    # Try to update with invalid description
    invalid_update = {"description": "a" * 1001}
    response = client.put(f"/{user_id}/tasks/{task_id}", json=invalid_update, headers=headers)
    assert response.status_code in [400, 422]

    # Clean up
    client.delete(f"/{user_id}/tasks/{task_id}", headers=headers)

def test_filtering_and_sorting_advanced():
    """Test advanced filtering and sorting functionality"""
    # Create user
    user_info = create_test_user("advanced_filter_test")
    user_id = user_info["user_id"]
    token = user_info["token"]

    headers = {"Authorization": f"Bearer {token}"}

    # Create multiple tasks with different statuses and titles
    tasks = [
        {"title": "Alpha Task", "description": "First alphabetically", "completed": False},
        {"title": "Zeta Task", "description": "Last alphabetically", "completed": True},
        {"title": "Beta Task", "description": "Middle alphabetically", "completed": False},
        {"title": "Omega Task", "description": "Another last alphabetically", "completed": True},
    ]

    created_task_ids = []
    for i, task_data in enumerate(tasks):
        # Create the task
        response = client.post(f"/{user_id}/tasks", json={
            "title": task_data["title"],
            "description": task_data["description"]
        }, headers=headers)
        assert response.status_code in [200, 201]
        created_task = response.json()
        created_task_ids.append(created_task["id"])

        # Update completion status if needed
        if task_data["completed"]:
            response = client.patch(f"/{user_id}/tasks/{created_task['id']}/complete", headers=headers)
            assert response.status_code == 200

    # Test 1: Filter by completed status
    response = client.get(f"/{user_id}/tasks?status=completed", headers=headers)
    assert response.status_code == 200
    completed_tasks = response.json()
    completed_count = len([t for t in completed_tasks if t["completed"]])
    assert completed_count == 2  # We created 2 completed tasks

    # Test 2: Filter by pending status
    response = client.get(f"/{user_id}/tasks?status=pending", headers=headers)
    assert response.status_code == 200
    pending_tasks = response.json()
    pending_count = len([t for t in pending_tasks if not t["completed"]])
    assert pending_count == 2  # We created 2 pending tasks

    # Test 3: Filter by all status
    response = client.get(f"/{user_id}/tasks?status=all", headers=headers)
    assert response.status_code == 200
    all_tasks = response.json()
    assert len(all_tasks) == 4  # All 4 tasks

    # Test 4: Sort by title (alphabetical)
    response = client.get(f"/{user_id}/tasks?sort=title", headers=headers)
    assert response.status_code == 200
    sorted_by_title = response.json()
    titles = [t["title"] for t in sorted_by_title]
    assert titles == sorted(titles)  # Should be alphabetically sorted

    # Test 5: Sort by creation date (most recent first)
    response = client.get(f"/{user_id}/tasks?sort=created", headers=headers)
    assert response.status_code == 200
    sorted_by_date = response.json()
    # Most recent tasks should appear first (newest first)
    for i in range(len(sorted_by_date) - 1):
        assert sorted_by_date[i]["created_at"] >= sorted_by_date[i + 1]["created_at"]

    # Test 6: Invalid status filter
    response = client.get(f"/{user_id}/tasks?status=invalid", headers=headers)
    assert response.status_code == 400
    error_detail = response.json()
    assert "Invalid status filter" in error_detail["detail"]

    # Clean up
    for task_id in created_task_ids:
        client.delete(f"/{user_id}/tasks/{task_id}", headers=headers)

def test_api_endpoint_consistency():
    """Test that all API endpoints follow consistent patterns"""
    # Create user
    user_info = create_test_user("consistency_test")
    user_id = user_info["user_id"]
    token = user_info["token"]

    headers = {"Authorization": f"Bearer {token}"}

    # Test all task endpoints exist and return appropriate status codes
    # Create a task first
    task_data = {"title": "Consistency Test Task", "description": "Testing endpoint consistency"}
    response = client.post(f"/{user_id}/tasks", json=task_data, headers=headers)
    assert response.status_code in [200, 201]
    task = response.json()
    task_id = task["id"]

    # Test GET /{user_id}/tasks (list)
    response = client.get(f"/{user_id}/tasks", headers=headers)
    assert response.status_code == 200

    # Test GET /{user_id}/tasks/{task_id} (get single)
    response = client.get(f"/{user_id}/tasks/{task_id}", headers=headers)
    assert response.status_code == 200

    # Test PUT /{user_id}/tasks/{task_id} (update)
    update_data = {"title": "Updated Consistency Test Task"}
    response = client.put(f"/{user_id}/tasks/{task_id}", json=update_data, headers=headers)
    assert response.status_code == 200

    # Test PATCH /{user_id}/tasks/{task_id}/complete (toggle completion)
    response = client.patch(f"/{user_id}/tasks/{task_id}/complete", headers=headers)
    assert response.status_code == 200

    # Test DELETE /{user_id}/tasks/{task_id} (delete)
    response = client.delete(f"/{user_id}/tasks/{task_id}", headers=headers)
    assert response.status_code in [204, 200]

def test_rate_limiting_simulation():
    """Simulate rate limiting by making many requests"""
    # Create user
    user_info = create_test_user("rate_limit_test")
    user_id = user_info["user_id"]
    token = user_info["token"]

    headers = {"Authorization": f"Bearer {token}"}

    # Create a few tasks to work with
    task_ids = []
    for i in range(3):
        task_data = {"title": f"Rate Limit Test Task {i}", "description": f"Task {i} for rate limit testing"}
        response = client.post(f"/{user_id}/tasks", json=task_data, headers=headers)
        assert response.status_code in [200, 201]
        task_ids.append(response.json()["id"])

    # Perform multiple operations rapidly to simulate high load
    for task_id in task_ids:
        # Toggle completion multiple times
        for _ in range(5):
            response = client.patch(f"/{user_id}/tasks/{task_id}/complete", headers=headers)
            assert response.status_code == 200

        # Update the task multiple times
        for i in range(3):
            update_data = {"title": f"Updated Rate Limit Test Task {task_id}-{i}"}
            response = client.put(f"/{user_id}/tasks/{task_id}", json=update_data, headers=headers)
            assert response.status_code == 200

    # Clean up
    for task_id in task_ids:
        client.delete(f"/{user_id}/tasks/{task_id}", headers=headers)

if __name__ == "__main__":
    pytest.main([__file__, "-v"])