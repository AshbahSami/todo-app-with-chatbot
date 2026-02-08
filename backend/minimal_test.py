from passlib.context import CryptContext
import uuid

# Create password context directly to test if bcrypt is working
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Test the password hashing with a short password
short_password = "test123"
try:
    hashed = pwd_context.hash(short_password)
    print("Password hashing works!")
    print(f"Hashed password: {hashed[:50]}...")

    # Test verification
    is_valid = pwd_context.verify(short_password, hashed)
    print(f"Verification works: {is_valid}")

    # Test with longer password (but under 72 bytes)
    long_password = "this_is_a_longer_password_but_still_under_72_bytes_test"
    if len(long_password.encode('utf-8')) <= 72:
        hashed_long = pwd_context.hash(long_password)
        print("Longer password hashing works too!")

        is_valid_long = pwd_context.verify(long_password, hashed_long)
        print(f"Long verification works: {is_valid_long}")
    else:
        print("Long password too long")

except Exception as e:
    print(f"Error with password context: {e}")
    import traceback
    traceback.print_exc()