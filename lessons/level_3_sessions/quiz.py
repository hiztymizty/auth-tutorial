"""
Level 3 Quiz: Sessions & Tokens

4 multiple-choice questions covering session tokens, expiration,
stolen tokens, and the secrets module.
"""

QUESTIONS = [
    {
        "question": "Why use a session token instead of sending the password with every request?",
        "options": {
            "A": "Tokens are shorter than passwords",
            "B": "Tokens are temporary and limit exposure if stolen",
            "C": "Tokens are easier for users to remember",
            "D": "Tokens don't need to be sent over the network",
        },
        "answer": "B",
        "explanation":
            "Tokens are temporary stand-ins for your credentials. If a token "
            "is stolen, it expires soon and can be revoked. A stolen password, "
            "on the other hand, works until the user changes it.",
    },
    {
        "question": "What happens when a session token expires?",
        "options": {
            "A": "The user's account is permanently locked",
            "B": "The token automatically renews itself",
            "C": "The server rejects the token and the user must log in again",
            "D": "The token starts working for a different user",
        },
        "answer": "C",
        "explanation":
            "An expired token is no longer valid. The server checks the "
            "expiration time, sees it has passed, and refuses the request. "
            "The user simply needs to log in again to get a fresh token.",
    },
    {
        "question": "If an attacker steals a valid session token, what can they do?",
        "options": {
            "A": "Nothing -- tokens only work for the original user's IP address",
            "B": "Impersonate the user until the token expires or is revoked",
            "C": "See the user's password stored inside the token",
            "D": "Permanently take over the account",
        },
        "answer": "B",
        "explanation":
            "A stolen token lets the attacker act as that user for as long as "
            "the token is valid. That's why expiration and the ability to "
            "revoke tokens (logout) are so important -- they limit the window "
            "of damage.",
    },
    {
        "question": "Which Python module should you use to generate secure random tokens?",
        "options": {
            "A": "random",
            "B": "hashlib",
            "C": "secrets",
            "D": "os",
        },
        "answer": "C",
        "explanation":
            "The `secrets` module is designed for generating cryptographically "
            "strong random values suitable for tokens, passwords, and other "
            "security-sensitive data. The `random` module is NOT secure -- it "
            "uses a predictable algorithm meant for games and simulations.",
    },
]
