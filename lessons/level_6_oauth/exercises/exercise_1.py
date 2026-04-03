"""Exercise 1 -- Build a Simulated OAuth2 Flow.

In this exercise you will create two classes that simulate the OAuth2
Authorization Code Flow:

    FakeOAuthProvider  -- acts as "GitHub" (the trusted authority)
    OAuthClient        -- acts as the third-party app

Complete the six TODOs below, then run the checker to verify your work.

Hints:
    - Use `secrets.token_hex(...)` to generate random codes and tokens.
    - Auth codes should be stored so they can be validated later.
    - Access tokens should be stored so user info can be looked up later.
"""

import secrets


# ── TODO 1-3: FakeOAuthProvider ─────────────────────────────────────

class FakeOAuthProvider:
    """Simulates an OAuth2 provider like GitHub.

    Attributes:
        users        -- dict mapping user_id to user info dicts
        auth_codes   -- dict mapping auth code strings to user_ids
        tokens       -- dict mapping access token strings to user_ids
        client_secret -- the expected client secret string
    """

    def __init__(self):
        self.users = {
            "user_1": {"name": "Alice", "email": "alice@example.com"},
            "user_2": {"name": "Bob", "email": "bob@example.com"},
        }
        self.auth_codes = {}
        self.tokens = {}
        self.client_secret = "top_secret_value"

    # ── TODO 1 ──────────────────────────────────────────────────────
    # Generate a random auth code (use secrets.token_hex), store it
    # in self.auth_codes mapped to the user_id, and return the code.
    def authorize(self, client_id, user_id):
        """User approves access. Return an authorization code string."""
        pass  # <-- Replace with your implementation

    # ── TODO 2 ──────────────────────────────────────────────────────
    # Validate that the code exists in self.auth_codes and that
    # client_secret matches self.client_secret.
    # If valid: remove the code (it's single-use!), generate an
    #           access token, store it in self.tokens mapped to the
    #           user_id, and return the token.
    # If invalid: return None.
    def exchange_code(self, code, client_id, client_secret):
        """Exchange an auth code for an access token. Return token or None."""
        pass  # <-- Replace with your implementation

    # ── TODO 3 ──────────────────────────────────────────────────────
    # Look up the access_token in self.tokens to find the user_id,
    # then return the user info dict from self.users.
    # If the token is invalid, return None.
    def get_user_info(self, access_token):
        """Return user info dict for a valid token, or None."""
        pass  # <-- Replace with your implementation


# ── TODO 4-5: OAuthClient ──────────────────────────────────────────

class OAuthClient:
    """Simulates a third-party app that uses OAuth to log users in.

    Attributes:
        client_id      -- the app's public identifier
        client_secret  -- the app's secret (must match provider's)
        provider       -- a FakeOAuthProvider instance
    """

    def __init__(self, client_id, client_secret, provider):
        self.client_id = client_id
        self.client_secret = client_secret
        self.provider = provider

    # ── TODO 4 ──────────────────────────────────────────────────────
    # Call self.provider.authorize(...) with the client_id and the
    # given user_id, and return the auth code.
    def start_login(self, user_id):
        """Initiate login: get an auth code from the provider. Return the code."""
        pass  # <-- Replace with your implementation

    # ── TODO 5 ──────────────────────────────────────────────────────
    # 1. Exchange the code for an access token via the provider.
    # 2. If the token is None, return None (something went wrong).
    # 3. Use the token to get user info from the provider.
    # 4. Return the user info dict.
    def handle_callback(self, code):
        """Handle the redirect callback: exchange code, fetch user info. Return user info dict or None."""
        pass  # <-- Replace with your implementation


# ── Quick test (runs only when you execute this file directly) ──────
if __name__ == "__main__":
    provider = FakeOAuthProvider()
    client = OAuthClient("my_app", "top_secret_value", provider)

    print("=== Starting OAuth Login ===")
    code = client.start_login("user_1")
    print(f"Auth code: {code}")

    print("\n=== Handling Callback ===")
    user_info = client.handle_callback(code)
    print(f"User info: {user_info}")

    print("\n=== Reusing code (should fail) ===")
    user_info_2 = client.handle_callback(code)
    print(f"Second attempt: {user_info_2}")
