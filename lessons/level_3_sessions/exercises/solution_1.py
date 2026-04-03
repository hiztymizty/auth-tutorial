"""
Level 3, Exercise 1: Reference Solution

SessionManager -- handles session creation, validation, and revocation.
"""

import secrets
import time


class SessionManager:

    def __init__(self):
        self.sessions = {}

    def create_session(self, username, duration=30):
        """Authenticate a user and return a session token.

        Args:
            username: The user to create a session for.
            duration: How long the session lasts, in seconds (default 30).

        Returns:
            A 64-character hex token string.
        """
        token = secrets.token_hex(32)
        self.sessions[token] = {
            "username": username,
            "expires": time.time() + duration,
        }
        return token

    def validate_session(self, token):
        """Check whether a session token is valid and not expired.

        Args:
            token: The session token to validate.

        Returns:
            The username if valid, or None if invalid/expired.
        """
        if token not in self.sessions:
            return None

        session = self.sessions[token]

        if time.time() > session["expires"]:
            del self.sessions[token]
            return None

        return session["username"]

    def revoke_session(self, token):
        """Revoke (delete) a session token.

        Args:
            token: The session token to revoke.

        Returns:
            True if the token was found and deleted, False otherwise.
        """
        if token in self.sessions:
            del self.sessions[token]
            return True
        return False
