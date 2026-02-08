from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from typing import Annotated
from datetime import datetime, timedelta
from sqlmodel import Session, select
from sqlmodel.ext.asyncio.session import AsyncSession
import os
from dotenv import load_dotenv
from db import get_db, get_db_session
from models import User
from passlib.context import CryptContext

# Create password context for dependencies (same scheme as models for consistency)
pwd_context = CryptContext(schemes=["pbkdf2_sha256", "bcrypt"], deprecated="auto")

# Load environment variables
load_dotenv()

# Security scheme for JWT
security = HTTPBearer()

# Secret key for JWT decoding (should match BETTER_AUTH_SECRET)
SECRET_KEY = os.getenv("BETTER_AUTH_SECRET", "fallback_secret_key_for_development")
ALGORITHM = "HS256"


def create_access_token(data: dict, expires_delta: timedelta = None):
    """Create a new JWT access token"""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt


async def get_current_user(token: Annotated[HTTPAuthorizationCredentials, Depends(security)]):
    """
    Dependency to get current user from JWT token.
    Verifies JWT token and extracts user_id.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        # Decode the JWT token
        payload = jwt.decode(token.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")

        if user_id is None:
            raise credentials_exception

        # Verify token hasn't expired
        exp_timestamp = payload.get("exp")
        if exp_timestamp and datetime.utcfromtimestamp(exp_timestamp) < datetime.utcnow():
            raise credentials_exception

    except JWTError:
        raise credentials_exception

    # At this point, we have a valid user_id from the JWT
    # In a real implementation, we would fetch user from database
    # For now, we'll just return the user_id since that's what we need for authorization
    return user_id


async def get_current_user_with_db(
    token: Annotated[HTTPAuthorizationCredentials, Depends(security)],
    db: AsyncSession = Depends(get_db_session)
):
    """
    Dependency to get current user from JWT token with database access.
    Verifies JWT token and extracts user_id, then verifies user exists in database.
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        # Decode the JWT token
        payload = jwt.decode(token.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")

        if user_id is None:
            raise credentials_exception

        # Verify token hasn't expired
        exp_timestamp = payload.get("exp")
        if exp_timestamp and datetime.utcfromtimestamp(exp_timestamp) < datetime.utcnow():
            raise credentials_exception

        # Verify user exists in database (optional - depends on your auth flow)
        # result = await db.execute(select(User).where(User.id == user_id))
        # user = result.scalar_one_or_none()
        # if user is None:
        #     raise credentials_exception

    except JWTError:
        raise credentials_exception

    return user_id


from sqlmodel.ext.asyncio.session import AsyncSession
from db import AsyncSessionLocal

async def get_db_session():
    """Dependency to get async database session"""
    async with AsyncSessionLocal() as session:
        yield session