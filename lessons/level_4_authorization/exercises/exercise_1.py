"""Exercise 1 — Build a File Access Control System.

In this exercise you will create a simple role-based access control
system for file operations.  Three roles exist:

    admin  -> can read, write, and delete files
    editor -> can read and write files
    viewer -> can only read files

Complete the four TODOs below, then run the checker to verify your work.
"""

# ── TODO 1 ──────────────────────────────────────────────────────────
# Create a PERMISSIONS dictionary that maps each role to a list of
# allowed actions.
#
# Example structure:
#   PERMISSIONS = {
#       "role_name": ["action1", "action2"],
#       ...
#   }
#
# Roles : admin, editor, viewer
# Actions: "read", "write", "delete"

PERMISSIONS = {}  # <-- Replace {} with the correct mapping


# ── TODO 2 ──────────────────────────────────────────────────────────
# Create a USERS dictionary with at least 3 users.  Each user maps to
# a dict containing their "role".  Make sure every role (admin, editor,
# viewer) is represented at least once.
#
# Example structure:
#   USERS = {
#       "username": {"role": "role_name"},
#       ...
#   }

USERS = {}  # <-- Replace {} with at least 3 users


# ── TODO 3 ──────────────────────────────────────────────────────────
# Implement check_permission so it returns True if the user is allowed
# to perform the action, and False otherwise.  Unknown usernames
# should always return False.

def check_permission(username, action):
    """Return True if *username* is allowed to perform *action*, else False."""
    pass  # <-- Replace with your implementation


# ── TODO 4 ──────────────────────────────────────────────────────────
# Implement perform_file_action.  It should:
#   1. Call check_permission to see if the user may do the action.
#   2. If allowed:  print "<username> performed <action> on <filename>"
#      and return True.
#   3. If denied:   print "ACCESS DENIED: <username> cannot <action> <filename>"
#      and return False.

def perform_file_action(username, action, filename):
    """Attempt a file action; print the outcome and return True/False."""
    pass  # <-- Replace with your implementation


# ── Quick test (runs only when you execute this file directly) ──────
if __name__ == "__main__":
    # Try these out after completing the TODOs:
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
