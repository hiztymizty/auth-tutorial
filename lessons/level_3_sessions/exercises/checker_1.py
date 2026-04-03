"""
Level 3, Exercise 1: Checker

Validates the student's SessionManager implementation by running
a series of automated checks.
"""

import time

from utils.checker import CheckResult


def check(module):
    """Run all checks against the student's exercise_1 module.

    Args:
        module: The imported exercise_1 module containing SessionManager.

    Returns:
        A list of CheckResult objects.
    """
    results = []

    # -- Check 1: SessionManager class exists ----------------------------
    if not hasattr(module, "SessionManager"):
        results.append(CheckResult(
            passed=False,
            message="SessionManager class not found.",
            hints=["Make sure you define: class SessionManager:"],
        ))
        return results  # can't continue without the class

    results.append(CheckResult(
        passed=True,
        message="SessionManager class exists.",
    ))

    # -- Check 2: sessions attribute -------------------------------------
    try:
        sm = module.SessionManager()
    except Exception as exc:
        results.append(CheckResult(
            passed=False,
            message=f"Could not create SessionManager: {exc}",
            hints=["__init__ should take no arguments (besides self)."],
        ))
        return results

    if not hasattr(sm, "sessions"):
        results.append(CheckResult(
            passed=False,
            message="SessionManager instance has no 'sessions' attribute.",
            hints=["In __init__, set self.sessions = {}"],
        ))
        return results

    if not isinstance(sm.sessions, dict):
        results.append(CheckResult(
            passed=False,
            message=f"sessions should be a dict, got {type(sm.sessions).__name__}.",
            hints=["self.sessions should start as an empty dict: {}"],
        ))
        return results

    results.append(CheckResult(
        passed=True,
        message="sessions attribute is a dict.",
    ))

    # -- Check 3: create_session returns a token string ------------------
    try:
        token = sm.create_session("alice")
    except Exception as exc:
        results.append(CheckResult(
            passed=False,
            message=f"create_session('alice') raised: {exc}",
            hints=[
                "create_session should accept (self, username, duration=30).",
                "Use secrets.token_hex(32) to generate the token.",
            ],
        ))
        return results

    if not isinstance(token, str):
        results.append(CheckResult(
            passed=False,
            message=f"create_session should return a string, got {type(token).__name__}.",
        ))
        return results

    if len(token) < 16:
        results.append(CheckResult(
            passed=False,
            message=f"Token is too short ({len(token)} chars). Use secrets.token_hex(32).",
            hints=["secrets.token_hex(32) produces a 64-character hex string."],
        ))
        return results

    results.append(CheckResult(
        passed=True,
        message=f"create_session returns a token string ({len(token)} chars).",
    ))

    # -- Check 4: validate_session returns username for valid token ------
    try:
        user = sm.validate_session(token)
    except Exception as exc:
        results.append(CheckResult(
            passed=False,
            message=f"validate_session raised: {exc}",
            hints=["validate_session(token) should return the username or None."],
        ))
        return results

    if user != "alice":
        results.append(CheckResult(
            passed=False,
            message=f"validate_session should return 'alice', got {user!r}.",
            hints=["Look up the token in self.sessions and return the username."],
        ))
    else:
        results.append(CheckResult(
            passed=True,
            message="validate_session returns correct username for valid token.",
        ))

    # -- Check 5: validate_session returns None for unknown token --------
    try:
        unknown = sm.validate_session("not_a_real_token_at_all")
    except Exception as exc:
        results.append(CheckResult(
            passed=False,
            message=f"validate_session raised for unknown token: {exc}",
        ))
        return results

    if unknown is not None:
        results.append(CheckResult(
            passed=False,
            message=f"validate_session should return None for unknown token, got {unknown!r}.",
            hints=["If the token isn't in self.sessions, return None."],
        ))
    else:
        results.append(CheckResult(
            passed=True,
            message="validate_session returns None for unknown token.",
        ))

    # -- Check 6: revoke_session works -----------------------------------
    sm2 = module.SessionManager()
    revoke_token = sm2.create_session("bob")

    try:
        revoked = sm2.revoke_session(revoke_token)
    except Exception as exc:
        results.append(CheckResult(
            passed=False,
            message=f"revoke_session raised: {exc}",
            hints=["revoke_session should delete the token and return True."],
        ))
        return results

    if revoked is not True:
        results.append(CheckResult(
            passed=False,
            message=f"revoke_session should return True for existing token, got {revoked!r}.",
        ))
    else:
        results.append(CheckResult(
            passed=True,
            message="revoke_session returns True for existing token.",
        ))

    # Verify the token is actually gone
    after_revoke = sm2.validate_session(revoke_token)
    if after_revoke is not None:
        results.append(CheckResult(
            passed=False,
            message="Token still valid after revoke_session -- it should be deleted.",
            hints=["Use 'del self.sessions[token]' to remove it."],
        ))

    # Check revoke returns False for non-existent token
    try:
        revoked_fake = sm2.revoke_session("totally_fake_token")
    except Exception as exc:
        results.append(CheckResult(
            passed=False,
            message=f"revoke_session raised for unknown token: {exc}",
            hints=["If the token isn't in self.sessions, just return False."],
        ))
        return results

    if revoked_fake is not False:
        results.append(CheckResult(
            passed=False,
            message=f"revoke_session should return False for unknown token, got {revoked_fake!r}.",
        ))
    else:
        results.append(CheckResult(
            passed=True,
            message="revoke_session returns False for unknown token.",
        ))

    # -- Check 7: expired sessions return None ---------------------------
    sm3 = module.SessionManager()
    expired_token = sm3.create_session("charlie", duration=0)
    time.sleep(0.1)  # ensure it's expired

    try:
        expired_user = sm3.validate_session(expired_token)
    except Exception as exc:
        results.append(CheckResult(
            passed=False,
            message=f"validate_session raised for expired token: {exc}",
        ))
        return results

    if expired_user is not None:
        results.append(CheckResult(
            passed=False,
            message=f"Expired token should return None, got {expired_user!r}.",
            hints=[
                "Check if time.time() > session['expires'].",
                "If expired, delete the session and return None.",
            ],
        ))
    else:
        results.append(CheckResult(
            passed=True,
            message="Expired session correctly returns None.",
        ))

    return results
