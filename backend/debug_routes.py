import pytest
from fastapi.testclient import TestClient
from main import app
from dependencies import create_access_token
import uuid

client = TestClient(app)

def test_simple_routes():
    """Test basic routes to understand the issue"""
    # Test health check
    response = client.get("/health")
    assert response.status_code == 200

    # Test auth routes work
    user_data = {
        "email": "test@example.com",
        "password": "password123",
        "name": "Test User"
    }

    response = client.post("/auth/signup", json=user_data)
    print(f"Signup response: {response.status_code}, {response.json() if response.status_code != 404 else '404 Not Found'}")

    # Try to get the actual routes registered
    print("\nRegistered routes:")
    for route in app.routes:
        print(f"- {route.methods} {route.path}")

if __name__ == "__main__":
    test_simple_routes()