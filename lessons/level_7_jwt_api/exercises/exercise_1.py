"""Exercise 1 — Build JWT-Based API Authentication.

In this exercise you will create functions that simulate a JWT-based
API authentication system.  You'll create tokens, verify them, and
protect API endpoints.

Complete the four TODOs below, then run the checker to verify your work.

Requirements:
    pip install PyJWT
    import jwt   (the package is PyJWT but the import is 'jwt')
"""

import jwt
import time

# A secret key for signing tokens -- in production this would be a
# long random string stored securely, never committed to source code.
SECRET_KEY = "your-secret-key"


# ── TODO 1 ──────────────────────────────────────────────────────────
# Implement create_token.  It should:
#   1. Build a payload dict with:
#      - "sub" key set to the username
#      - "exp" key set to the current time + expiration seconds
#   2. Use jwt.encode(payload, secret_key, algorithm="HS256")
#   3. Return the token string
#
# Hint: int(time.time()) gives the current time as an integer.

def create_token(username, secret_key, expiration=3600):
    """Create a JWT for the given username.

    Args:
        username: The user to create a token for.
        secret_key: Secret key used to sign the token.
        expiration: Token lifetime in seconds (default 3600 = 1 hour).

    Returns:
        A JWT token string.
    """
    pass  # <-- Replace with your implementation


# ── TODO 2 ──────────────────────────────────────────────────────────
# Implement verify_token.  It should:
#   1. Try to decode the token using jwt.decode(token, secret_key, algorithms=["HS256"])
#   2. If successful, return the "sub" value (the username)
#   3. If any exception occurs (expired, invalid, etc.), return None
#
# Hint: jwt.decode can raise jwt.ExpiredSignatureError,
#       jwt.InvalidTokenError, or other exceptions.

def verify_token(token, secret_key):
    """Verify a JWT and return the username, or None if invalid.

    Args:
        token: The JWT token string to verify.
        secret_key: Secret key used to verify the signature.

    Returns:
        The username (str) if the token is valid, or None if invalid/expired.
    """
    pass  # <-- Replace with your implementation


# ── TODO 3 ──────────────────────────────────────────────────────────
# Implement api_login.  It should:
#   1. Check if the username exists in users_db AND the password matches
#   2. If valid: create a token using create_token and return it
#   3. If invalid: return None
#
# users_db is a dictionary like: {"alice": "password123", "bob": "secret456"}

def api_login(username, password, users_db, secret_key):
    """Verify credentials and return a JWT token, or None if invalid.

    Args:
        username: The username to authenticate.
        password: The password to check.
        users_db: Dict mapping usernames to passwords.
        secret_key: Secret key for signing the token.

    Returns:
        A JWT token string if credentials are valid, or None otherwise.
    """
    pass  # <-- Replace with your implementation


# ── TODO 4 ──────────────────────────────────────────────────────────
# Implement api_protected.  It should:
#   1. Call verify_token to check the token
#   2. If valid: return "Welcome, <username>!" (e.g., "Welcome, alice!")
#   3. If invalid: return "Access denied: invalid token"

def api_protected(token, secret_key):
    """Access a protected API endpoint using a JWT.

    Args:
        token: The JWT token string.
        secret_key: Secret key for verifying the token.

    Returns:
        A welcome message (str) if the token is valid, or an error message.
    """
    pass  # <-- Replace with your implementation


# ── Quick test (runs only when you execute this file directly) ──────
if __name__ == "__main__":
    print("=== JWT API Auth Exercise ===\n")

    # Test create & verify
    test_token = create_token("alice", SECRET_KEY)
    print(f"Token created: {test_token}")
    print(f"Token type:    {type(test_token)}")

    username = verify_token(test_token, SECRET_KEY)
    print(f"Verified user: {username}")
    print()

    # Test login
    db = {"alice": "password123", "bob": "secret456"}
    token = api_login("alice", "password123", db, SECRET_KEY)
    print(f"Login result:  {token}")
    bad = api_login("alice", "wrong", db, SECRET_KEY)
    print(f"Bad login:     {bad}")
    print()

    # Test protected endpoint
    if token:
        print(f"Protected:     {api_protected(token, SECRET_KEY)}")
    print(f"Fake token:    {api_protected('fake.token.here', SECRET_KEY)}")
