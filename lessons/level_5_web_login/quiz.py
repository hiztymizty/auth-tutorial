"""Level 5 Quiz -- Web Authentication with Flask."""

QUESTIONS = [
    {
        "question": "When a user submits a login form, which HTTP method should the browser use?",
        "options": {
            "A": "GET -- because we're getting access to the site",
            "B": "POST -- because we're sending sensitive data to the server",
            "C": "PUT -- because we're putting our credentials in",
            "D": "DELETE -- because we're deleting the need to authenticate",
        },
        "answer": "B",
        "explanation": (
            "POST sends data in the request body, keeping it out of the URL. "
            "GET would put the username and password right in the URL bar, "
            "which is visible in browser history, server logs, and bookmarks. "
            "Always use POST for sensitive form data."
        ),
    },
    {
        "question": "Why should you NEVER use GET to send a login form?",
        "options": {
            "A": "GET requests are slower than POST requests",
            "B": "GET only works with JSON, not HTML forms",
            "C": "GET puts data in the URL, exposing passwords in history and logs",
            "D": "GET requests can only be sent from the terminal, not a browser",
        },
        "answer": "C",
        "explanation": (
            "GET appends form data to the URL as query parameters, like "
            "/login?username=alice&password=secret123. This means the password "
            "appears in the browser's address bar, browsing history, server "
            "access logs, and could be shared accidentally if someone copies "
            "the URL."
        ),
    },
    {
        "question": "What is a cookie in the context of web authentication?",
        "options": {
            "A": "A JavaScript file that the server runs in the browser",
            "B": "A small piece of data stored by the browser and sent with every request",
            "C": "An encrypted copy of the user's password",
            "D": "A database table that stores user sessions on the server",
        },
        "answer": "B",
        "explanation": (
            "A cookie is a small piece of data that the server tells the "
            "browser to store. The browser then automatically includes it "
            "with every subsequent request to that server. Flask uses a "
            "session cookie to remember that a user is logged in."
        ),
    },
    {
        "question": "Why do we hash passwords before storing them in the database?",
        "options": {
            "A": "To make the passwords shorter so they use less disk space",
            "B": "So that if the database is stolen, attackers only get hashes, not real passwords",
            "C": "Because databases can't store plain text strings",
            "D": "To speed up the login process by making comparison faster",
        },
        "answer": "B",
        "explanation": (
            "If an attacker steals the database (a 'data breach'), they get "
            "whatever is stored. If passwords are in plain text, every user's "
            "password is immediately compromised. If passwords are hashed, "
            "the attacker only has one-way hashes that can't be reversed "
            "back into the original passwords."
        ),
    },
    {
        "question": "What happens if you visit /dashboard without logging in first?",
        "options": {
            "A": "The server crashes with an error",
            "B": "You see an empty page with no content",
            "C": "You are redirected to the login page because your session has no username",
            "D": "The dashboard loads normally because it's a public page",
        },
        "answer": "C",
        "explanation": (
            "The /dashboard route checks if 'username' is in the session. "
            "If you haven't logged in, your session is empty, so the server "
            "redirects you to /login with a flash message saying 'Please "
            "log in first.' This is how protected routes work."
        ),
    },
]
