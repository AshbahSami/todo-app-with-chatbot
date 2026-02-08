import os
# Use the DATABASE_URL from environment, defaulting to a test SQLite DB for testing
if 'DATABASE_URL' not in os.environ:
    os.environ['DATABASE_URL'] = 'sqlite:///./test_todo.db'

from fastapi.testclient import TestClient
from main import app
from db import create_tables_sync

# Create tables first
create_tables_sync()

# Create test client
client = TestClient(app)

print("Testing auth endpoints...")

# Test signup
signup_data = {
    "email": "test@example.com",
    "password": "SecurePassword123!",
    "name": "Test User"
}

response = client.post("/auth/signup", json=signup_data)
print(f"Signup response: {response.status_code}")
if response.content:
    try:
        print(f"Signup content: {response.json()}")
    except:
        print(f"Signup content (raw): {response.text}")

if response.status_code in [200, 201]:
    print("Signup successful!")
    token_data = response.json()
    auth_header = {"Authorization": f"Bearer {token_data['token']}"} if 'token' in token_data else {}

    # Test creating a task with the user_id from the signup
    user_id = token_data.get('user_id', '')
    if user_id and auth_header:
        task_data = {
            "title": "Test Task",
            "description": "This is a test task"
        }

        response = client.post(f"/{user_id}/tasks", json=task_data, headers=auth_header)
        print(f"Create task response: {response.status_code}")
        if response.content and response.status_code in [200, 201]:
            try:
                task_response = response.json()
                print(f"Task created: {task_response}")
                task_id = task_response['id']

                # Test getting the task
                response = client.get(f"/{user_id}/tasks/{task_id}", headers=auth_header)
                print(f"Get task response: {response.status_code}")
                if response.content:
                    print(f"Task details: {response.json()}")
            except Exception as e:
                print(f"Error processing task response: {e}")
