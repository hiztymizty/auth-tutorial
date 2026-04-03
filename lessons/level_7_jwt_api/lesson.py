"""Level 7 — JWT Tokens & API Authentication.

Teaches: JSON Web Tokens (header.payload.signature), how JWTs differ
from sessions, API keys, and protecting API endpoints with tokens.

Analogy: Sealed letter (JWT) vs wristband (session). JWTs carry
their own proof. API keys are like employee badges.

This is the FINAL level of the Auth Tutor course.
"""

import jwt
import json
import base64
import time

from utils.display import (
    banner, section_header, story_text, code_block, code_output,
    info, success, error, warning, wait_for_enter,
)


def run_lesson():
    """Run the Level 7 lesson on JWT tokens and API authentication."""

    print(banner("Level 7: The Sealed Letter"))
    print()
    print(info("In this lesson you'll learn about JSON Web Tokens (JWTs),"))
    print(info("how they differ from sessions, and how APIs use tokens for auth."))
    print()
    wait_for_enter()

    # ── Story ────────────────────────────────────────────────────────
    print(section_header("STORY: The Sealed Letter vs The Wristband"))
    print()
    print(story_text(
        "Remember the nightclub wristband from Level 3? The bouncer gives\n"
        "you a wristband, and the club keeps a list of valid wristbands.\n"
        "Every time you enter a room, the staff checks the list. That's a\n"
        "SESSION -- the server stores the state.\n\n"
        "Now imagine a different system: the King writes you a SEALED LETTER\n"
        "that says 'Bearer: Alice, Role: VIP, Expires: midnight'. The King\n"
        "stamps it with his royal seal (signature). Anyone can READ the\n"
        "letter, but nobody can FORGE the seal.\n\n"
        "When you show the letter at any castle gate, the guard doesn't need\n"
        "to call back to the King. He just checks the seal is genuine and\n"
        "the letter hasn't expired. That sealed letter is a JWT.\n\n"
        "And then there are EMPLOYEE BADGES -- a permanent card that says\n"
        "'This is the delivery service'. It doesn't expire often and it\n"
        "identifies a SYSTEM, not a person. That's an API KEY."
    ))
    print()
    wait_for_enter()

    # ── Key Concept: What is a JWT? ──────────────────────────────────
    print(section_header("KEY CONCEPT: What is a JWT?"))
    print()
    print(info(
        "A JWT (JSON Web Token) has THREE parts, separated by dots:\n\n"
        "  header.payload.signature\n\n"
        "  HEADER:    Algorithm used & token type (e.g., HS256, JWT)\n"
        "  PAYLOAD:   The actual data (claims) -- who you are, when it expires\n"
        "  SIGNATURE: Proof that the token hasn't been tampered with\n\n"
        "Each part is Base64-encoded, so you can READ a JWT (it's not\n"
        "  encrypted!), but you can't CHANGE it without breaking the signature."
    ))
    print()
    print(info(
        "Think of it like this:\n"
        "  - The HEADER is the envelope type\n"
        "  - The PAYLOAD is the letter inside\n"
        "  - The SIGNATURE is the royal wax seal"
    ))
    print()
    wait_for_enter()

    # ── Code Demo 1: Create and decode a JWT ─────────────────────────
    print(section_header("CODE DEMO: Creating & Decoding a JWT"))
    print()
    print(info("Let's create a JWT using PyJWT, then peek inside it."))
    print()
    print(code_block(
        'import jwt\n'
        'import time\n'
        '\n'
        'SECRET_KEY = "my-secret-key"\n'
        '\n'
        '# Create a JWT\n'
        'payload = {\n'
        '    "sub": "alice",            # subject -- who this token is for\n'
        '    "role": "admin",           # custom claim\n'
        '    "exp": int(time.time()) + 3600  # expires in 1 hour\n'
        '}\n'
        '\n'
        'token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")\n'
        'print("Token:", token)\n'
        '\n'
        '# Decode the JWT (verifies signature automatically)\n'
        'decoded = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])\n'
        'print("Decoded:", decoded)'
    ))
    print()

    # Actually run the demo
    SECRET_KEY = "my-secret-key"
    payload = {
        "sub": "alice",
        "role": "admin",
        "exp": int(time.time()) + 3600,
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
    decoded = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])

    print(code_output(f"Token: {token}"))
    print()
    print(info("Notice the token has THREE parts separated by dots:"))
    parts = token.split(".")
    print(code_output(f"Header:    {parts[0][:40]}..."))
    print(code_output(f"Payload:   {parts[1][:40]}..."))
    print(code_output(f"Signature: {parts[2][:40]}..."))
    print()
    print(code_output(f"Decoded: {decoded}"))
    print()

    # Show what's inside the base64 parts
    print(info("Let's manually decode the header and payload (just Base64):"))
    # Add padding for base64
    header_b64 = parts[0] + "=" * (4 - len(parts[0]) % 4)
    payload_b64 = parts[1] + "=" * (4 - len(parts[1]) % 4)
    header_json = json.loads(base64.urlsafe_b64decode(header_b64))
    payload_json = json.loads(base64.urlsafe_b64decode(payload_b64))
    print(code_output(f"Header contents:  {header_json}"))
    print(code_output(f"Payload contents: {payload_json}"))
    print()
    print(warning(
        "JWTs are NOT encrypted! Anyone can read the payload.\n"
        "  The signature only proves the data hasn't been tampered with."
    ))
    print()
    wait_for_enter()

    # ── Code Demo 2: Tamper detection ────────────────────────────────
    print(section_header("CODE DEMO: Tamper Detection"))
    print()
    print(info(
        "What happens if someone tries to modify the payload?\n"
        "  The signature won't match, and verification will fail."
    ))
    print()
    print(code_block(
        '# Try to decode with the WRONG secret key\n'
        'try:\n'
        '    jwt.decode(token, "wrong-key", algorithms=["HS256"])\n'
        '    print("Decoded successfully")\n'
        'except jwt.InvalidSignatureError:\n'
        '    print("REJECTED! Signature is invalid.")\n'
        '\n'
        '# Manually tamper with the payload\n'
        'parts = token.split(".")\n'
        'fake_payload = base64.urlsafe_b64encode(\n'
        '    json.dumps({"sub": "eve", "role": "admin"}).encode()\n'
        ').decode().rstrip("=")\n'
        'tampered = f"{parts[0]}.{fake_payload}.{parts[2]}"\n'
        '\n'
        'try:\n'
        '    jwt.decode(tampered, SECRET_KEY, algorithms=["HS256"])\n'
        '    print("Decoded successfully")\n'
        'except jwt.InvalidSignatureError:\n'
        '    print("REJECTED! Token was tampered with.")'
    ))
    print()

    # Wrong key
    try:
        jwt.decode(token, "wrong-key", algorithms=["HS256"])
        print(code_output("Decoded successfully"))
    except jwt.InvalidSignatureError:
        print(code_output("REJECTED! Signature is invalid."))

    # Tampered payload
    fake_payload = base64.urlsafe_b64encode(
        json.dumps({"sub": "eve", "role": "admin"}).encode()
    ).decode().rstrip("=")
    tampered = f"{parts[0]}.{fake_payload}.{parts[2]}"
    try:
        jwt.decode(tampered, SECRET_KEY, algorithms=["HS256"])
        print(code_output("Decoded successfully"))
    except (jwt.InvalidSignatureError, jwt.DecodeError):
        print(code_output("REJECTED! Token was tampered with."))

    print()
    print(success(
        "The signature catches any tampering -- just like breaking\n"
        "  the King's wax seal would reveal someone opened the letter."
    ))
    print()
    wait_for_enter()

    # ── Key Concept: Sessions vs JWTs ────────────────────────────────
    print(section_header("KEY CONCEPT: Sessions vs JWTs"))
    print()
    print(info(
        "SESSIONS (wristband model):\n"
        "  - Server stores session data (who you are, when it expires)\n"
        "  - Client gets a session ID (the wristband number)\n"
        "  - Every request: server looks up the ID in its database\n"
        "  - Server can instantly revoke a session by deleting it\n"
        "  - Requires server-side storage (memory, database, etc.)\n"
    ))
    print(info(
        "JWTs (sealed letter model):\n"
        "  - Token carries ALL the data (self-contained)\n"
        "  - Server only needs the secret key to verify\n"
        "  - No database lookup needed -- great for scaling\n"
        "  - Hard to revoke before expiration (letter is already sent)\n"
        "  - Stateless: any server with the key can verify the token"
    ))
    print()
    print(info(
        "When to use which?\n"
        "  - Sessions: traditional web apps, need instant revocation\n"
        "  - JWTs: APIs, microservices, mobile apps, need scalability"
    ))
    print()
    wait_for_enter()

    # ── Key Concept: API Keys ────────────────────────────────────────
    print(section_header("KEY CONCEPT: API Keys"))
    print()
    print(info(
        "An API key is like an EMPLOYEE BADGE for a system or service.\n\n"
        "  - Long-lived (doesn't expire often)\n"
        "  - Identifies a SYSTEM or APPLICATION, not a person\n"
        "  - Usually sent in a header: 'Authorization: ApiKey abc123'\n"
        "  - Simple but less secure -- if leaked, hard to limit damage\n\n"
        "  Examples:\n"
        "  - Google Maps API key: identifies YOUR app to Google\n"
        "  - Stripe API key: lets your server charge credit cards\n"
        "  - OpenAI API key: lets your code call the AI models"
    ))
    print()
    print(info(
        "API Key vs JWT:\n"
        "  - API key = simple identity badge, no claims or expiration built in\n"
        "  - JWT = self-contained letter with claims, expiration, and signature"
    ))
    print()
    wait_for_enter()

    # ── Code Demo 3: Simple protected API ────────────────────────────
    print(section_header("CODE DEMO: Protected API with JWT"))
    print()
    print(info("Let's build a simple API simulation using plain functions."))
    print()
    print(code_block(
        'USERS_DB = {\n'
        '    "alice": "password123",\n'
        '    "bob": "secret456",\n'
        '}\n'
        '\n'
        'def api_login(username, password):\n'
        '    """Verify credentials and return a JWT."""\n'
        '    if USERS_DB.get(username) == password:\n'
        '        token = jwt.encode(\n'
        '            {"sub": username, "exp": int(time.time()) + 3600},\n'
        '            SECRET_KEY, algorithm="HS256"\n'
        '        )\n'
        '        return {"status": "ok", "token": token}\n'
        '    return {"status": "error", "message": "Invalid credentials"}\n'
        '\n'
        'def api_protected(token):\n'
        '    """Access a protected resource using a JWT."""\n'
        '    try:\n'
        '        decoded = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])\n'
        '        return {"status": "ok", "message": f"Welcome, {decoded[\'sub\']}!"}\n'
        '    except jwt.ExpiredSignatureError:\n'
        '        return {"status": "error", "message": "Token expired"}\n'
        '    except jwt.InvalidTokenError:\n'
        '        return {"status": "error", "message": "Invalid token"}\n'
        '\n'
        '# Login and get a token\n'
        'result = api_login("alice", "password123")\n'
        'print(result)\n'
        '\n'
        '# Use the token to access protected resource\n'
        'print(api_protected(result["token"]))\n'
        '\n'
        '# Try with a fake token\n'
        'print(api_protected("fake.token.here"))'
    ))
    print()

    # Actually run it
    USERS_DB = {
        "alice": "password123",
        "bob": "secret456",
    }

    def api_login(username, password):
        if USERS_DB.get(username) == password:
            api_token = jwt.encode(
                {"sub": username, "exp": int(time.time()) + 3600},
                SECRET_KEY, algorithm="HS256"
            )
            return {"status": "ok", "token": api_token}
        return {"status": "error", "message": "Invalid credentials"}

    def api_protected(api_token):
        try:
            decoded_tok = jwt.decode(api_token, SECRET_KEY, algorithms=["HS256"])
            return {"status": "ok", "message": f"Welcome, {decoded_tok['sub']}!"}
        except jwt.ExpiredSignatureError:
            return {"status": "error", "message": "Token expired"}
        except jwt.InvalidTokenError:
            return {"status": "error", "message": "Invalid token"}

    login_result = api_login("alice", "password123")
    print(code_output(f"Login:     {login_result}"))
    protected_result = api_protected(login_result["token"])
    print(code_output(f"Protected: {protected_result}"))
    fake_result = api_protected("fake.token.here")
    print(code_output(f"Fake:      {fake_result}"))
    print()
    wait_for_enter()

    # ── Summary: All 7 Levels ────────────────────────────────────────
    print(section_header("COURSE SUMMARY: All 7 Levels"))
    print()
    print(success("Level 1 - Authentication Basics: Proving WHO you are (ID at the door)"))
    print(success("Level 2 - Hashing & Passwords: Storing passwords safely (shredded recipe)"))
    print(success("Level 3 - Sessions & Tokens: Staying logged in (wristband system)"))
    print(success("Level 4 - Authorization: What you can DO (wristband colors)"))
    print(success("Level 5 - Web Login: How the browser handles auth (POST forms & cookies)"))
    print(success("Level 6 - OAuth: Letting others vouch for you (hotel concierge)"))
    print(success("Level 7 - JWT & API Auth: Self-contained tokens (sealed letters)"))
    print()
    print(info(
        "You've completed the entire Auth Tutor course!\n\n"
        "  You now understand the full authentication journey:\n"
        "  From basic 'who are you?' checks, through secure password storage,\n"
        "  sessions, authorization, web login flows, OAuth delegation,\n"
        "  all the way to JWT-based API authentication.\n\n"
        "  These concepts power every login screen, API call, and permission\n"
        "  check on the internet. Well done!"
    ))
    print()
    wait_for_enter()
