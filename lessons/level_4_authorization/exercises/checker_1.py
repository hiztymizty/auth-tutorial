"""Checker for Exercise 1 — File Access Control System.

Validates the student's PERMISSIONS, USERS, check_permission, and
perform_file_action implementations.
"""

import importlib
import io
import contextlib

from utils.checker import CheckResult


def check():
    """Run all checks and return a single CheckResult."""
    hints = []

    # ── Import student module ────────────────────────────────────────
    try:
        mod = importlib.import_module(
            "lessons.level_4_authorization.exercises.exercise_1"
        )
        importlib.reload(mod)  # pick up latest changes
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"Could not import exercise_1: {e}",
            hints=["Make sure exercise_1.py has no syntax errors."],
        )

    # ── Check 1: PERMISSIONS dict ────────────────────────────────────
    perms = getattr(mod, "PERMISSIONS", None)
    if not isinstance(perms, dict) or not perms:
        return CheckResult(
            passed=False,
            message="PERMISSIONS is missing or empty.",
            hints=["PERMISSIONS should be a dict mapping role names to lists of actions."],
        )

    expected_roles = {
        "admin":  {"read", "write", "delete"},
        "editor": {"read", "write"},
        "viewer": {"read"},
    }
    for role, expected_actions in expected_roles.items():
        role_actions = perms.get(role)
        if role_actions is None:
            return CheckResult(
                passed=False,
                message=f'PERMISSIONS is missing the "{role}" role.',
                hints=[f'Add "{role}" as a key in PERMISSIONS with the right actions.'],
            )
        if set(role_actions) != expected_actions:
            return CheckResult(
                passed=False,
                message=f'PERMISSIONS["{role}"] has wrong actions: {role_actions}',
                hints=[f'"{role}" should allow: {sorted(expected_actions)}'],
            )

    # ── Check 2: USERS dict ──────────────────────────────────────────
    users = getattr(mod, "USERS", None)
    if not isinstance(users, dict) or len(users) < 3:
        return CheckResult(
            passed=False,
            message="USERS must be a dict with at least 3 users.",
            hints=["Each value should be a dict like {'role': 'admin'}."],
        )

    roles_present = set()
    for uname, udata in users.items():
        if not isinstance(udata, dict) or "role" not in udata:
            return CheckResult(
                passed=False,
                message=f'USERS["{uname}"] must be a dict with a "role" key.',
                hints=['Example: {"role": "viewer"}'],
            )
        roles_present.add(udata["role"])

    for role in ("admin", "editor", "viewer"):
        if role not in roles_present:
            return CheckResult(
                passed=False,
                message=f'No user has the "{role}" role.',
                hints=[f"Add a user with 'role': '{role}' to USERS."],
            )

    # ── Check 3: check_permission ────────────────────────────────────
    check_perm = getattr(mod, "check_permission", None)
    if check_perm is None:
        return CheckResult(
            passed=False,
            message="check_permission function not found.",
            hints=["Define check_permission(username, action) in your exercise."],
        )

    # Pick one user per role for testing
    role_users = {}
    for uname, udata in users.items():
        role_users.setdefault(udata["role"], uname)

    # Admin should be allowed for all actions
    admin_user = role_users["admin"]
    for action in ("read", "write", "delete"):
        if not check_perm(admin_user, action):
            hints.append(f'check_permission("{admin_user}", "{action}") should be True (admin).')
            return CheckResult(passed=False, message="check_permission returned wrong result.", hints=hints)

    # Editor should be allowed read/write, denied delete
    editor_user = role_users["editor"]
    for action in ("read", "write"):
        if not check_perm(editor_user, action):
            hints.append(f'check_permission("{editor_user}", "{action}") should be True (editor).')
            return CheckResult(passed=False, message="check_permission returned wrong result.", hints=hints)
    if check_perm(editor_user, "delete"):
        hints.append(f'check_permission("{editor_user}", "delete") should be False (editor).')
        return CheckResult(passed=False, message="check_permission returned wrong result.", hints=hints)

    # Viewer should be allowed read only
    viewer_user = role_users["viewer"]
    if not check_perm(viewer_user, "read"):
        hints.append(f'check_permission("{viewer_user}", "read") should be True (viewer).')
        return CheckResult(passed=False, message="check_permission returned wrong result.", hints=hints)
    for action in ("write", "delete"):
        if check_perm(viewer_user, action):
            hints.append(f'check_permission("{viewer_user}", "{action}") should be False (viewer).')
            return CheckResult(passed=False, message="check_permission returned wrong result.", hints=hints)

    # Unknown user should always return False
    if check_perm("__unknown_user_xyz__", "read"):
        return CheckResult(
            passed=False,
            message="check_permission should return False for unknown users.",
            hints=["If the username isn't in USERS, return False."],
        )

    # ── Check 4: perform_file_action ─────────────────────────────────
    perform = getattr(mod, "perform_file_action", None)
    if perform is None:
        return CheckResult(
            passed=False,
            message="perform_file_action function not found.",
            hints=["Define perform_file_action(username, action, filename)."],
        )

    # Allowed action should return True
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        result = perform(admin_user, "read", "test.txt")
    if result is not True:
        return CheckResult(
            passed=False,
            message="perform_file_action should return True when the action is allowed.",
            hints=["Call check_permission first, then return True if allowed."],
        )

    # Denied action should return False
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        result = perform(viewer_user, "delete", "test.txt")
    if result is not False:
        return CheckResult(
            passed=False,
            message="perform_file_action should return False when the action is denied.",
            hints=["Return False when check_permission returns False."],
        )

    # ── All checks passed ────────────────────────────────────────────
    return CheckResult(
        passed=True,
        message="All checks passed! Your file access control system works correctly.",
    )
