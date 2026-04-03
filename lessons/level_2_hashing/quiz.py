"""Level 2 Quiz — Hashing & Secure Passwords.

Five multiple-choice questions covering one-way hashing, salting,
why SHA-256 is not suitable for passwords, verification without
storing passwords, and rainbow table attacks.
"""

QUESTIONS = [
    {
        "question": "What does it mean that a hash function is 'one-way'?",
        "options": {
            "A": "It only works on strings, not numbers.",
            "B": "You can convert the hash back to the original input.",
            "C": "You cannot reverse the hash to recover the original input.",
            "D": "It can only be used once per program.",
        },
        "answer": "C",
        "explanation": (
            "A one-way function means you can go from input to hash, but "
            "there is no practical way to go from hash back to input.  "
            "That is why we can store hashes safely — even if someone "
            "steals the hash, they cannot recover the password."
        ),
    },
    {
        "question": "What is a 'salt' in the context of password hashing?",
        "options": {
            "A": "A secret encryption key shared between client and server.",
            "B": "Random data added to the password before hashing so identical "
                 "passwords produce different hashes.",
            "C": "A second password the user must enter.",
            "D": "A way to make the hash shorter.",
        },
        "answer": "B",
        "explanation": (
            "A salt is random data (e.g., 16 bytes from os.urandom) that is "
            "mixed with the password before hashing.  Because every user gets "
            "a different salt, two users with the same password end up with "
            "completely different hashes."
        ),
    },
    {
        "question": "Why is SHA-256 NOT recommended for hashing passwords?",
        "options": {
            "A": "It produces hashes that are too long to store.",
            "B": "It is too slow for modern computers.",
            "C": "It is too fast — attackers can try billions of guesses per second.",
            "D": "It does not work with Python.",
        },
        "answer": "C",
        "explanation": (
            "SHA-256 was designed for speed, which is great for checking file "
            "integrity but terrible for passwords.  A fast hash lets attackers "
            "brute-force passwords quickly.  Purpose-built algorithms like "
            "bcrypt, scrypt, and argon2 are intentionally slow to resist this."
        ),
    },
    {
        "question": (
            "How can a server verify a user's password without ever "
            "storing the actual password?"
        ),
        "options": {
            "A": "It emails the password to the user to confirm.",
            "B": "It hashes the login attempt and compares the hash to the "
                 "stored hash.",
            "C": "It stores the password in an encrypted cookie.",
            "D": "It asks the user to type the password twice.",
        },
        "answer": "B",
        "explanation": (
            "The server stores only the hash of the password.  When the user "
            "logs in, the server hashes the attempted password with the same "
            "algorithm (and salt) and checks whether the result matches the "
            "stored hash.  The actual password is never stored anywhere."
        ),
    },
    {
        "question": (
            "What is a 'rainbow table' attack, and what defeats it?"
        ),
        "options": {
            "A": "A brute-force attack stopped by rate limiting.",
            "B": "A precomputed table of common password-to-hash mappings, "
                 "defeated by salting.",
            "C": "A phishing attack that tricks users into revealing passwords.",
            "D": "A hardware attack on the server's CPU.",
        },
        "answer": "B",
        "explanation": (
            "A rainbow table is a huge lookup table mapping common passwords "
            "to their hashes.  Without a salt, an attacker can just look up "
            "a stolen hash.  Adding a unique salt to each password makes "
            "precomputed tables useless because every salt changes the hash."
        ),
    },
]
