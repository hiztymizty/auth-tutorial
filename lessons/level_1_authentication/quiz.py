"""
Level 1 Quiz: Authentication Basics

5 multiple-choice questions covering identification vs authentication,
credentials, error messages, MFA, and the nightclub bouncer analogy.
"""

QUESTIONS = [
    {
        "question": "What is the difference between identification and authentication?",
        "options": {
            "A": "They mean the same thing",
            "B": "Identification is claiming who you are; authentication is proving it",
            "C": "Authentication is claiming who you are; identification is proving it",
            "D": "Identification requires a password; authentication does not",
        },
        "answer": "B",
        "explanation": (
            "Identification is simply stating your identity (e.g. 'I am Alice'). "
            "Authentication is providing proof that you really are who you claim "
            "to be (e.g. entering a password)."
        ),
    },
    {
        "question": "Which of the following is a credential?",
        "options": {
            "A": "Your username",
            "B": "Your email address",
            "C": "A password, fingerprint, or security key",
            "D": "The name of the website you are logging into",
        },
        "answer": "C",
        "explanation": (
            "Credentials are proof of identity. They fall into three categories: "
            "something you know (password), something you have (security key), "
            "or something you are (fingerprint)."
        ),
    },
    {
        "question": "Why should a login error message say 'Invalid username or password' instead of 'Wrong password'?",
        "options": {
            "A": "It looks more professional",
            "B": "It saves space on screen",
            "C": "So attackers can't tell which part (username or password) was wrong",
            "D": "It is required by law in all countries",
        },
        "answer": "C",
        "explanation": (
            "Vague error messages prevent attackers from learning whether a "
            "username exists. If you say 'Wrong password', the attacker now knows "
            "the username is valid and can focus on guessing the password."
        ),
    },
    {
        "question": "What does MFA (Multi-Factor Authentication) mean?",
        "options": {
            "A": "Using a very long password",
            "B": "Logging in from multiple devices",
            "C": "Using two or more different types of credentials together",
            "D": "Changing your password every month",
        },
        "answer": "C",
        "explanation": (
            "MFA requires two or more credential types -- for example, a password "
            "(something you know) plus a code from your phone (something you have). "
            "This makes it much harder for attackers to break in."
        ),
    },
    {
        "question": "In the nightclub bouncer analogy, what was wrong with only checking the guest list (no password)?",
        "options": {
            "A": "The list was too short",
            "B": "Anyone could claim to be a name on the list without proof",
            "C": "The bouncer was too slow",
            "D": "Guest lists are illegal",
        },
        "answer": "B",
        "explanation": (
            "Without requiring proof (a password), the bouncer was only doing "
            "identification -- accepting a claim at face value. Any impersonator "
            "could say a name on the list and walk right in."
        ),
    },
]
