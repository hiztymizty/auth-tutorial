"""Solution for Exercise 1 -- Change Password Feature.

This file shows the exact code to add.  Compare it with your own
work to check your understanding.
"""

# ── Code to add to app.py (above the if __name__ block) ────────────

ROUTE_CODE = '''
@app.route("/change-password", methods=["GET", "POST"])
def change_password():
    """Show the change-password form (GET) or update the password (POST)."""
    if "username" not in session:
        flash("Please log in first.", "error")
        return redirect(url_for("login"))

    if request.method == "POST":
        old_password     = request.form.get("old_password", "").strip()
        new_password     = request.form.get("new_password", "").strip()
        confirm_password = request.form.get("confirm_password", "").strip()

        if not old_password or not new_password or not confirm_password:
            flash("All fields are required.", "error")
            return redirect(url_for("change_password"))

        conn = get_db()
        user = conn.execute(
            "SELECT * FROM users WHERE username = ?",
            (session["username"],),
        ).fetchone()

        if not verify_password(old_password, user["password"]):
            conn.close()
            flash("Old password is incorrect.", "error")
            return redirect(url_for("change_password"))

        if new_password != confirm_password:
            conn.close()
            flash("New passwords do not match.", "error")
            return redirect(url_for("change_password"))

        hashed = hash_password(new_password)
        conn.execute(
            "UPDATE users SET password = ? WHERE username = ?",
            (hashed, session["username"]),
        )
        conn.commit()
        conn.close()

        flash("Password changed successfully!", "success")
        return redirect(url_for("dashboard"))

    return render_template("change_password.html")
'''


# ── Template to create: templates/change_password.html ──────────────

TEMPLATE_CODE = '''{% extends "base.html" %}

{% block title %}Change Password - Auth Tutor{% endblock %}

{% block content %}
<h2>Change Password</h2>

<form method="POST" action="/change-password">
    <label for="old_password">Current Password</label>
    <input type="password" id="old_password" name="old_password"
           placeholder="Enter your current password" required>

    <label for="new_password">New Password</label>
    <input type="password" id="new_password" name="new_password"
           placeholder="Enter a new password" required>

    <label for="confirm_password">Confirm New Password</label>
    <input type="password" id="confirm_password" name="confirm_password"
           placeholder="Confirm your new password" required>

    <button type="submit">Change Password</button>
</form>

<a class="link" href="/dashboard">Back to Dashboard</a>
{% endblock %}
'''


# ── Line to add to dashboard.html ──────────────────────────────────

DASHBOARD_LINK = '''
<a class="link" href="/change-password">Change Password</a>
'''


if __name__ == "__main__":
    print("=== Route code to add to app.py ===")
    print(ROUTE_CODE)
    print("\n=== Template: change_password.html ===")
    print(TEMPLATE_CODE)
    print("\n=== Link to add to dashboard.html ===")
    print(DASHBOARD_LINK)
