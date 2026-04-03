"""Solution for Exercise 1 -- Simulated OAuth2 Flow.

This is the reference solution.  Compare it with your own work in
exercise_1.py to check your understanding.
"""

import secrets


class FakeOAuthProvider:
    """Simulates an OAuth2 provider like GitHub."""

    def __init__(self):
        self.users = {
            "user_1": {"name": "Alice", "email": "alice@example.com"},
            "user_2": {"name": "Bob", "email": "bob@example.com"},
        }
        self.auth_codes = {}
        self.tokens = {}
        self.client_secret = "top_secret_value"

    def authorize(self, client_id, user_id):
        """User approves access. Return an authorization code string."""
        code = secrets.token_hex(8)
        self.auth_codes[code] = user_id
        return code

    def exchange_code(self, code, client_id, client_secret):
        """Exchange an auth code for an access token. Return token or None."""
        if code not in self.auth_codes:
            return None
        if client_secret != self.client_secret:
            return None
        user_id = self.auth_codes.pop(code)  # single-use
        token = secrets.token_hex(16)
        self.tokens[token] = user_id
        return token

    def get_user_info(self, access_token):
        """Return user info dict for a valid token, or None."""
        user_id = self.tokens.get(access_token)
        if user_id is None:
            return None
        return self.users.get(user_id)


class OAuthClient:
    """Simulates a third-party app that uses OAuth to log users in."""

    def __init__(self, client_id, client_secret, provider):
        self.client_id = client_id
        self.client_secret = client_secret
        self.provider = provider

    def start_login(self, user_id):
        """Initiate login: get an auth code from the provider. Return the code."""
        code = self.provider.authorize(self.client_id, user_id)
        return code

    def handle_callback(self, code):
        """Handle the redirect callback: exchange code, fetch user info. Return user info dict or None."""
        token = self.provider.exchange_code(code, self.client_id, self.client_secret)
        if token is None:
            return None
        user_info = self.provider.get_user_info(token)
        return user_info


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
