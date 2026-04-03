"""Level 2 Checker — validates the student's exercise_1.py implementation.

Checks:
    1. hash_password returns the correct SHA-256 hex digest.
    2. hash_password is consistent (same input = same output).
    3. users dict has 3+ entries, each value is a 64-char hex string.
    4. verify_password returns True/False correctly.
    5. authenticate works for known users and rejects unknown users.
"""

import hashlib

from utils.checker import CheckResult


def check() -> CheckResult:
    """Run all checks and return a single CheckResult."""
    try:
        from lessons.level_2_hashing.exercises.exercise_1 import (
            hash_password,
            users,
            verify_password,
            authenticate,
        )
    except ImportError as exc:
        return CheckResult(
            passed=False,
            message=f"Could not import exercise_1: {exc}",
            hints=["Make sure exercise_1.py is in lessons/level_2_hashing/exercises/."],
        )

    # ── Check 1: hash_password returns correct SHA-256 hex ────────
    test_input = "password123"
    expected = hashlib.sha256(test_input.encode()).hexdigest()
    result = hash_password(test_input)

    if result is None:
        return CheckResult(
            passed=False,
            message="hash_password returned None.",
            hints=[
                "Did you forget to return a value?",
                "Use: return hashlib.sha256(password.encode()).hexdigest()",
            ],
        )

    if result != expected:
        return CheckResult(
            passed=False,
            message=f"hash_password('{test_input}') returned an incorrect hash.",
            hints=[
                f"Expected: {expected[:16]}...",
                f"Got:      {str(result)[:16]}...",
                "Make sure you call .encode() on the string before hashing.",
            ],
        )

    # ── Check 2: hash_password is consistent ──────────────────────
    if hash_password(test_input) != hash_password(test_input):
        return CheckResult(
            passed=False,
            message="hash_password is not consistent — same input gave different outputs.",
            hints=[
                "A hash function must return the same result for the same input.",
                "Make sure you are not adding random data (no salt in this exercise).",
            ],
        )

    # ── Check 3: users dict has 3+ entries with 64-char hex hashes ─
    if not isinstance(users, dict):
        return CheckResult(
            passed=False,
            message="'users' should be a dict.",
            hints=["Example: users = {'alice': hash_password('password123'), ...}"],
        )

    if len(users) < 3:
        return CheckResult(
            passed=False,
            message=f"'users' has only {len(users)} entries — need at least 3.",
            hints=["Add more users: users = {'alice': ..., 'bob': ..., 'charlie': ...}"],
        )

    for username, stored_hash in users.items():
        if not isinstance(stored_hash, str) or len(stored_hash) != 64:
            return CheckResult(
                passed=False,
                message=f"users['{username}'] is not a valid 64-character hex hash.",
                hints=[
                    "Each value should be the result of hash_password(some_password).",
                    f"Got: {repr(stored_hash)[:40]}",
                ],
            )
        # Quick hex check
        try:
            int(stored_hash, 16)
        except ValueError:
            return CheckResult(
                passed=False,
                message=f"users['{username}'] is not valid hexadecimal.",
                hints=["Make sure you are using hash_password() to produce the values."],
            )

    # ── Check 4: verify_password works correctly ──────────────────
    known_pw = "testpass"
    known_hash = hashlib.sha256(known_pw.encode()).hexdigest()

    if verify_password(known_pw, known_hash) is not True:
        return CheckResult(
            passed=False,
            message="verify_password returned wrong result for a matching password.",
            hints=[
                "Hash the attempt, then compare: hash_password(attempt) == stored_hash",
            ],
        )

    if verify_password("wrongpass", known_hash) is not False:
        return CheckResult(
            passed=False,
            message="verify_password should return False for a wrong password.",
            hints=["Make sure you compare the hashes, not the raw strings."],
        )

    # ── Check 5: authenticate handles known and unknown users ─────
    # Pick the first user in the dict and try authenticating with their hash
    first_user = next(iter(users))
    # We don't know their plaintext, so test with a fresh user approach:
    # Instead, verify authenticate returns False for unknown users.
    if authenticate("__nonexistent_user_xyz__", "anything") is not False:
        return CheckResult(
            passed=False,
            message="authenticate should return False for unknown usernames.",
            hints=["Check if the username is in the users dict first."],
        )

    # Verify authenticate correctly delegates to verify_password by
    # temporarily injecting a known entry.
    _backup = dict(users)
    test_user = "__checker_test_user__"
    test_pw = "checker_secret"
    users[test_user] = hash_password(test_pw)

    try:
        if authenticate(test_user, test_pw) is not True:
            return CheckResult(
                passed=False,
                message="authenticate returned False for a valid username/password pair.",
                hints=[
                    "Look up the user in users, then call verify_password.",
                ],
            )

        if authenticate(test_user, "wrong") is not False:
            return CheckResult(
                passed=False,
                message="authenticate should return False for a wrong password.",
                hints=["verify_password should return False for mismatched hashes."],
            )
    finally:
        # Clean up injected user
        users.pop(test_user, None)

    # ── All checks passed ─────────────────────────────────────────
    return CheckResult(
        passed=True,
        message="All checks passed!  Your password hashing implementation is correct.",
    )


if __name__ == "__main__":
    from utils.checker import format_check_result

    print(format_check_result(check()))
