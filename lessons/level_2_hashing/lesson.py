"""Level 2 — Hashing & Secure Passwords.

Teaches why plaintext passwords are dangerous, what hashing is,
why salting matters, and why bcrypt beats SHA-256 for passwords.
"""

import hashlib
import os

from utils.display import (
    banner,
    section_header,
    story_text,
    code_block,
    code_output,
    info,
    success,
    error,
    warning,
    wait_for_enter,
)


def run_lesson():
    """Run the Level 2 interactive lesson."""

    # ── Story: The Stolen Guest List ──────────────────────────────
    print(section_header("STORY TIME: The Stolen Guest List"))
    print()
    print(story_text(
        "Remember our nightclub from Level 1?  The bouncer now keeps a\n"
        "guest list notebook behind the desk.  Every name is written next\n"
        "to the guest's secret password — in plain text.\n"
        "\n"
        "One night a thief sneaks backstage and photographs every page.\n"
        "Now the thief knows EVERY guest's password.  Game over."
    ))
    print()
    wait_for_enter()

    # ── Demo: Plaintext database ──────────────────────────────────
    print(section_header("THE PROBLEM: Plaintext Passwords"))
    print()
    print(info("Here is what the stolen guest list looks like:"))
    print()

    plaintext_db = {
        "alice": "password123",
        "bob": "qwerty",
        "charlie": "letmein",
    }

    code = (
        '# The "database" — passwords stored in plain text\n'
        'users = {\n'
        '    "alice":   "password123",\n'
        '    "bob":     "qwerty",\n'
        '    "charlie": "letmein",\n'
        '}\n'
        '\n'
        '# The thief just reads them all:\n'
        'for user, pw in users.items():\n'
        '    print(f"{user} -> {pw}")'
    )
    print(code_block(code))
    print()

    for user, pw in plaintext_db.items():
        print(code_output(f"{user} -> {pw}"))
    print()

    print(error(
        "Anyone who steals this database instantly knows every password."
    ))
    print()
    wait_for_enter()

    # ── Key Concept: What is Hashing? ─────────────────────────────
    print(section_header("KEY CONCEPT: What is Hashing?"))
    print()
    print(info(
        "A hash function is like an office paper shredder:\n"
        "    - You feed a document in  -->  shredded strips come out.\n"
        "    - You CANNOT un-shred the strips back into the document.\n"
        "    - Feed the SAME document again  -->  same strips every time."
    ))
    print()
    print(info("Three important properties of a hash:"))
    print("    1. ONE-WAY      — you cannot reverse it to get the original.")
    print("    2. CONSISTENT   — same input always produces the same output.")
    print("    3. FIXED SIZE   — output is always the same length, no matter")
    print("                      how long or short the input is.")
    print()
    wait_for_enter()

    # ── Demo: Hashing with SHA-256 ────────────────────────────────
    print(section_header("DEMO: Hashing with SHA-256"))
    print()

    demo_password = "password123"
    demo_hash = hashlib.sha256(demo_password.encode()).hexdigest()

    code = (
        'import hashlib\n'
        '\n'
        'password = "password123"\n'
        'hashed = hashlib.sha256(password.encode()).hexdigest()\n'
        'print(hashed)'
    )
    print(code_block(code))
    print()
    print(code_output(demo_hash))
    print()

    print(info("Hash the same password again — you get the exact same result:"))
    demo_hash_again = hashlib.sha256(demo_password.encode()).hexdigest()
    print(code_output(demo_hash_again))
    print()
    print(success("Same input = same hash.  Every single time."))
    print()
    wait_for_enter()

    # ── Demo: Secure database with hashed passwords ───────────────
    print(section_header("BETTER: Store Only the Hashes"))
    print()
    print(info("Instead of storing plaintext, store the HASH of each password:"))
    print()

    hashed_db = {}
    for user, pw in plaintext_db.items():
        hashed_db[user] = hashlib.sha256(pw.encode()).hexdigest()

    code = (
        '# Hash every password before storing\n'
        'import hashlib\n'
        '\n'
        'users = {}\n'
        'for name, pw in [("alice","password123"), ("bob","qwerty"), ("charlie","letmein")]:\n'
        '    users[name] = hashlib.sha256(pw.encode()).hexdigest()\n'
        '\n'
        '# Now the thief sees this:\n'
        'for user, h in users.items():\n'
        '    print(f"{user} -> {h}")'
    )
    print(code_block(code))
    print()

    for user, h in hashed_db.items():
        print(code_output(f"{user} -> {h}"))
    print()

    print(success("The thief sees gibberish — no way to reverse it!"))
    print()
    wait_for_enter()

    # ── Demo: Verifying a login ───────────────────────────────────
    print(section_header("DEMO: Verifying a Login"))
    print()
    print(info(
        "To check a login, hash the attempt and compare to the stored hash:"
    ))
    print()

    attempt = "password123"
    attempt_hash = hashlib.sha256(attempt.encode()).hexdigest()
    stored = hashed_db["alice"]

    code = (
        '# Alice tries to log in\n'
        'attempt = "password123"\n'
        'attempt_hash = hashlib.sha256(attempt.encode()).hexdigest()\n'
        'stored_hash  = users["alice"]\n'
        '\n'
        'if attempt_hash == stored_hash:\n'
        '    print("Login successful!")\n'
        'else:\n'
        '    print("Wrong password!")'
    )
    print(code_block(code))
    print()

    if attempt_hash == stored:
        print(code_output("Login successful!"))
    else:
        print(code_output("Wrong password!"))
    print()

    print(success("We never need to store the real password — just the hash."))
    print()
    wait_for_enter()

    # ── Key Concept: Salting ──────────────────────────────────────
    print(section_header("KEY CONCEPT: Salting"))
    print()
    print(info(
        "Problem: if two users pick the same password, they get the\n"
        "SAME hash.  An attacker can use precomputed tables (rainbow\n"
        "tables) to look up common hashes instantly."
    ))
    print()
    print(info(
        "Solution: add a random SALT to each password before hashing.\n"
        "Think of it as adding a random spice to each dish — even the\n"
        "same recipe tastes different every time."
    ))
    print()
    wait_for_enter()

    # ── Demo: Hashing with salt ───────────────────────────────────
    print(section_header("DEMO: Hashing with a Salt"))
    print()

    password = "password123"
    salt1 = os.urandom(16)
    salt2 = os.urandom(16)
    hash1 = hashlib.sha256(salt1 + password.encode()).hexdigest()
    hash2 = hashlib.sha256(salt2 + password.encode()).hexdigest()

    code = (
        'import os, hashlib\n'
        '\n'
        'password = "password123"\n'
        '\n'
        'salt1 = os.urandom(16)   # 16 random bytes\n'
        'salt2 = os.urandom(16)   # different 16 random bytes\n'
        '\n'
        'hash1 = hashlib.sha256(salt1 + password.encode()).hexdigest()\n'
        'hash2 = hashlib.sha256(salt2 + password.encode()).hexdigest()\n'
        '\n'
        'print(f"Salt 1 hash: {hash1}")\n'
        'print(f"Salt 2 hash: {hash2}")'
    )
    print(code_block(code))
    print()
    print(code_output(f"Salt 1 hash: {hash1}"))
    print(code_output(f"Salt 2 hash: {hash2}"))
    print()

    print(success(
        "Same password, DIFFERENT hashes!  Rainbow tables are useless now."
    ))
    print()
    wait_for_enter()

    # ── Key Concept: Why not SHA-256?  Use bcrypt. ────────────────
    print(section_header("KEY CONCEPT: Why Not SHA-256 for Passwords?"))
    print()
    print(warning(
        "SHA-256 is TOO FAST.  A modern GPU can compute billions of\n"
        "SHA-256 hashes per second.  An attacker can brute-force short\n"
        "passwords in seconds."
    ))
    print()
    print(info(
        "bcrypt is designed for passwords.  It is SLOW ON PURPOSE:\n"
        "    - It has a built-in 'work factor' that makes it harder.\n"
        "    - It automatically adds a salt for you.\n"
        "    - It takes ~100 ms per hash instead of nanoseconds."
    ))
    print()

    code = (
        '# Real-world password hashing with bcrypt\n'
        'import bcrypt\n'
        '\n'
        'password = b"password123"\n'
        '\n'
        '# Hash (salt is generated automatically)\n'
        'hashed = bcrypt.hashpw(password, bcrypt.gensalt())\n'
        'print(hashed)\n'
        '\n'
        '# Verify\n'
        'if bcrypt.checkpw(password, hashed):\n'
        '    print("Match!")'
    )
    print(code_block(code))
    print()
    print(info(
        "We won't run bcrypt live (it requires an extra install), but\n"
        "remember: for production apps, ALWAYS use bcrypt, scrypt, or\n"
        "argon2 — NEVER plain SHA-256."
    ))
    print()
    wait_for_enter()

    # ── Summary ───────────────────────────────────────────────────
    print(section_header("SUMMARY"))
    print()
    print(success("What you learned in Level 2:"))
    print()
    print("    1. NEVER store passwords in plain text.")
    print("    2. A hash is a one-way, consistent, fixed-size fingerprint.")
    print("    3. Salting adds randomness so identical passwords get")
    print("       different hashes (defeats rainbow tables).")
    print("    4. SHA-256 is too fast for passwords — use bcrypt or")
    print("       argon2, which are slow on purpose.")
    print("    5. To verify a login, hash the attempt and compare hashes.")
    print()
    print(success("Level 2 lesson complete!"))
    print()
    wait_for_enter()
