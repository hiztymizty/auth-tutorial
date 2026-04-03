"""Checker for Exercise 1 -- Simulated OAuth2 Flow.

Validates the student's FakeOAuthProvider and OAuthClient
implementations.
"""

import importlib

from utils.checker import CheckResult


def check():
    """Run all checks and return a single CheckResult."""

    # -- Import student module -----------------------------------------------
    try:
        mod = importlib.import_module(
            "lessons.level_6_oauth.exercises.exercise_1"
        )
        importlib.reload(mod)  # pick up latest changes
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"Could not import exercise_1: {e}",
            hints=["Make sure exercise_1.py has no syntax errors."],
        )

    # -- Check 1: FakeOAuthProvider class exists -----------------------------
    ProviderCls = getattr(mod, "FakeOAuthProvider", None)
    if ProviderCls is None:
        return CheckResult(
            passed=False,
            message="FakeOAuthProvider class not found.",
            hints=["Define a class called FakeOAuthProvider in exercise_1.py."],
        )

    try:
        provider = ProviderCls()
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"Could not instantiate FakeOAuthProvider: {e}",
            hints=["Make sure __init__ sets up users, auth_codes, tokens, and client_secret."],
        )

    # -- Check 2: authorize returns a string code ----------------------------
    authorize_fn = getattr(provider, "authorize", None)
    if authorize_fn is None:
        return CheckResult(
            passed=False,
            message="FakeOAuthProvider.authorize method not found.",
            hints=["Define authorize(self, client_id, user_id) in FakeOAuthProvider."],
        )

    try:
        code = provider.authorize("test_app", "user_1")
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"authorize() raised an error: {e}",
            hints=["authorize should generate a code with secrets.token_hex and store it."],
        )

    if not isinstance(code, str) or len(code) == 0:
        return CheckResult(
            passed=False,
            message=f"authorize() should return a non-empty string, got: {code!r}",
            hints=["Use secrets.token_hex(8) to generate a random code string."],
        )

    # Check the code was stored
    if not provider.auth_codes:
        return CheckResult(
            passed=False,
            message="authorize() did not store the code in self.auth_codes.",
            hints=["Store the code in self.auth_codes mapping to the user_id."],
        )

    # -- Check 3: exchange_code returns a token ------------------------------
    exchange_fn = getattr(provider, "exchange_code", None)
    if exchange_fn is None:
        return CheckResult(
            passed=False,
            message="FakeOAuthProvider.exchange_code method not found.",
            hints=["Define exchange_code(self, code, client_id, client_secret)."],
        )

    try:
        token = provider.exchange_code(code, "test_app", provider.client_secret)
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"exchange_code() raised an error: {e}",
            hints=["exchange_code should validate the code, remove it, generate a token, and return it."],
        )

    if not isinstance(token, str) or len(token) == 0:
        return CheckResult(
            passed=False,
            message=f"exchange_code() should return a non-empty string token, got: {token!r}",
            hints=["Use secrets.token_hex(16) to generate a random access token."],
        )

    # Check the code was consumed (single-use)
    if code in provider.auth_codes:
        return CheckResult(
            passed=False,
            message="exchange_code() should remove the auth code after use (single-use).",
            hints=["Use self.auth_codes.pop(code) so the code cannot be reused."],
        )

    # Check that reusing the same code returns None
    try:
        reuse_result = provider.exchange_code(code, "test_app", provider.client_secret)
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"exchange_code() raised an error on reused code: {e}",
            hints=["When the code is not found in self.auth_codes, return None."],
        )

    if reuse_result is not None:
        return CheckResult(
            passed=False,
            message="exchange_code() should return None for an already-used code.",
            hints=["Check if the code exists in self.auth_codes before processing."],
        )

    # -- Check 4: get_user_info returns a dict with user info ----------------
    get_info_fn = getattr(provider, "get_user_info", None)
    if get_info_fn is None:
        return CheckResult(
            passed=False,
            message="FakeOAuthProvider.get_user_info method not found.",
            hints=["Define get_user_info(self, access_token) in FakeOAuthProvider."],
        )

    try:
        user_info = provider.get_user_info(token)
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"get_user_info() raised an error: {e}",
            hints=["Look up the token in self.tokens, then return the user dict from self.users."],
        )

    if not isinstance(user_info, dict):
        return CheckResult(
            passed=False,
            message=f"get_user_info() should return a dict, got: {type(user_info).__name__}",
            hints=["Return the user info dict from self.users for the user_id associated with the token."],
        )

    if "name" not in user_info or "email" not in user_info:
        return CheckResult(
            passed=False,
            message=f"get_user_info() returned a dict without 'name' or 'email': {user_info}",
            hints=["The user info dict should have 'name' and 'email' keys."],
        )

    # Check that an invalid token returns None
    try:
        bad_result = provider.get_user_info("totally_fake_token")
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"get_user_info() raised an error on invalid token: {e}",
            hints=["When the token is not found in self.tokens, return None."],
        )

    if bad_result is not None:
        return CheckResult(
            passed=False,
            message="get_user_info() should return None for an invalid token.",
            hints=["Check if access_token exists in self.tokens before looking up user info."],
        )

    # -- Check 5: OAuthClient class exists and works end-to-end --------------
    ClientCls = getattr(mod, "OAuthClient", None)
    if ClientCls is None:
        return CheckResult(
            passed=False,
            message="OAuthClient class not found.",
            hints=["Define a class called OAuthClient in exercise_1.py."],
        )

    # Create fresh instances for the end-to-end test
    try:
        provider2 = ProviderCls()
        client = ClientCls("my_app", provider2.client_secret, provider2)
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"Could not instantiate OAuthClient: {e}",
            hints=["OAuthClient.__init__ should accept (self, client_id, client_secret, provider)."],
        )

    # Check start_login
    start_login_fn = getattr(client, "start_login", None)
    if start_login_fn is None:
        return CheckResult(
            passed=False,
            message="OAuthClient.start_login method not found.",
            hints=["Define start_login(self, user_id) in OAuthClient."],
        )

    try:
        login_code = client.start_login("user_1")
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"start_login() raised an error: {e}",
            hints=["start_login should call self.provider.authorize() and return the code."],
        )

    if not isinstance(login_code, str) or len(login_code) == 0:
        return CheckResult(
            passed=False,
            message=f"start_login() should return a non-empty code string, got: {login_code!r}",
            hints=["Return the auth code from self.provider.authorize()."],
        )

    # Check handle_callback
    callback_fn = getattr(client, "handle_callback", None)
    if callback_fn is None:
        return CheckResult(
            passed=False,
            message="OAuthClient.handle_callback method not found.",
            hints=["Define handle_callback(self, code) in OAuthClient."],
        )

    try:
        result_info = client.handle_callback(login_code)
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"handle_callback() raised an error: {e}",
            hints=["handle_callback should exchange the code for a token, then get user info."],
        )

    if not isinstance(result_info, dict):
        return CheckResult(
            passed=False,
            message=f"handle_callback() should return a user info dict, got: {type(result_info).__name__}",
            hints=["Exchange the code for a token, then use the token to get user info."],
        )

    if result_info.get("name") != "Alice":
        return CheckResult(
            passed=False,
            message=f"handle_callback() returned unexpected user info: {result_info}",
            hints=["For user_1, the returned dict should have name='Alice'."],
        )

    # Check that reusing the code via handle_callback returns None
    try:
        reuse_info = client.handle_callback(login_code)
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"handle_callback() raised an error on reused code: {e}",
            hints=["If exchange_code returns None, handle_callback should return None."],
        )

    if reuse_info is not None:
        return CheckResult(
            passed=False,
            message="handle_callback() should return None when the code has already been used.",
            hints=["Check if the token from exchange_code is None before calling get_user_info."],
        )

    # -- All checks passed ---------------------------------------------------
    return CheckResult(
        passed=True,
        message="All checks passed! Your OAuth2 simulation works correctly.",
    )
