"""
Auto-checker for Exercise 1: Basic Login System.

Validates that the student's exercise_1.py has:
    - A 'users' dict with at least 3 entries
    - An authenticate() function that returns True/False correctly
    - A login() function that exists and is callable
"""

import sys
import os

from utils.checker import CheckResult


def check():
    """Check the student's exercise_1.py and return a CheckResult."""
    # Add the exercises directory to sys.path so we can import exercise_1
    exercises_dir = os.path.dirname(os.path.abspath(__file__))
    if exercises_dir not in sys.path:
        sys.path.insert(0, exercises_dir)

    # Remove cached version so we always get the latest student code
    if "exercise_1" in sys.modules:
        del sys.modules["exercise_1"]

    try:
        import exercise_1
    except SyntaxError as e:
        return CheckResult(
            passed=False,
            message=f"SyntaxError in exercise_1.py: {e}",
            hints=[
                "Check for missing colons, unmatched parentheses, or typos.",
                f"Line {e.lineno}: {e.text.strip() if e.text else '(unknown)'}",
            ],
        )
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"Could not import exercise_1.py: {e}",
            hints=["Make sure the file runs without errors."],
        )

    hints = []

    # Check 1: users dict exists and has 3+ entries
    if not hasattr(exercise_1, "users"):
        return CheckResult(
            passed=False,
            message="Could not find a 'users' variable.",
            hints=["Create a dictionary called 'users' with username:password pairs."],
        )

    if not isinstance(exercise_1.users, dict):
        return CheckResult(
            passed=False,
            message="'users' should be a dictionary.",
            hints=["Use curly braces: users = {'alice': 'password123', ...}"],
        )

    if len(exercise_1.users) < 3:
        return CheckResult(
            passed=False,
            message=f"'users' has {len(exercise_1.users)} entries (need at least 3).",
            hints=["Add more username:password pairs to the 'users' dictionary."],
        )

    # Check 2: authenticate function exists and works correctly
    if not hasattr(exercise_1, "authenticate"):
        return CheckResult(
            passed=False,
            message="Could not find an 'authenticate' function.",
            hints=["Define: def authenticate(username, password):"],
        )

    if not callable(exercise_1.authenticate):
        return CheckResult(
            passed=False,
            message="'authenticate' is not callable.",
            hints=["Make sure 'authenticate' is defined as a function with def."],
        )

    # Pick the first user from their dict to test with
    test_username = list(exercise_1.users.keys())[0]
    test_password = exercise_1.users[test_username]

    # Test: valid credentials should return True
    result = exercise_1.authenticate(test_username, test_password)
    if result is not True:
        return CheckResult(
            passed=False,
            message="authenticate() did not return True for valid credentials.",
            hints=[
                f"authenticate('{test_username}', '{test_password}') should return True.",
                "Check that you compare both username and password correctly.",
            ],
        )

    # Test: wrong password should return False
    result = exercise_1.authenticate(test_username, "WRONG_PASSWORD_xyz")
    if result is not False:
        return CheckResult(
            passed=False,
            message="authenticate() did not return False for a wrong password.",
            hints=[
                "If the password doesn't match, return False.",
            ],
        )

    # Test: unknown user should return False
    result = exercise_1.authenticate("__nonexistent_user__", "anything")
    if result is not False:
        return CheckResult(
            passed=False,
            message="authenticate() did not return False for an unknown user.",
            hints=[
                "If the username is not in the users dict, return False.",
                "Check: if username in users and users[username] == password",
            ],
        )

    # Check 3: login function exists
    if not hasattr(exercise_1, "login"):
        return CheckResult(
            passed=False,
            message="Could not find a 'login' function.",
            hints=["Define: def login():"],
        )

    if not callable(exercise_1.login):
        return CheckResult(
            passed=False,
            message="'login' is not callable.",
            hints=["Make sure 'login' is defined as a function with def."],
        )

    # All checks passed
    return CheckResult(
        passed=True,
        message="All checks passed! Your login system works correctly.",
    )
