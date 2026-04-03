"""Level 4 Quiz — Authorization & Roles."""

QUESTIONS = [
    {
        "question": "What is the main difference between authentication and authorization?",
        "options": {
            "A": "Authentication encrypts data; authorization decrypts it",
            "B": "Authentication verifies WHO you are; authorization decides WHAT you can do",
            "C": "They are two words for the same thing",
            "D": "Authorization must happen before authentication",
        },
        "answer": "B",
        "explanation": (
            "Authentication (AuthN) verifies identity — like the bouncer checking "
            "your ID. Authorization (AuthZ) decides what actions or resources you "
            "are allowed to access — like the wristband color controlling which "
            "rooms you can enter."
        ),
    },
    {
        "question": "Can you be authorized without first being authenticated?",
        "options": {
            "A": "Yes, authorization works independently",
            "B": "No, you must prove WHO you are before the system decides WHAT you can do",
            "C": "Only if you are an admin",
            "D": "Only on weekends",
        },
        "answer": "B",
        "explanation": (
            "Authorization depends on knowing the user's identity. You can't "
            "assign a wristband to someone who hasn't shown their ID at the door. "
            "Authentication always comes first."
        ),
    },
    {
        "question": "What does the 'Principle of Least Privilege' mean?",
        "options": {
            "A": "Give every user admin access so they can do their job easily",
            "B": "Only create accounts for privileged users",
            "C": "Give each user the minimum level of access they need — nothing more",
            "D": "Remove all permissions from every user by default forever",
        },
        "answer": "C",
        "explanation": (
            "Least privilege means granting only the permissions required for a "
            "user to do their job. If a guest only needs the dance floor, don't "
            "give them VIP access. This limits the damage if an account is compromised."
        ),
    },
    {
        "question": "What is a 'role' in a role-based access control system?",
        "options": {
            "A": "A secret password that grants extra access",
            "B": "A named group of permissions assigned to users (e.g., admin, editor, viewer)",
            "C": "A type of encryption algorithm",
            "D": "A log of every action a user takes",
        },
        "answer": "B",
        "explanation": (
            "A role is a named category (like 'guest', 'VIP', or 'staff') that "
            "bundles together a set of permissions. Instead of assigning permissions "
            "to each user individually, you assign a role and the role carries the "
            "permissions."
        ),
    },
]
