"""
Level 3, Exercise 1: Build a Session Manager

Your task: Create a SessionManager class that handles login sessions.
Think of it like managing wristbands at a nightclub -- you hand them out,
check them, and take them back.

Requirements:
    1. __init__(self):
       - Create an empty dict called `sessions` to store active sessions.

    2. create_session(self, username, duration=30):
       - Generate a secure random token using secrets.token_hex(32).
       - Store it in self.sessions with the username and an expiration
         time (current time + duration in seconds).
       - Return the token string.

    3. validate_session(self, token):
       - If the token is not in self.sessions, return None.
       - If the token has expired (current time > expiration), delete it
         from self.sessions and return None.
       - Otherwise, return the username associated with the token.

    4. revoke_session(self, token):
       - If the token exists in self.sessions, delete it and return True.
       - If the token does not exist, return False.

Hints:
    - import secrets, time
    - secrets.token_hex(32) gives a 64-character hex string
    - time.time() returns the current time as a float (seconds since epoch)
    - Expiration = time.time() + duration
"""

import secrets
import time


class SessionManager:
    # YOUR CODE HERE
    pass
