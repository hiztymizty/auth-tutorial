"""Level 2 Solution — Password Hashing (reference implementation).

This file is the complete, working version of exercise_1.py.
Try to solve the exercise on your own before looking here!
"""

import hashlib


# ── 1. Hash a password ────────────────────────────────────────────
def hash_password(password: str) -> str:
    """Return the SHA-256 hex digest of *password*."""
    return hashlib.sha256(password.encode()).hexdigest()


# ── 2. Build a user database with hashed passwords ───────────────
users = {
    "alice":   hash_password("password123"),
    "bob":     hash_password("qwerty"),
    "charlie": hash_password("letmein"),
}


# ── 3. Verify a password attempt ─────────────────────────────────
def verify_password(password_attempt: str, stored_hash: str) -> bool:
    """Return True if hashing *password_attempt* matches *stored_hash*."""
    return hash_password(password_attempt) == stored_hash


# ── 4. Authenticate a user ───────────────────────────────────────
def authenticate(username: str, password: str) -> bool:
    """Return True if *username* exists in users and *password* is correct."""
    if username not in users:
        return False
    return verify_password(password, users[username])
