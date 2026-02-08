from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

print("Testing basic connectivity...")
response = client.get("/")
print(f"Root endpoint: {response.status_code}, {response.json()}")

print("\nTesting auth endpoints...")
response = client.get("/auth")
print(f"Auth root: {response.status_code}")

response = client.get("/openapi.json")
print(f"OpenAPI: {response.status_code}")

# List all routes
print("\nAvailable routes:")
for route in app.routes:
    if hasattr(route, 'methods') and hasattr(route, 'path'):
        print(f"  {route.methods} {route.path}")