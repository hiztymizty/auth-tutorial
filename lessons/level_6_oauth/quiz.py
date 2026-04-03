"""Level 6 Quiz -- OAuth2 & Third-Party Login."""

QUESTIONS = [
    {
        "question": "What is the main problem that OAuth2 solves?",
        "options": {
            "A": "It encrypts all data stored in databases",
            "B": "It lets users log into apps using a trusted provider (like Google/GitHub) instead of creating a new account everywhere",
            "C": "It replaces HTTPS with a more secure protocol",
            "D": "It automatically generates strong passwords for every site",
        },
        "answer": "B",
        "explanation": (
            "OAuth2 solves the problem of password fatigue and too many "
            "accounts. Instead of creating a new username and password for "
            "every app, you can log in through a trusted authority (like "
            "Google or GitHub) that vouches for your identity."
        ),
    },
    {
        "question": "In the OAuth2 Authorization Code Flow, what is the 'authorization code'?",
        "options": {
            "A": "The user's GitHub password, forwarded to the app",
            "B": "A permanent key that grants unlimited API access",
            "C": "A short-lived, single-use code that the app exchanges for an access token",
            "D": "An encryption key used to secure the connection",
        },
        "answer": "C",
        "explanation": (
            "The authorization code is a temporary, single-use string that "
            "GitHub sends back to the app after the user approves. The app "
            "then exchanges it (server-to-server) for an access token. "
            "Think of it as a ticket stub you trade in for a wristband."
        ),
    },
    {
        "question": "Why does OAuth2 redirect the user to GitHub's site to log in?",
        "options": {
            "A": "Because GitHub's website loads faster than the app",
            "B": "So the app never sees the user's GitHub password -- only GitHub handles it",
            "C": "Because the user's browser cannot send POST requests",
            "D": "To make the login page look more professional",
        },
        "answer": "B",
        "explanation": (
            "The redirect is the key security feature of OAuth2. The user "
            "types their password on GitHub's own site, not on the third-party "
            "app. This means if the app gets hacked, no one's GitHub password "
            "is exposed. The app only receives a code, never the password."
        ),
    },
    {
        "question": "What is an 'access token' in OAuth2?",
        "options": {
            "A": "The user's username and password combined into one string",
            "B": "A credential the app uses to make API requests on behalf of the user",
            "C": "A secret code the user must type on every page",
            "D": "A cookie stored in the user's browser that contains their password",
        },
        "answer": "B",
        "explanation": (
            "An access token is what the app gets after exchanging the "
            "authorization code. It acts as proof that the user gave "
            "permission, and the app uses it to call the provider's API "
            "(e.g., to fetch the user's profile info). It never contains "
            "the user's actual password."
        ),
    },
]
