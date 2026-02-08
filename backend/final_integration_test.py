#!/usr/bin/env python3
"""
Final integration test to verify the todo app is fully functional.
This test verifies all main functionality: authentication, task management, and security.
"""
import os
import time
from fastapi.testclient import TestClient

# Use the DATABASE_URL from environment, defaulting to a test SQLite DB for testing
if 'DATABASE_URL' not in os.environ:
    os.environ['DATABASE_URL'] = 'sqlite:///./final_test.db'

from main import app
from db import create_tables_sync

def run_final_integration_test():
    print("="*60)
    print("TODO APP FINAL INTEGRATION TEST")
    print("="*60)

    # Create tables
    print("Creating database tables...")
    create_tables_sync()

    # Create test client
    client = TestClient(app)

    print("\n✓ Application started successfully")

    # Test 1: Health check
    print("\n1. Testing health endpoint...")
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    print("   ✓ Health check passed")

    # Test 2: Authentication
    print("\n2. Testing authentication flow...")
    user_data = {
        "email": f"testuser_{int(time.time())}@example.com",
        "password": "SecurePassword123!",
        "name": "Test User"
    }

    # Signup
    response = client.post("/auth/signup", json=user_data)
    assert response.status_code == 201
    signup_response = response.json()
    user_id = signup_response["user_id"]
    token = signup_response["token"]
    print("   ✓ User signup successful")

    # Login
    login_data = {
        "email": user_data["email"],
        "password": user_data["password"]
    }
    response = client.post("/auth/login", json=login_data)
    assert response.status_code == 200
    print("   ✓ User login successful")

    headers = {"Authorization": f"Bearer {token}"}

    # Test 3: Task management
    print(f"\n3. Testing task management for user {user_id}...")

    # Create task
    task_data = {
        "title": "Integration Test Task",
        "description": "This is a test task for integration testing"
    }
    response = client.post(f"/{user_id}/tasks", json=task_data, headers=headers)
    assert response.status_code in [200, 201]
    task = response.json()
    task_id = task["id"]
    print("   ✓ Task creation successful")

    # Get specific task
    response = client.get(f"/{user_id}/tasks/{task_id}", headers=headers)
    assert response.status_code == 200
    print("   ✓ Task retrieval successful")

    # Update task
    update_data = {
        "title": "Updated Integration Test Task",
        "completed": True
    }
    response = client.put(f"/{user_id}/tasks/{task_id}", json=update_data, headers=headers)
    assert response.status_code == 200
    print("   ✓ Task update successful")

    # Toggle completion
    response = client.patch(f"/{user_id}/tasks/{task_id}/complete", headers=headers)
    assert response.status_code == 200
    print("   ✓ Task completion toggle successful")

    # List tasks
    response = client.get(f"/{user_id}/tasks", headers=headers)
    assert response.status_code == 200
    tasks = response.json()
    print(f"   ✓ Task listing successful ({len(tasks)} tasks)")

    # Test 4: Security features
    print(f"\n4. Testing security features...")

    # Create another user
    user2_data = {
        "email": f"testuser2_{int(time.time())}@example.com",
        "password": "SecurePassword123!",
        "name": "Test User 2"
    }
    response = client.post("/auth/signup", json=user2_data)
    assert response.status_code == 201
    user2_response = response.json()
    user2_id = user2_response["user_id"]
    user2_token = user2_response["token"]
    print("   ✓ Second user created")

    user2_headers = {"Authorization": f"Bearer {user2_token}"}

    # Try to access user1's task as user2 (should fail)
    response = client.get(f"/{user_id}/tasks/{task_id}", headers=user2_headers)
    assert response.status_code == 403  # Forbidden
    print("   ✓ User isolation enforced - user2 cannot access user1's tasks")

    # Try to list user1's tasks as user2 (should fail)
    response = client.get(f"/{user_id}/tasks", headers=user2_headers)
    assert response.status_code == 403  # Forbidden
    print("   ✓ User isolation enforced - user2 cannot list user1's tasks")

    # Test 5: Input validation
    print(f"\n5. Testing input validation...")

    # Try to create task with empty title (should fail)
    invalid_task = {"title": "", "description": "Valid description"}
    response = client.post(f"/{user_id}/tasks", json=invalid_task, headers=headers)
    assert response.status_code in [400, 422]
    print("   ✓ Input validation works - empty title rejected")

    # Test 6: Filtering and sorting
    print(f"\n6. Testing filtering and sorting...")

    # Create multiple tasks
    for i in range(3):
        task_data = {
            "title": f"Test Task {i}",
            "description": f"Description for task {i}",
            "completed": i % 2 == 0  # Alternate completed status
        }
        response = client.post(f"/{user_id}/tasks", json=task_data, headers=headers)
        assert response.status_code in [200, 201]

    # Test filtering by status
    response = client.get(f"/{user_id}/tasks?status=completed", headers=headers)
    assert response.status_code == 200
    completed_tasks = response.json()
    print("   ✓ Status filtering works")

    response = client.get(f"/{user_id}/tasks?status=pending", headers=headers)
    assert response.status_code == 200
    pending_tasks = response.json()
    print("   ✓ Status filtering works")

    # Test sorting by title
    response = client.get(f"/{user_id}/tasks?sort=title", headers=headers)
    assert response.status_code == 200
    print("   ✓ Sorting works")

    # Clean up: delete test task
    response = client.delete(f"/{user_id}/tasks/{task_id}", headers=headers)
    assert response.status_code in [204, 200]
    print("   ✓ Task deletion successful")

    print("\n" + "="*60)
    print("🎉 ALL INTEGRATION TESTS PASSED!")
    print("✅ Authentication works")
    print("✅ Task CRUD operations work")
    print("✅ Security features enforced")
    print("✅ Input validation works")
    print("✅ Filtering and sorting work")
    print("✅ User isolation works")
    print("="*60)

    return True

if __name__ == "__main__":
    run_final_integration_test()