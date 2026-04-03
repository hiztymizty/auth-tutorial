"""Level 7 Quiz — FINAL COMPREHENSIVE QUIZ.

Covers ALL 7 levels of the Auth Tutor course:
  Levels 1-2: identification, authentication, hashing, salts
  Levels 3-4: sessions, token theft, authorization, least privilege
  Level 5:    POST for login, cookies
  Level 6:    OAuth purpose, redirects
  Level 7:    JWT structure, sessions vs JWTs
"""

QUESTIONS = [
    # ── Level 1: Authentication Basics ───────────────────────────────
    {
        "question": "What is the difference between identification and authentication?",
        "options": {
            "A": "They mean the same thing",
            "B": "Identification is claiming who you are; authentication is PROVING it",
            "C": "Authentication is claiming who you are; identification is proving it",
            "D": "Identification uses passwords; authentication uses usernames",
        },
        "answer": "B",
        "explanation": (
            "Identification is saying 'I am Alice' (a claim). Authentication "
            "is proving that claim -- for example, by providing the correct "
            "password. Identification comes first, then authentication verifies it."
        ),
    },
    {
        "question": "Which of these is something you KNOW (a knowledge credential)?",
        "options": {
            "A": "A fingerprint scan",
            "B": "A physical key card",
            "C": "A password or PIN",
            "D": "A retina scan",
        },
        "answer": "C",
        "explanation": (
            "Credentials fall into categories: something you KNOW (password, PIN), "
            "something you HAVE (key card, phone), and something you ARE (fingerprint, "
            "retina). A password is the classic 'something you know' credential."
        ),
    },
    # ── Level 2: Hashing & Passwords ─────────────────────────────────
    {
        "question": "Why should passwords be hashed before storing them?",
        "options": {
            "A": "Hashing makes passwords easier to remember",
            "B": "So that if the database is stolen, attackers can't read the actual passwords",
            "C": "Hashing makes the database smaller",
            "D": "It's just a tradition with no real benefit",
        },
        "answer": "B",
        "explanation": (
            "Hashing is a one-way function: you can turn a password into a hash, "
            "but you can't reverse it. If attackers steal the database, they get "
            "hashes instead of real passwords, protecting users."
        ),
    },
    {
        "question": "What is a 'salt' in password hashing?",
        "options": {
            "A": "A secret encryption key shared between servers",
            "B": "A random value added to each password before hashing, so identical passwords produce different hashes",
            "C": "A way to make passwords taste better",
            "D": "A compression algorithm for storing passwords",
        },
        "answer": "B",
        "explanation": (
            "A salt is a random value mixed with the password before hashing. "
            "This means two users with the same password will have different hashes, "
            "defeating precomputed attack tables (rainbow tables)."
        ),
    },
    # ── Level 3: Sessions & Tokens ───────────────────────────────────
    {
        "question": "Why do sessions have an expiration time?",
        "options": {
            "A": "To save disk space on the server",
            "B": "To limit damage if a session token is stolen -- it won't work forever",
            "C": "Because browsers can only store cookies for 24 hours",
            "D": "Expiration is optional and has no security benefit",
        },
        "answer": "B",
        "explanation": (
            "If a session token is stolen, expiration limits how long the "
            "attacker can use it. Without expiration, a stolen token would "
            "grant access indefinitely. Short-lived sessions reduce risk."
        ),
    },
    {
        "question": "What can an attacker do if they steal your session token?",
        "options": {
            "A": "Nothing -- tokens are encrypted",
            "B": "Only read your username",
            "C": "Impersonate you and act as you until the session expires or is revoked",
            "D": "Change your password immediately",
        },
        "answer": "C",
        "explanation": (
            "A session token IS your proof of identity. Whoever holds it can "
            "impersonate you. That's why tokens should expire and why HTTPS "
            "is important -- it prevents tokens from being intercepted in transit."
        ),
    },
    # ── Level 4: Authorization ───────────────────────────────────────
    {
        "question": "What is the difference between authentication and authorization?",
        "options": {
            "A": "Authentication decides what you can do; authorization proves who you are",
            "B": "Authentication proves WHO you are; authorization decides WHAT you can do",
            "C": "They are two names for the same process",
            "D": "Authorization always happens before authentication",
        },
        "answer": "B",
        "explanation": (
            "Authentication (AuthN) = verifying identity (who are you?). "
            "Authorization (AuthZ) = checking permissions (what can you do?). "
            "Authentication must happen first before authorization can work."
        ),
    },
    {
        "question": "What does the 'Principle of Least Privilege' mean?",
        "options": {
            "A": "Give everyone admin access to avoid support tickets",
            "B": "Only create accounts for managers",
            "C": "Give each user only the minimum access they need to do their job",
            "D": "Revoke all permissions after each login",
        },
        "answer": "C",
        "explanation": (
            "Least privilege means granting only the permissions required. "
            "If an account is compromised, the damage is limited to what "
            "that account could access -- not the entire system."
        ),
    },
    # ── Level 5: Web Login ───────────────────────────────────────────
    {
        "question": "Why should login forms use POST instead of GET?",
        "options": {
            "A": "POST is faster than GET",
            "B": "GET puts data in the URL, which gets saved in browser history, logs, and bookmarks -- exposing passwords",
            "C": "POST encrypts the data automatically",
            "D": "There is no difference between POST and GET for login",
        },
        "answer": "B",
        "explanation": (
            "GET appends data to the URL (e.g., /login?password=secret), which "
            "appears in browser history, server logs, and can be bookmarked. "
            "POST sends data in the request body, keeping it out of the URL."
        ),
    },
    {
        "question": "What is a cookie in web authentication?",
        "options": {
            "A": "A small piece of data the server asks the browser to store and send back with every request",
            "B": "A type of encryption algorithm",
            "C": "A JavaScript file that runs on the server",
            "D": "A backup copy of your password",
        },
        "answer": "A",
        "explanation": (
            "A cookie is data stored by the browser. The server sets it via "
            "a Set-Cookie header, and the browser automatically includes it "
            "in subsequent requests. This is how sessions persist between "
            "page loads -- the session token lives in the cookie."
        ),
    },
    # ── Level 6: OAuth ───────────────────────────────────────────────
    {
        "question": "What problem does OAuth solve?",
        "options": {
            "A": "It encrypts all passwords in the database",
            "B": "It lets you log into an app using another service (like Google) WITHOUT giving that app your Google password",
            "C": "It replaces all passwords with fingerprint scans",
            "D": "It makes websites load faster",
        },
        "answer": "B",
        "explanation": (
            "OAuth allows delegated authorization. Instead of sharing your "
            "Google password with a third-party app, Google confirms your "
            "identity and gives the app a limited token. Your password stays "
            "only with Google."
        ),
    },
    # ── Level 7: JWT & API Auth ──────────────────────────────────────
    {
        "question": "What are the three parts of a JWT?",
        "options": {
            "A": "Username, password, and timestamp",
            "B": "Header, payload, and signature",
            "C": "Public key, private key, and certificate",
            "D": "Cookie, session ID, and expiration",
        },
        "answer": "B",
        "explanation": (
            "A JWT has three Base64-encoded parts separated by dots: "
            "the HEADER (algorithm and token type), the PAYLOAD (claims/data "
            "like username and expiration), and the SIGNATURE (proof that "
            "the token hasn't been tampered with)."
        ),
    },
]
