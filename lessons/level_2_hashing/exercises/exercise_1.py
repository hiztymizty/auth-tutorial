"""Level 2 Exercise — Implement Password Hashing.

YOUR TASK
---------
Complete the four items marked with TODO below.

1. hash_password(password)  — return the SHA-256 hex digest of the password.
2. users dict              — store at least 3 users with HASHED passwords.
3. verify_password(...)     — return True if the hash of the attempt matches.
4. authenticate(...)        — look up the user and verify their password.

Run the checker when you are done:
    python -m lessons.level_2_hashing.exercises.checker_1

Hints
-----
- hashlib.sha256(some_string.encode()).hexdigest()  gives you a hex hash.
- The users dict should map username (str) to hashed-password (str).
"""

import hashlib


# ── 1. Hash a password ────────────────────────────────────────────
def hash_password(password: str) -> str:
    """Return the SHA-256 hex digest of *password*.

    Example:
        hash_password("hello") -> "2cf24dba..."
    """
    # TODO: use hashlib.sha256 to hash the password and return the hex digest.
    pass


# ── 2. Build a user database with hashed passwords ───────────────
# TODO: Create a dict called `users` with at least 3 entries.
#       Keys are usernames (strings), values are hashed passwords
#       (use your hash_password function!).
#
# Example structure:
#   users = {
#       "alice":   hash_password("password123"),
#       "bob":     hash_password("qwerty"),
#       "charlie": hash_password("letmein"),
#   }

users = {}


# ── 3. Verify a password attempt ─────────────────────────────────
def verify_password(password_attempt: str, stored_hash: str) -> bool:
    """Return True if hashing *password_attempt* matches *stored_hash*.

    Args:
        password_attempt: The password the user typed in.
        stored_hash: The SHA-256 hex digest stored in the database.
    """
    # TODO: hash the attempt and compare to stored_hash.
    pass


# ── 4. Authenticate a user ───────────────────────────────────────
def authenticate(username: str, password: str) -> bool:
    """Return True if *username* exists in users and *password* is correct.

    Args:
        username: The username to look up.
        password: The password attempt.
    """
    # TODO: look up the username in the users dict.
    #       If found, use verify_password to check the password.
    #       Return False for unknown users.
    pass
