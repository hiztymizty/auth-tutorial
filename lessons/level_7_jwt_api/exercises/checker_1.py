"""Checker for Exercise 1 — JWT-Based API Authentication.

Validates the student's create_token, verify_token, api_login,
and api_protected implementations.
"""

import importlib

from utils.checker import CheckResult


def check():
    """Run all checks and return a single CheckResult."""

    # ── Check PyJWT is installed ────────────────────────────────────
    try:
        import jwt
    except ImportError:
        return CheckResult(
            passed=False,
            message="PyJWT is not installed.",
            hints=[
                "Install it with: pip install PyJWT",
                "The package name is PyJWT, but you import it as 'jwt'.",
            ],
        )

    # ── Import student module ───────────────────────────────────────
    try:
        mod = importlib.import_module(
            "lessons.level_7_jwt_api.exercises.exercise_1"
        )
        importlib.reload(mod)  # pick up latest changes
    except ImportError as e:
        if "jwt" in str(e).lower():
            return CheckResult(
                passed=False,
                message="PyJWT is not installed.",
                hints=[
                    "Install it with: pip install PyJWT",
                    "The package name is PyJWT, but you import it as 'jwt'.",
                ],
            )
        return CheckResult(
            passed=False,
            message=f"Could not import exercise_1: {e}",
            hints=["Make sure exercise_1.py has no syntax errors."],
        )
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"Could not import exercise_1: {e}",
            hints=["Make sure exercise_1.py has no syntax errors."],
        )

    secret = "test-checker-secret-key"
    test_user = "testuser"
    test_pass = "testpass123"
    users_db = {test_user: test_pass, "bob": "bobpass"}

    # ── Check 1: create_token returns a string ──────────────────────
    create_token = getattr(mod, "create_token", None)
    if create_token is None:
        return CheckResult(
            passed=False,
            message="create_token function not found.",
            hints=["Define create_token(username, secret_key, expiration=3600)."],
        )

    try:
        token = create_token(test_user, secret)
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"create_token raised an error: {e}",
            hints=[
                "Use jwt.encode(payload, secret_key, algorithm='HS256').",
                "The payload should have 'sub' and 'exp' keys.",
            ],
        )

    if not isinstance(token, str):
        return CheckResult(
            passed=False,
            message=f"create_token should return a string, got {type(token).__name__}.",
            hints=["jwt.encode() returns a string -- just return it directly."],
        )

    if "." not in token:
        return CheckResult(
            passed=False,
            message="create_token returned a string but it doesn't look like a JWT.",
            hints=["A JWT has three parts separated by dots: header.payload.signature"],
        )

    # ── Check 2: verify_token returns username for valid token ──────
    verify_token = getattr(mod, "verify_token", None)
    if verify_token is None:
        return CheckResult(
            passed=False,
            message="verify_token function not found.",
            hints=["Define verify_token(token, secret_key)."],
        )

    try:
        result = verify_token(token, secret)
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"verify_token raised an error: {e}",
            hints=[
                "Use jwt.decode(token, secret_key, algorithms=['HS256']).",
                "Return the 'sub' value from the decoded payload.",
            ],
        )

    if result != test_user:
        return CheckResult(
            passed=False,
            message=f'verify_token should return "{test_user}" for a valid token, got {result!r}.',
            hints=[
                "Decode the token and return decoded['sub'].",
                "Make sure you're returning the username string, not the whole payload.",
            ],
        )

    # ── Check 3: verify_token returns None for invalid token ────────
    try:
        bad_result = verify_token("invalid.token.here", secret)
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"verify_token should return None for invalid tokens, but raised: {e}",
            hints=[
                "Wrap jwt.decode in a try/except block.",
                "Catch jwt.InvalidTokenError (or a broad Exception) and return None.",
            ],
        )

    if bad_result is not None:
        return CheckResult(
            passed=False,
            message=f"verify_token should return None for invalid tokens, got {bad_result!r}.",
            hints=[
                "If jwt.decode raises an exception, return None.",
                "Catch jwt.ExpiredSignatureError, jwt.InvalidTokenError, etc.",
            ],
        )

    # Also check wrong secret key
    try:
        wrong_key_result = verify_token(token, "wrong-secret")
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"verify_token should return None for wrong key, but raised: {e}",
            hints=["Make sure your try/except catches all JWT exceptions."],
        )

    if wrong_key_result is not None:
        return CheckResult(
            passed=False,
            message=f"verify_token should return None when the secret key is wrong, got {wrong_key_result!r}.",
            hints=["A wrong key causes an InvalidSignatureError -- catch it and return None."],
        )

    # ── Check 4: api_login returns token for valid creds ────────────
    api_login = getattr(mod, "api_login", None)
    if api_login is None:
        return CheckResult(
            passed=False,
            message="api_login function not found.",
            hints=["Define api_login(username, password, users_db, secret_key)."],
        )

    try:
        login_token = api_login(test_user, test_pass, users_db, secret)
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"api_login raised an error: {e}",
            hints=[
                "Check if users_db.get(username) == password.",
                "If valid, call create_token and return the result.",
            ],
        )

    if not isinstance(login_token, str):
        return CheckResult(
            passed=False,
            message=f"api_login should return a token string for valid credentials, got {type(login_token).__name__}.",
            hints=["Call create_token(username, secret_key) and return the token."],
        )

    # Verify the login token actually works
    login_user = verify_token(login_token, secret)
    if login_user != test_user:
        return CheckResult(
            passed=False,
            message="api_login returned a token, but it doesn't contain the correct username.",
            hints=["Make sure create_token is called with the correct username."],
        )

    # ── Check 5: api_login returns None for invalid creds ───────────
    try:
        bad_login = api_login(test_user, "wrongpassword", users_db, secret)
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"api_login raised an error for bad credentials: {e}",
            hints=["Return None when the password doesn't match."],
        )

    if bad_login is not None:
        return CheckResult(
            passed=False,
            message=f"api_login should return None for invalid credentials, got {bad_login!r}.",
            hints=["If the username isn't in users_db or the password is wrong, return None."],
        )

    # Also check unknown user
    try:
        unknown_login = api_login("unknown_user", "anypass", users_db, secret)
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"api_login raised an error for unknown user: {e}",
            hints=["Use users_db.get(username) to safely handle missing users."],
        )

    if unknown_login is not None:
        return CheckResult(
            passed=False,
            message="api_login should return None for unknown users.",
            hints=["users_db.get(username) returns None if the user doesn't exist."],
        )

    # ── Check 6: api_protected returns welcome for valid token ──────
    api_protected = getattr(mod, "api_protected", None)
    if api_protected is None:
        return CheckResult(
            passed=False,
            message="api_protected function not found.",
            hints=["Define api_protected(token, secret_key)."],
        )

    try:
        welcome = api_protected(login_token, secret)
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"api_protected raised an error: {e}",
            hints=[
                "Call verify_token first.",
                "If it returns a username, return 'Welcome, <username>!'",
            ],
        )

    if not isinstance(welcome, str):
        return CheckResult(
            passed=False,
            message=f"api_protected should return a string, got {type(welcome).__name__}.",
            hints=["Return a welcome message string like 'Welcome, alice!'"],
        )

    expected_welcome = f"Welcome, {test_user}!"
    if expected_welcome not in welcome:
        return CheckResult(
            passed=False,
            message=f'api_protected should return "{expected_welcome}" for a valid token, got "{welcome}".',
            hints=[
                "Use verify_token to get the username.",
                'Return f"Welcome, {username}!" for valid tokens.',
            ],
        )

    # ── Check 7: api_protected returns error for invalid token ──────
    try:
        denied = api_protected("fake.token.here", secret)
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"api_protected raised an error for invalid token: {e}",
            hints=[
                "verify_token returns None for invalid tokens.",
                "Check for None and return an error message.",
            ],
        )

    if not isinstance(denied, str):
        return CheckResult(
            passed=False,
            message=f"api_protected should return a string for invalid tokens, got {type(denied).__name__}.",
            hints=["Return an error message string like 'Access denied: invalid token'"],
        )

    if "denied" not in denied.lower() and "invalid" not in denied.lower():
        return CheckResult(
            passed=False,
            message=f'api_protected should return an error message for invalid tokens, got "{denied}".',
            hints=[
                'Return "Access denied: invalid token" when verify_token returns None.',
            ],
        )

    # ── All checks passed ───────────────────────────────────────────
    return CheckResult(
        passed=True,
        message=(
            "All checks passed! Your JWT-based API authentication system "
            "works correctly. You've completed the final exercise!"
        ),
    )
