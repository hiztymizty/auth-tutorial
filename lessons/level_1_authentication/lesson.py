"""
Level 1: "Who Are You?" -- Intro to Authentication

Teaches: identity vs authentication, username/password, credentials, MFA.
Uses a nightclub bouncer analogy throughout.
"""

from utils.display import (
    banner, section_header, story_text, code_block, code_output,
    info, success, error, warning, wait_for_enter,
)


def run_lesson():
    """Run the full Level 1 lesson on authentication basics."""

    print(banner("Level 1: Who Are You?"))
    print()
    print(info("In this lesson you'll learn what authentication really means,"))
    print(info("why it matters, and how it works -- using a nightclub bouncer analogy."))
    print()
    wait_for_enter()

    # ── PART 1: Story — Bouncer with no ID check ───────────────────────
    print(section_header("PART 1: The Nightclub Bouncer"))
    print()
    print(story_text(
        "Imagine a nightclub with a guest list. The bouncer stands at the door\n"
        "   with a clipboard. When you walk up, he asks: \"What's your name?\"\n"
        "   You say \"Alice\" and he checks the list. Your name is there, so he\n"
        "   lets you in. Sounds secure, right?"
    ))
    print()
    print(story_text(
        "But wait -- anyone could walk up and SAY they're Alice!\n"
        "   The bouncer never asked for proof. He just trusted whoever\n"
        "   claimed to be on the list. That's a big problem."
    ))
    print()
    wait_for_enter()

    # ── PART 2: Code Demo — Identification only ────────────────────────
    print(section_header("PART 2: Identification Only (No Proof)"))
    print()
    print(info("Let's model the bouncer's broken system in Python:"))
    print()

    id_only_code = '''\
guest_list = ["alice", "bob", "charlie"]

name = "alice"
if name in guest_list:
    print(f"Welcome, {name}! Come on in.")
else:
    print("Sorry, you're not on the list.")'''

    print(code_block(id_only_code))
    print()

    # Run the code live
    guest_list = ["alice", "bob", "charlie"]
    name = "alice"
    if name in guest_list:
        print(code_output(f"Welcome, {name}! Come on in."))
    else:
        print(code_output("Sorry, you're not on the list."))

    print()
    print(warning(
        "Problem: An impersonator just says \"alice\" and gets in!\n"
        "  There's no password, no ID check -- nothing."
    ))
    print()
    wait_for_enter()

    # ── PART 3: Identification vs Authentication ───────────────────────
    print(section_header("PART 3: Identification vs Authentication"))
    print()
    print(info("IDENTIFICATION = claiming who you are."))
    print(info('  "I\'m Alice." (Anyone can say that!)'))
    print()
    print(info("AUTHENTICATION = proving who you are."))
    print(info('  "I\'m Alice, and here\'s my password to prove it."'))
    print()
    print(story_text(
        "Back at the nightclub, the bouncer gets smarter. Now every guest\n"
        "   on the list has a secret password. When you say \"I'm Alice,\"\n"
        "   the bouncer replies: \"What's the password?\" Only the real Alice\n"
        "   knows the answer."
    ))
    print()
    print(success("Identification + Proof = Authentication"))
    print()
    wait_for_enter()

    # ── PART 4: Code Demo — Authentication with passwords ──────────────
    print(section_header("PART 4: Authentication with Passwords"))
    print()
    print(info("Now our bouncer requires a password:"))
    print()

    auth_code = '''\
users = {
    "alice": "s3cretA",
    "bob": "p@ssB0b",
    "charlie": "charli3!",
}

username = "alice"
password = "s3cretA"

if username in users and users[username] == password:
    print(f"Welcome, {username}! You're authenticated.")
else:
    print("Access denied.")'''

    print(code_block(auth_code))
    print()

    # Run the code live
    users = {
        "alice": "s3cretA",
        "bob": "p@ssB0b",
        "charlie": "charli3!",
    }
    username = "alice"
    password = "s3cretA"
    if username in users and users[username] == password:
        print(code_output(f"Welcome, {username}! You're authenticated."))
    else:
        print(code_output("Access denied."))

    print()
    print(success("Now only someone who knows Alice's password can get in!"))
    print()
    wait_for_enter()

    # ── PART 5: What is a credential? ──────────────────────────────────
    print(section_header("PART 5: What Is a Credential?"))
    print()
    print(info(
        "A credential is anything used to prove your identity.\n"
        "  There are three main types:"
    ))
    print()
    print(info("  1. Something you KNOW   -- password, PIN, security question"))
    print(info("  2. Something you HAVE   -- phone, security key, badge"))
    print(info("  3. Something you ARE    -- fingerprint, face scan, voice"))
    print()
    print(story_text(
        "Think of it this way: the bouncer might ask for a password\n"
        "   (something you know), check your VIP card (something you have),\n"
        "   or scan your face (something you are)."
    ))
    print()
    print(info(
        "MFA (Multi-Factor Authentication) means using TWO or more\n"
        "  of these types together. For example:"
    ))
    print()
    print(info("  Password (know) + Phone code (have) = MFA"))
    print()
    print(success("MFA is much harder to break -- an attacker needs BOTH factors."))
    print()
    wait_for_enter()

    # ── PART 6: Impersonation attempt & security tip ───────────────────
    print(section_header("PART 6: When Authentication Fails"))
    print()
    print(story_text(
        "A stranger walks up to the nightclub and says \"I'm Alice.\"\n"
        "   The bouncer asks for the password. The stranger guesses:\n"
        "   \"password123\". Wrong! The bouncer turns them away."
    ))
    print()
    print(info("Let's see what happens in code:"))
    print()

    fail_code = '''\
users = {
    "alice": "s3cretA",
    "bob": "p@ssB0b",
}

username = "alice"
password = "password123"   # wrong password!

if username in users and users[username] == password:
    print("Welcome!")
else:
    print("Invalid username or password.")'''

    print(code_block(fail_code))
    print()

    # Run the code live
    users_fail = {
        "alice": "s3cretA",
        "bob": "p@ssB0b",
    }
    username_fail = "alice"
    password_fail = "password123"
    if username_fail in users_fail and users_fail[username_fail] == password_fail:
        print(code_output("Welcome!"))
    else:
        print(code_output("Invalid username or password."))

    print()
    print(warning(
        "SECURITY TIP: The error message says \"Invalid username or password.\"\n"
        "  It does NOT say which part was wrong! This is intentional."
    ))
    print()
    print(info(
        "If you said \"Wrong password\" an attacker would know the username\n"
        "  is valid. If you said \"User not found\" they'd know to try a\n"
        "  different name. Always keep the message vague!"
    ))
    print()
    wait_for_enter()

    # ── Summary ────────────────────────────────────────────────────────
    print(section_header("SUMMARY"))
    print()
    print(success("Key takeaways from Level 1:"))
    print()
    print(info("  1. Identification = claiming who you are (just a name)"))
    print(info("  2. Authentication = proving who you are (name + proof)"))
    print(info("  3. Credentials come in 3 types: know, have, are"))
    print(info("  4. MFA uses 2+ credential types for stronger security"))
    print(info("  5. Never reveal which part of login failed (username vs password)"))
    print()
    print(success("You're ready for the exercise and quiz!"))
    print()
