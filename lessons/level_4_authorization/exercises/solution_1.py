"""Solution for Exercise 1 — File Access Control System.

This is the reference solution.  Compare it with your own work in
exercise_1.py to check your understanding.
"""

# ── PERMISSIONS ──────────────────────────────────────────────────────
PERMISSIONS = {
    "admin":  ["read", "write", "delete"],
    "editor": ["read", "write"],
    "viewer": ["read"],
}

# ── USERS ────────────────────────────────────────────────────────────
USERS = {
    "alice": {"role": "admin"},
    "bob":   {"role": "editor"},
    "carol": {"role": "viewer"},
}


def check_permission(username, action):
    """Return True if *username* is allowed to perform *action*, else False."""
    user = USERS.get(username)
    if user is None:
        return False
    role = user["role"]
    allowed_actions = PERMISSIONS.get(role, [])
    return action in allowed_actions


def perform_file_action(username, action, filename):
    """Attempt a file action; print the outcome and return True/False."""
    if check_permission(username, action):
        print(f"{username} performed {action} on {filename}")
        return True
    else:
        print(f"ACCESS DENIED: {username} cannot {action} {filename}")
        return False


if __name__ == "__main__":
    print("=== Permission Checks ===")
    for user in USERS:
        for action in ("read", "write", "delete"):
            result = check_permission(user, action)
            status = "ALLOWED" if result else "DENIED"
            print(f"  {user:>10} -> {action:<8} : {status}")

    print("\n=== File Actions ===")
    for user in USERS:
        perform_file_action(user, "read", "report.txt")
        perform_file_action(user, "delete", "report.txt")
        print()
