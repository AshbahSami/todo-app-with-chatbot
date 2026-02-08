# Test basic API structure without triggering bcrypt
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

print("Testing basic endpoints...")

# Test the root endpoint
response = client.get("/")
print(f"Root response: {response.status_code}")
print(f"Root content: {response.json()}")

# Test health check
response = client.get("/health")
print(f"Health response: {response.status_code}")
print(f"Health content: {response.json()}")

# Test non-existent endpoint to see if routing works
response = client.get("/nonexistent")
print(f"Nonexistent response: {response.status_code}")

print("Basic structure test completed!")