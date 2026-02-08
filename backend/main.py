from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import os
from dotenv import load_dotenv
from db import create_tables_sync  # Import sync version of create_tables function

# Load environment variables
load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan event handler for startup and shutdown events
    """
    # Startup logic - create database tables
    print("Creating database tables...")
    create_tables_sync()
    print("Database tables created successfully.")
    print("Application starting up...")

    yield  # Application runs here

    # Shutdown logic can go here
    print("Application shutting down...")

# Create FastAPI app with lifespan
app = FastAPI(
    title="Secure Task Management API",
    description="""
    A secure, user-isolated task management API with JWT authentication and ownership enforcement.

    ## Features
    * JWT-based authentication with stateless tokens
    * User isolation - each user can only access their own tasks
    * Full CRUD operations for tasks
    * Task completion toggling
    * Filtering and sorting capabilities

    ## Security
    * All endpoints require valid JWT tokens
    * User ID in path must match JWT token's user ID
    * Ownership verification on all operations
    """,
    version="1.0.0",
    lifespan=lifespan,
    contact={
        "name": "API Support",
        "email": "support@example.com",
    },
    license_info={
        "name": "MIT License",
        "url": "https://opensource.org/licenses/MIT",
    },
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    import routes.tasks
    import routes.auth
    import routes.chat
    app.include_router(routes.tasks.router, tags=["tasks"])
    app.include_router(routes.auth.router, tags=["auth"])
    app.include_router(routes.chat.router, prefix="/api", tags=["chat"])
except ImportError as e:
    print(f"Error importing routes: {e}")
    import traceback
    traceback.print_exc()

@app.get("/")
def read_root():
    return {"message": "Secure Task Management API"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "secure-task-management-api"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", 8000)),
        reload=True
    )