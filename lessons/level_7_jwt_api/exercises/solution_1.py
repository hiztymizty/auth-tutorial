"""Solution for Exercise 1 — JWT-Based API Authentication.

This is the reference solution.  Compare it with your own work in
exercise_1.py to check your understanding.
"""

import jwt
import time

SECRET_KEY = "your-secret-key"


def create_token(username, secret_key, expiration=3600):
    """Create a JWT for the given username."""
    payload = {
        "sub": username,
        "exp": int(time.time()) + expiration,
    }
    token = jwt.encode(payload, secret_key, algorithm="HS256")
    return token


def verify_token(token, secret_key):
    """Verify a JWT and return the username, or None if invalid."""
    try:
        decoded = jwt.decode(token, secret_key, algorithms=["HS256"])
        return decoded["sub"]
    except (jwt.ExpiredSignatureError, jwt.InvalidTokenError, Exception):
        return None


def api_login(username, password, users_db, secret_key):
    """Verify credentials and return a JWT token, or None if invalid."""
    if users_db.get(username) == password:
        return create_token(username, secret_key)
    return None


def api_protected(token, secret_key):
    """Access a protected API endpoint using a JWT."""
    username = verify_token(token, secret_key)
    if username is not None:
        return f"Welcome, {username}!"
    return "Access denied: invalid token"


if __name__ == "__main__":
    print("=== JWT API Auth Solution ===\n")

    # Test create & verify
    test_token = create_token("alice", SECRET_KEY)
    print(f"Token created: {test_token}")
    print(f"Verified user: {verify_token(test_token, SECRET_KEY)}")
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
