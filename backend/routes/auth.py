from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession
from pydantic import BaseModel
import uuid
from models import User
from dependencies import get_db_session, create_access_token, pwd_context
from config import settings

router = APIRouter(prefix="/auth", tags=["auth"])

class SignupRequest(BaseModel):
    email: str
    password: str
    name: str

class LoginRequest(BaseModel):
    email: str
    password: str

class AuthResponse(BaseModel):
    token: str
    user_id: str
    email: str
    name: str

@router.post("/signup", response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
async def signup(signup_data: SignupRequest, db: AsyncSession = Depends(get_db_session)):
    # Check if user exists
    result = await db.execute(select(User).where(User.email == signup_data.email))
    existing_user = result.scalar_one_or_none()
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")

    # Create user
    user_id = str(uuid.uuid4())  # Generate UUID for user_id
    # Truncate password to 72 bytes to comply with bcrypt limitations
    password_to_hash = signup_data.password[:72] if len(signup_data.password) > 72 else signup_data.password
    user = User(
        id=user_id,
        email=signup_data.email,
        name=signup_data.name,
        hashed_password=pwd_context.hash(password_to_hash)
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)

    # Generate token
    access_token = create_access_token({"sub": user.id})
    return AuthResponse(token=access_token, user_id=user.id, email=user.email, name=user.name)

@router.post("/login", response_model=AuthResponse)
async def login(login_data: LoginRequest, db: AsyncSession = Depends(get_db_session)):
    result = await db.execute(select(User).where(User.email == login_data.email))
    user = result.scalar_one_or_none()
    if not user or not user.verify_password(login_data.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")

    access_token = create_access_token({"sub": user.id})
    return AuthResponse(token=access_token, user_id=user.id, email=user.email, name=user.name)