from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy import create_engine, event
from sqlmodel import SQLModel
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get database URL from environment
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todo_test.db")

# Handle different database types appropriately
if DATABASE_URL.startswith("sqlite"):
    # For SQLite with aiosqlite, handle async and sync engines properly
    if "aiosqlite" in DATABASE_URL:
        # Use the aiosqlite URL for async operations
        async_database_url = DATABASE_URL
        # For sync operations, strip the aiosqlite part
        sync_database_url = DATABASE_URL.replace("sqlite+aiosqlite:///", "sqlite:///")
    else:
        # Convert regular sqlite URL to use aiosqlite for async operations
        async_database_url = DATABASE_URL.replace("sqlite:///", "sqlite+aiosqlite:///")
        sync_database_url = DATABASE_URL

    engine = create_async_engine(async_database_url)
    sync_engine = create_engine(sync_database_url)
else:
    # For PostgreSQL, handle async and sync drivers differently
    # Clean URL parameters that asyncpg doesn't support
    if "+psycopg2" in DATABASE_URL:
        async_database_url = DATABASE_URL.replace("+psycopg2", "+asyncpg")
    elif "postgresql://" in DATABASE_URL:
        async_database_url = DATABASE_URL.replace("postgresql://", "postgresql+asyncpg://")
    else:
        async_database_url = DATABASE_URL

    # Remove ALL problematic parameters for asyncpg
    if "?" in async_database_url:
        base_url, params_str = async_database_url.split("?", 1)
        params = []
        for param in params_str.split("&"):
            key_val = param.split("=", 1)
            if len(key_val) == 2:  # Ensure we have both key and value
                # asyncpg doesn't support sslmode or channel_binding parameters
                # These are handled differently by asyncpg internally
                # Just skip these parameters for async connections
                if key_val[0] not in ["sslmode", "channel_binding"]:
                    params.append(param)
            else:
                # If the parameter doesn't have a value, just add it as is
                params.append(param)

        if params:
            async_database_url = base_url + "?" + "&".join(params)
        else:
            # If no other parameters remain, just use the base URL
            async_database_url = base_url

    engine = create_async_engine(async_database_url)

    # Create sync engine for sync operations (needed for table creation)
    # For sync operations, ensure SSL is also properly configured for Neon
    # For sync operations with psycopg2, we can keep channel_binding if needed
    sync_database_url = DATABASE_URL

    # Parse and rebuild URL to handle parameters properly for sync operations
    if "?" in sync_database_url:
        base_url, params_str = sync_database_url.split("?", 1)
        params = []
        ssl_added = False
        for param in params_str.split("&"):
            key_val = param.split("=", 1)
            if len(key_val) == 2:
                # For sync operations with psycopg2, we can keep channel_binding
                if key_val[0] != "sslmode":  # We'll manage sslmode separately
                    params.append(param)
                if key_val[0] == "sslmode":
                    ssl_added = True
            else:
                params.append(param)

        # For Neon, ensure sslmode is set to require for production
        if "neon.tech" in base_url and not ssl_added:
            params.append("sslmode=require")

        if params:
            sync_database_url = base_url + "?" + "&".join(params)
        else:
            if "neon.tech" in base_url:
                sync_database_url = base_url + "?sslmode=require"
            else:
                sync_database_url = base_url
    else:
        # Add sslmode=require for Neon databases if no params exist
        if "neon.tech" in sync_database_url:
            sync_database_url = sync_database_url + "?sslmode=require"

    sync_engine = create_engine(sync_database_url)

# Create async session maker
AsyncSessionLocal = sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

async def get_db():
    """Dependency to get database session"""
    async with AsyncSessionLocal() as session:
        yield session


def get_db_sync():
    """Dependency to get sync database session"""
    with Session(sync_engine) as session:
        yield session


async def get_db_session():
    """Dependency to get async database session"""
    async with AsyncSessionLocal() as session:
        yield session

# Function to create tables (to be called on startup)
async def create_tables():
    """Create all tables defined in models (async version)"""
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)

def create_tables_sync():
    """Create all tables defined in models (sync version)"""
    SQLModel.metadata.create_all(sync_engine)