"""Level 5 -- Web Authentication with Flask.

Teaches: HTTP requests, Flask web framework, databases, cookies,
sessions, and how real login/registration works on the web.

Analogy: Routes are doors, templates are rooms, sessions are wristbands.
"""

from utils.display import (
    banner, section_header, story_text, code_block, code_output,
    info, success, error, warning, wait_for_enter,
)


def run_lesson():
    """Run the Level 5 lesson on web authentication with Flask."""

    # -- Story --------------------------------------------------------
    print()
    print(section_header("STORY: From the Terminal to the Browser"))
    print()
    print(story_text(
        "So far, everything we've built runs in a terminal. But real\n"
        "authentication happens on WEBSITES. Think about logging into\n"
        "Instagram, Gmail, or GitHub.\n\n"
        "Here's what actually happens when you log in:\n\n"
        "  1. You FILL OUT a form (username + password)\n"
        "  2. Your browser SENDS that data to the server (POST request)\n"
        "  3. The server CHECKS your credentials against a database\n"
        "  4. If correct, the server creates a SESSION and sends back\n"
        "     a COOKIE -- a tiny piece of data your browser stores\n"
        "  5. Every future request includes that cookie, so the server\n"
        "     knows you're still logged in\n\n"
        "Today we're going to build this whole system ourselves with\n"
        "Python and Flask!"
    ))
    print()
    wait_for_enter()

    # -- Key Concept: HTTP Requests -----------------------------------
    print(section_header("KEY CONCEPT: HTTP Requests (GET vs POST)"))
    print()
    print(info(
        "Every time your browser loads a page, it sends an HTTP request.\n"
        "  There are two main types:\n\n"
        "  GET  = 'Give me this page.'\n"
        "         Used when you visit a URL or click a link.\n"
        "         Data is visible in the URL (bad for passwords!).\n\n"
        "  POST = 'Here's some data. Process it.'\n"
        "         Used when you submit a form.\n"
        "         Data is sent in the request body (hidden from the URL)."
    ))
    print()
    print(code_block(
        "# When you type http://example.com/login in your browser:\n"
        "# -> Browser sends: GET /login\n"
        "# -> Server responds: here's the login page (HTML form)\n"
        "\n"
        "# When you fill in the form and click 'Log In':\n"
        "# -> Browser sends: POST /login  (with username & password)\n"
        "# -> Server responds: success! here's a cookie + redirect"
    ))
    print()
    wait_for_enter()

    # -- Key Concept: Flask -------------------------------------------
    print(section_header("KEY CONCEPT: Flask -- A Python Web Framework"))
    print()
    print(info(
        "Flask is a lightweight Python library for building websites.\n"
        "  Think of it like this:\n\n"
        "  ROUTES     = doors into your website\n"
        "               Each URL (like /login, /dashboard) is a door.\n"
        "               A Python function runs when someone opens it.\n\n"
        "  TEMPLATES  = rooms behind the doors\n"
        "               HTML files that Flask fills in with data and\n"
        "               sends back to the browser.\n\n"
        "  SESSIONS   = wristbands\n"
        "               After you log in, Flask gives your browser a\n"
        "               session cookie. It's like a wristband that says\n"
        "               'this person is authenticated -- let them in.'"
    ))
    print()
    print(code_block(
        "from flask import Flask, session, redirect\n"
        "\n"
        "app = Flask(__name__)\n"
        "app.secret_key = 'a-random-secret-key'\n"
        "\n"
        "@app.route('/login', methods=['GET', 'POST'])\n"
        "def login():\n"
        "    # GET  -> show the login form\n"
        "    # POST -> check the credentials\n"
        "    ...\n"
        "\n"
        "@app.route('/dashboard')\n"
        "def dashboard():\n"
        "    if 'username' not in session:\n"
        "        return redirect('/login')   # no wristband!\n"
        "    return 'Welcome to the dashboard!'"
    ))
    print()
    wait_for_enter()

    # -- App Structure ------------------------------------------------
    print(section_header("THE FLASK APP: File Structure"))
    print()
    print(info("Our web app lives in the 'app/' folder and has this structure:"))
    print()
    print(code_block(
        "level_5_web_login/\n"
        "  app/\n"
        "    app.py              <- The Flask server (routes + logic)\n"
        "    templates/\n"
        "      base.html         <- Shared layout (dark theme, CSS)\n"
        "      login.html        <- Login form page\n"
        "      register.html     <- Registration form page\n"
        "      dashboard.html    <- Protected page (logged-in only)"
    ))
    print()
    print(info(
        "app.py contains:\n"
        "  - SQLite database setup (stores users in auth.db)\n"
        "  - hash_password()   -- salts + SHA-256 hashes a password\n"
        "  - verify_password() -- checks a password against the hash\n"
        "  - Routes: /, /register, /login, /dashboard, /logout"
    ))
    print()
    wait_for_enter()

    # -- How Each Route Works -----------------------------------------
    print(section_header("HOW EACH ROUTE WORKS"))
    print()
    print(code_block(
        "# / (index)\n"
        "#   If logged in  -> redirect to /dashboard\n"
        "#   If not        -> redirect to /login\n"
        "\n"
        "# /register (GET)\n"
        "#   Show the registration form\n"
        "\n"
        "# /register (POST)\n"
        "#   1. Read username + password from the form\n"
        "#   2. Check that username isn't already taken\n"
        "#   3. Hash the password (salt + SHA-256)\n"
        "#   4. Save username + hashed password to the database\n"
        "#   5. Redirect to /login with a success message\n"
        "\n"
        "# /login (GET)\n"
        "#   Show the login form\n"
        "\n"
        "# /login (POST)\n"
        "#   1. Read username + password from the form\n"
        "#   2. Look up the user in the database\n"
        "#   3. Verify the password against the stored hash\n"
        "#   4. If correct: session['username'] = username -> /dashboard\n"
        "#   5. If wrong:  flash an error -> back to /login\n"
        "\n"
        "# /dashboard\n"
        "#   If 'username' in session -> show welcome page\n"
        "#   Otherwise               -> redirect to /login\n"
        "\n"
        "# /logout\n"
        "#   Remove 'username' from session -> redirect to /login"
    ))
    print()
    wait_for_enter()

    # -- How to Run ---------------------------------------------------
    print(section_header("TRY IT YOURSELF: Running the App"))
    print()
    print(success("To start the Flask app, open a separate terminal and run:"))
    print()
    print(code_block(
        "cd lessons/level_5_web_login/app\n"
        "python app.py"
    ))
    print()
    print(info("Then open your browser and go to http://localhost:5000"))
    print()
    wait_for_enter()

    # -- Step-by-Step Walkthrough -------------------------------------
    print(section_header("WALKTHROUGH: What to Do in the Browser"))
    print()
    print(info(
        "Step 1: REGISTER\n"
        "  - Go to http://localhost:5000/register\n"
        "  - Pick a username and password\n"
        "  - Click 'Register'\n"
        "  - You'll see a success message and be redirected to login"
    ))
    print()
    print(info(
        "Step 2: LOG IN\n"
        "  - Enter the username and password you just created\n"
        "  - Click 'Log In'\n"
        "  - If the credentials are correct, you'll see the dashboard"
    ))
    print()
    print(info(
        "Step 3: DASHBOARD\n"
        "  - The dashboard says 'Welcome, <your name>!'\n"
        "  - This page is PROTECTED -- try opening it in a private\n"
        "    window without logging in. You'll be sent back to login."
    ))
    print()
    print(info(
        "Step 4: LOG OUT\n"
        "  - Click 'Log Out' on the dashboard\n"
        "  - Your session cookie is cleared\n"
        "  - Try going to /dashboard again -- you'll be redirected"
    ))
    print()
    wait_for_enter()

    # -- Summary ------------------------------------------------------
    print(section_header("SUMMARY"))
    print()
    print(success("HTTP GET requests ask for pages; POST sends form data"))
    print(success("Flask routes map URLs to Python functions"))
    print(success("Templates are HTML files that Flask fills in with data"))
    print(success("Passwords are hashed (salt + SHA-256) before storage"))
    print(success("Sessions use cookies to remember who is logged in"))
    print(success("Protected pages check the session before showing content"))
    print()
    print(info(
        "Next up: an exercise where you add a 'change password' feature\n"
        "  to the Flask app!"
    ))
    print()
    wait_for_enter()
