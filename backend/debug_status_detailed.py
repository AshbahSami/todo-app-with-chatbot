from fastapi.testclient import TestClient
from main import app
import time
import random

client = TestClient(app)

def create_unique_email(base="test"):
    unique_part = f"{int(time.time() * 1000)}_{random.randint(1000, 9999)}"
    return f"{base}_{unique_part}@example.com"

def create_test_user():
    email = create_unique_email("debug")
    user_data = {
        "email": email,
        "password": "password123",
        "name": "Debug User"
    }
    response = client.post("/auth/signup", json=user_data)
    print(f"Signup response: {response.status_code}, {response.json()}")
    return response.json()

def debug_status_filter():
    # Create user
    user_info = create_test_user()
    user_id = user_info["user_id"]
    token = user_info["token"]

    headers = {"Authorization": f"Bearer {token}"}

    # Test different status filters
    test_cases = ["completed", "pending", "all", "invalid", "random"]

    for status_val in test_cases:
        print(f"\n--- Testing status='{status_val}' ---")
        try:
            response = client.get(f"/{user_id}/tasks?status={status_val}", headers=headers)
            print(f"Status {status_val}: {response.status_code}")
            if response.status_code >= 400:
                print(f"Error response: {response.json()}")
        except Exception as e:
            print(f"Exception for {status_val}: {e}")

if __name__ == "__main__":
    debug_status_filter()