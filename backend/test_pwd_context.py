# Test password context with pbkdf2 fallback
from passlib.context import CryptContext

print("Testing password context with pbkdf2 fallback...")

try:
    # Create password context with pbkdf2 as primary, bcrypt as secondary
    pwd_context = CryptContext(schemes=["pbkdf2", "bcrypt"], deprecated="auto")

    # Test with a short password
    short_password = "test123"
    hashed = pwd_context.hash(short_password)
    print(f"Success! Hashed password: {hashed[:50]}...")

    # Test verification
    is_valid = pwd_context.verify(short_password, hashed)
    print(f"Verification: {is_valid}")

    # Test with the specific problematic scenario
    import uuid
    user_id = str(uuid.uuid4())
    password_to_hash = "password123"[:72] if len("password123") > 72 else "password123"
    hashed2 = pwd_context.hash(password_to_hash)
    print(f"Second hash success: {hashed2[:50]}...")

except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()