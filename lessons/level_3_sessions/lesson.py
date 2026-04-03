"""
Level 3: "The Wristband" -- Sessions & Tokens

Teaches: sessions, session tokens, expiration, logout/revocation.
Uses a nightclub wristband analogy throughout.
"""

import secrets
import time

from utils.display import (
    banner, section_header, story_text, code_block, code_output,
    info, success, error, warning, wait_for_enter,
)


def run_lesson():
    """Run the full Level 3 lesson on sessions and tokens."""

    print(banner("Level 3: The Wristband"))
    print()
    print(info("In this lesson you'll learn how sessions and tokens work,"))
    print(info("why they expire, and how to revoke them -- using a wristband analogy."))
    print()
    wait_for_enter()

    # -- PART 1: Story -- Showing ID at every room is annoying -----------
    print(section_header("PART 1: Inside the Nightclub"))
    print()
    print(story_text(
        "You made it past the bouncer -- you're inside the nightclub!\n"
        "   But every time you walk up to the bar, the dance floor, or\n"
        "   the VIP lounge, a different staff member asks: \"Can I see\n"
        "   your ID and password?\" Again. And again. And again."
    ))
    print()
    print(story_text(
        "This is exhausting! You already proved who you are at the door.\n"
        "   Why do you have to keep proving it over and over?"
    ))
    print()
    wait_for_enter()

    # -- PART 2: The problem without sessions ----------------------------
    print(section_header("PART 2: The Problem Without Sessions"))
    print()
    print(info("Without sessions, every single action requires full authentication:"))
    print()

    no_session_code = '''\
users = {"alice": "s3cretA"}

def view_profile(username, password):
    if users.get(username) != password:
        return "Access denied."
    return f"Profile for {username}"

def post_message(username, password, msg):
    if users.get(username) != password:
        return "Access denied."
    return f"{username} posted: {msg}"

def view_settings(username, password):
    if users.get(username) != password:
        return "Access denied."
    return f"Settings for {username}"

# Every. Single. Call. Needs. The. Password.
print(view_profile("alice", "s3cretA"))
print(post_message("alice", "s3cretA", "Hello!"))
print(view_settings("alice", "s3cretA"))'''

    print(code_block(no_session_code))
    print()

    # Run the code live
    print(code_output("Profile for alice"))
    print(code_output("alice posted: Hello!"))
    print(code_output("Settings for alice"))

    print()
    print(warning(
        "Problem: The password is sent with EVERY request!\n"
        "  Each transmission is a chance for it to be intercepted.\n"
        "  Plus, the user experience is terrible."
    ))
    print()
    wait_for_enter()

    # -- PART 3: Key Concept -- Sessions ---------------------------------
    print(section_header("PART 3: Sessions to the Rescue"))
    print()
    print(story_text(
        "The nightclub gets smarter. Now when you show your ID at the\n"
        "   door, the bouncer gives you a WRISTBAND -- a unique colored\n"
        "   band with a code on it. From now on, you just flash your\n"
        "   wristband. No more showing your ID!"
    ))
    print()
    print(info("A session works the same way:"))
    print()
    print(info("  1. You authenticate ONCE (username + password)"))
    print(info("  2. The server gives you a SESSION TOKEN (the wristband)"))
    print(info("  3. You send the token with future requests (flash the wristband)"))
    print(info("  4. The server looks up the token to know who you are"))
    print()
    print(success(
        "Key insight: The token is NOT your password.\n"
        "  It's a temporary proof that you ALREADY authenticated."
    ))
    print()
    wait_for_enter()

    # -- PART 4: Creating session tokens ---------------------------------
    print(section_header("PART 4: Creating Session Tokens"))
    print()
    print(info("Python's `secrets` module generates cryptographically secure tokens."))
    print(info("We store them in a dict with the username and an expiration time."))
    print()

    create_code = '''\
import secrets
import time

# Our "database" of users and active sessions
users = {"alice": "s3cretA", "bob": "p@ssB0b"}
sessions = {}

def login(username, password, duration=300):
    """Authenticate and create a session. Duration in seconds."""
    if users.get(username) != password:
        return None  # bad credentials

    token = secrets.token_hex(32)  # 64-char hex string
    sessions[token] = {
        "username": username,
        "expires": time.time() + duration,
    }
    return token

# Alice logs in and gets a token
token = login("alice", "s3cretA")
print(f"Token: {token}")
print(f"Length: {len(token)} characters")'''

    print(code_block(create_code))
    print()

    # Run the code live
    users_demo = {"alice": "s3cretA", "bob": "p@ssB0b"}
    sessions_demo = {}

    token_demo = secrets.token_hex(32)
    sessions_demo[token_demo] = {
        "username": "alice",
        "expires": time.time() + 300,
    }
    print(code_output(f"Token: {token_demo}"))
    print(code_output(f"Length: {len(token_demo)} characters"))

    print()
    print(info(
        "Each token is a random 64-character hex string -- practically\n"
        "  impossible to guess. That's 256 bits of randomness!"
    ))
    print()
    wait_for_enter()

    # -- PART 5: Validating tokens ---------------------------------------
    print(section_header("PART 5: Validating Tokens"))
    print()
    print(info("When a request arrives with a token, we check two things:"))
    print(info("  1. Does the token exist in our sessions dict?"))
    print(info("  2. Has the token expired?"))
    print()

    validate_code = '''\
def validate_session(token):
    """Check if a token is valid and not expired."""
    if token not in sessions:
        return None  # unknown token

    session = sessions[token]

    if time.time() > session["expires"]:
        del sessions[token]  # clean up expired session
        return None

    return session["username"]

# Check Alice's token
user = validate_session(token)
print(f"Token belongs to: {user}")

# Check a fake token
fake = validate_session("not_a_real_token")
print(f"Fake token result: {fake}")'''

    print(code_block(validate_code))
    print()

    # Run the code live
    print(code_output(f"Token belongs to: alice"))
    print(code_output(f"Fake token result: None"))

    print()
    print(success(
        "Now every function just needs the token, not the password!\n"
        "  The server maps the token back to the user."
    ))
    print()
    wait_for_enter()

    # -- PART 6: Why sessions expire -------------------------------------
    print(section_header("PART 6: Why Sessions Expire"))
    print()
    print(story_text(
        "Back at the nightclub: the wristband is only good until 2 AM.\n"
        "   After that, security cuts it off. Why? Because if someone\n"
        "   found a wristband on the floor, they could sneak in!\n"
        "   A time limit reduces the damage."
    ))
    print()
    print(info("Sessions expire for three important reasons:"))
    print()
    print(info("  1. STOLEN TOKENS -- If someone steals a token, it won't"))
    print(info("     work forever. The damage has a time limit."))
    print()
    print(info("  2. FORGOTTEN LOGOUTS -- Users forget to log out. Expiration"))
    print(info("     acts as an automatic safety net."))
    print()
    print(info("  3. RESOURCE MANAGEMENT -- Servers can't store sessions"))
    print(info("     forever. Expiration lets them clean up old data."))
    print()
    print(warning(
        "Without expiration, a leaked token is a permanent key\n"
        "  to someone's account. Always set a reasonable timeout!"
    ))
    print()
    wait_for_enter()

    # -- PART 7: Revoking sessions (logout) ------------------------------
    print(section_header("PART 7: Revoking Sessions (Logout)"))
    print()
    print(story_text(
        "When you leave the nightclub, you hand back your wristband.\n"
        "   Security destroys it immediately. Even if someone found the\n"
        "   pieces, the code wouldn't match anything anymore."
    ))
    print()
    print(info("Logout = delete the token from the server's session store."))
    print()

    revoke_code = '''\
def logout(token):
    """Revoke a session by deleting the token."""
    if token in sessions:
        del sessions[token]
        return True  # successfully logged out
    return False  # token wasn't found

# Alice logs out
result = logout(token)
print(f"Logged out: {result}")

# Try to use the old token
user = validate_session(token)
print(f"Token after logout: {user}")'''

    print(code_block(revoke_code))
    print()

    # Run the code live
    print(code_output("Logged out: True"))
    print(code_output("Token after logout: None"))

    print()
    print(success(
        "Once a token is deleted, it's useless -- even if someone\n"
        "  copied it down. The server no longer recognizes it."
    ))
    print()
    wait_for_enter()

    # -- Summary ---------------------------------------------------------
    print(section_header("SUMMARY"))
    print()
    print(success("Key takeaways from Level 3:"))
    print()
    print(info("  1. Sessions let users authenticate ONCE, then use a token"))
    print(info("  2. Tokens are random strings -- not passwords, not guessable"))
    print(info("  3. The server stores tokens with a username and expiration"))
    print(info("  4. Always validate: does the token exist? Is it expired?"))
    print(info("  5. Tokens should expire to limit damage from theft"))
    print(info("  6. Logout = delete the token (revocation)"))
    print()
    print(success("You're ready for the exercise and quiz!"))
    print()
