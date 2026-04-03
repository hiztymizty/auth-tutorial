"""Level 5 Flask Web App -- User Registration, Login & Dashboard.

A minimal but complete web authentication app using Flask, SQLite,
and salted SHA-256 password hashing.

Run:
    cd lessons/level_5_web_login/app
    python app.py

Then open http://localhost:5000 in your browser.
"""

import hashlib
import os
import secrets
import sqlite3

from flask import (
    Flask, flash, redirect, render_template, request, session, url_for,
)

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)

DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "auth.db")


# ── Database helpers ────────────────────────────────────────────────

def get_db():
    """Open a connection to the SQLite database."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the users table if it doesn't already exist."""
    conn = get_db()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT    UNIQUE NOT NULL,
            password TEXT    NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


# ── Password helpers ────────────────────────────────────────────────

def hash_password(password):
    """Hash a password with a random salt using SHA-256.

    Returns a string in the format "salt$hash" so the salt is stored
    alongside the hash for later verification.
    """
    salt = secrets.token_hex(16)
    pw_hash = hashlib.sha256((salt + password).encode()).hexdigest()
    return f"{salt}${pw_hash}"


def verify_password(password, stored):
    """Verify a password against a stored 'salt$hash' string.

    Splits the stored value on '$', re-hashes the password with the
    original salt, and compares.
    """
    salt, stored_hash = stored.split("$")
    pw_hash = hashlib.sha256((salt + password).encode()).hexdigest()
    return pw_hash == stored_hash


# ── Routes ──────────────────────────────────────────────────────────

@app.route("/")
def index():
    """Redirect to the dashboard if logged in, otherwise to login."""
    if "username" in session:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/register", methods=["GET", "POST"])
def register():
    """Show the registration form (GET) or create a new user (POST)."""
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        if not username or not password:
            flash("Username and password are required.", "error")
            return redirect(url_for("register"))

        conn = get_db()
        existing = conn.execute(
            "SELECT id FROM users WHERE username = ?", (username,)
        ).fetchone()

        if existing:
            conn.close()
            flash("Username already taken. Choose another.", "error")
            return redirect(url_for("register"))

        hashed = hash_password(password)
        conn.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, hashed),
        )
        conn.commit()
        conn.close()

        flash("Account created! You can now log in.", "success")
        return redirect(url_for("login"))

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    """Show the login form (GET) or authenticate the user (POST)."""
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        conn = get_db()
        user = conn.execute(
            "SELECT * FROM users WHERE username = ?", (username,)
        ).fetchone()
        conn.close()

        if user and verify_password(password, user["password"]):
            session["username"] = username
            flash(f"Welcome back, {username}!", "success")
            return redirect(url_for("dashboard"))

        flash("Invalid username or password.", "error")
        return redirect(url_for("login"))

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    """Protected dashboard -- only accessible when logged in."""
    if "username" not in session:
        flash("Please log in first.", "error")
        return redirect(url_for("login"))
    return render_template("dashboard.html", username=session["username"])


@app.route("/logout")
def logout():
    """Clear the session and redirect to login."""
    session.pop("username", None)
    flash("You have been logged out.", "success")
    return redirect(url_for("login"))


# ── App startup ─────────────────────────────────────────────────────

if __name__ == "__main__":
    init_db()
    print("Starting Auth Tutor Flask app...")
    print("Open http://localhost:5000 in your browser")
    print("Press Ctrl+C to stop the server\n")
    app.run(debug=True, port=5000)
