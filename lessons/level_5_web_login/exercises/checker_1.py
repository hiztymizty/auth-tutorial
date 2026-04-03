"""Checker for Exercise 1 -- Change Password Feature.

Validates that the student has added the change-password route,
template, and dashboard link correctly.
"""

import os

from utils.checker import CheckResult


APP_DIR = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    os.pardir,
    "app",
)
APP_PY = os.path.join(APP_DIR, "app.py")
TEMPLATES_DIR = os.path.join(APP_DIR, "templates")
CHANGE_PW_HTML = os.path.join(TEMPLATES_DIR, "change_password.html")
DASHBOARD_HTML = os.path.join(TEMPLATES_DIR, "dashboard.html")


def check():
    """Run all checks and return a single CheckResult."""

    # ── Check 1: app.py contains the change_password route ──────────
    if not os.path.isfile(APP_PY):
        return CheckResult(
            passed=False,
            message="Could not find app/app.py.",
            hints=["Make sure the file exists at lessons/level_5_web_login/app/app.py"],
        )

    with open(APP_PY, "r", encoding="utf-8") as f:
        app_code = f.read()

    if "change_password" not in app_code and "change-password" not in app_code:
        return CheckResult(
            passed=False,
            message='app.py does not contain a "change_password" route.',
            hints=[
                'Add a route like: @app.route("/change-password", methods=["GET", "POST"])',
                "Define a function called change_password() under it.",
            ],
        )

    # ── Check 2: Route verifies the old password ────────────────────
    if "verify_password" not in app_code or "old_password" not in app_code:
        return CheckResult(
            passed=False,
            message="The change-password route doesn't appear to verify the old password.",
            hints=[
                "You need to call verify_password(old_password, user['password'])",
                "to confirm the user knows their current password before changing it.",
            ],
        )

    # ── Check 3: Route hashes the new password ──────────────────────
    if "hash_password" not in app_code:
        return CheckResult(
            passed=False,
            message="app.py doesn't use hash_password anywhere.",
            hints=[
                "Call hash_password(new_password) to create a salted hash",
                "before storing the new password in the database.",
            ],
        )

    # Check that hash_password is used in the context of new_password
    if "new_password" not in app_code:
        return CheckResult(
            passed=False,
            message="The change-password route doesn't read a new_password from the form.",
            hints=[
                'Use request.form.get("new_password") to read the new password.',
            ],
        )

    # ── Check 4: change_password.html template exists ───────────────
    if not os.path.isfile(CHANGE_PW_HTML):
        return CheckResult(
            passed=False,
            message="Template change_password.html not found.",
            hints=[
                "Create app/templates/change_password.html",
                "It should extend base.html and have a form with POST method.",
            ],
        )

    with open(CHANGE_PW_HTML, "r", encoding="utf-8") as f:
        template_code = f.read()

    # ── Check 5: Template has required form fields ──────────────────
    if "old_password" not in template_code:
        return CheckResult(
            passed=False,
            message='change_password.html is missing an "old_password" field.',
            hints=[
                'Add: <input type="password" name="old_password" ...>',
            ],
        )

    if "new_password" not in template_code:
        return CheckResult(
            passed=False,
            message='change_password.html is missing a "new_password" field.',
            hints=[
                'Add: <input type="password" name="new_password" ...>',
            ],
        )

    # ── Check 6: Dashboard links to change-password ─────────────────
    if os.path.isfile(DASHBOARD_HTML):
        with open(DASHBOARD_HTML, "r", encoding="utf-8") as f:
            dashboard_code = f.read()
        if "change-password" not in dashboard_code and "change_password" not in dashboard_code:
            return CheckResult(
                passed=False,
                message="dashboard.html doesn't link to the change-password page.",
                hints=[
                    'Add a link like: <a href="/change-password">Change Password</a>',
                ],
            )

    # ── All checks passed ───────────────────────────────────────────
    return CheckResult(
        passed=True,
        message=(
            "All checks passed! Your change-password feature looks correct. "
            "Try it out by running the Flask app and changing a password."
        ),
    )


if __name__ == "__main__":
    from utils.checker import format_check_result
    result = check()
    print(format_check_result(result))
