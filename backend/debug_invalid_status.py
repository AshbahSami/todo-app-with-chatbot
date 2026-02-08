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

def test_invalid_status_filter_debug():
    """Debug test for invalid status filter"""
    # Create user and get token
    user_info = create_test_user("invalid_filter_test")
    user_id = user_info["user_id"]
    token = user_info["token"]

    headers = {"Authorization": f"Bearer {token}"}

    print(f"Testing with user_id: {user_id}")
    print(f"Making request to: GET /{user_id}/tasks?status=invalid")

    # Test invalid status filter
    response = client.get(f"/{user_id}/tasks?status=invalid", headers=headers)
    print(f"Response status: {response.status_code}")
    print(f"Response body: {response.text}")

    if response.status_code != 400:
        print(f"Expected 400, got {response.status_code}")
    else:
        print("Got expected 400 status")

if __name__ == "__main__":
    test_invalid_status_filter_debug()