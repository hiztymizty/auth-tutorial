"""Level 6 -- OAuth2 & Third-Party Login.

Teaches: OAuth2 concepts, authorization code flow, trust delegation.

Analogy: Instead of creating a new ID for every nightclub, you use
your driver's license (issued by the government/Google) to prove
who you are at any venue that trusts that authority.
"""

import secrets

from utils.display import (
    banner, section_header, story_text, code_block, code_output,
    info, success, error, warning, wait_for_enter,
)


def run_lesson():
    """Run the Level 6 lesson on OAuth2 and third-party login."""

    # -- Story ---------------------------------------------------------------
    print()
    print(section_header("STORY: Too Many Nightclubs, Too Many IDs"))
    print()
    print(story_text(
        "You've been hitting the town every weekend and there are a dozen\n"
        "nightclubs you like. EVERY single one makes you create a brand-new\n"
        "membership card with a username and password.\n\n"
        "  Club Neon     -> neon_user / p@ssword1\n"
        "  The Vault     -> vault_fan / p@ssword2\n"
        "  Starlight Bar -> star_guy  / p@ssword3\n"
        "  ... and nine more.\n\n"
        "You're exhausted. You reuse passwords. You forget which card\n"
        "goes where. What a mess!\n\n"
        "Then one club puts up a sign:\n\n"
        '  "Just show your DRIVER\'S LICENSE. We trust the government\n'
        '   to verify who you are -- no membership card needed."\n\n'
        "That's OAuth2. Instead of making a new account everywhere, you\n"
        "let a TRUSTED AUTHORITY (Google, GitHub, etc.) vouch for you."
    ))
    print()
    wait_for_enter()

    # -- Key Concept: What OAuth2 Solves -------------------------------------
    print(section_header("KEY CONCEPT: What Problem Does OAuth2 Solve?"))
    print()
    print(info(
        "Problem 1 -- Too many accounts\n"
        "  Every website wants its own username and password.\n\n"
        "  Problem 2 -- Password fatigue\n"
        "  You reuse passwords or pick weak ones because there are too many.\n\n"
        "  Problem 3 -- Trust\n"
        "  Small apps aren't great at storing passwords securely.\n"
        "  Why not let Google or GitHub handle that?"
    ))
    print()
    print(info(
        "OAuth2's big idea: TRUST DELEGATION.\n\n"
        "  Just like a nightclub trusts the government's driver's license,\n"
        "  a web app can trust Google or GitHub to confirm your identity.\n"
        "  The app never sees your Google password -- it just gets a\n"
        "  confirmation that you are who you say you are."
    ))
    print()
    wait_for_enter()

    # -- Key Concept: The Authorization Code Flow ----------------------------
    print(section_header("KEY CONCEPT: The OAuth2 Authorization Code Flow"))
    print()
    print(info(
        "Here is the full flow, step by step:\n\n"
        "  1. User clicks 'Login with GitHub' on the app's website.\n\n"
        "  2. The app REDIRECTS the user to GitHub's authorization page.\n"
        "     (The user leaves the app and is now on github.com.)\n\n"
        "  3. The user approves access on GitHub's site.\n"
        "     ('Yes, I allow this app to see my profile.')\n\n"
        "  4. GitHub REDIRECTS the user back to the app with a short-lived\n"
        "     AUTHORIZATION CODE in the URL.\n\n"
        "  5. The app's SERVER exchanges that code for an ACCESS TOKEN\n"
        "     by calling GitHub directly (server-to-server, user never\n"
        "     sees this step).\n\n"
        "  6. The app uses the access token to fetch the user's profile\n"
        "     info from GitHub's API."
    ))
    print()
    print(info(
        "Think of it like this:\n\n"
        "  Authorization code = a ticket stub from the bouncer\n"
        "  Access token       = a VIP wristband you get backstage\n\n"
        "  The ticket stub (code) is short-lived and only useful once.\n"
        "  You trade it in for the wristband (token) which actually\n"
        "  grants access."
    ))
    print()
    wait_for_enter()

    # -- Code Demo: Simulating the Entire OAuth Flow -------------------------
    print(section_header("CODE DEMO: Simulating OAuth2 (Pure Python)"))
    print()
    print(info(
        "We'll build a FAKE GitHub to simulate the whole flow.\n"
        "  No real APIs -- just dictionaries and the secrets module."
    ))
    print()

    # --- Show the FakeGitHub class ---
    print(code_block(
        'import secrets\n'
        '\n'
        '# Fake GitHub -- acts as the OAuth provider\n'
        'class FakeGitHub:\n'
        '    def __init__(self):\n'
        '        self.users = {\n'
        '            "user_42": {"name": "Alice", "email": "alice@example.com"}\n'
        '        }\n'
        '        self.auth_codes = {}   # code -> user_id\n'
        '        self.tokens = {}       # token -> user_id\n'
        '\n'
        '    def authorize(self, client_id, user_id):\n'
        '        """Step 3-4: User approves, GitHub returns an auth code."""\n'
        '        code = secrets.token_hex(8)\n'
        '        self.auth_codes[code] = user_id\n'
        '        print(f"GitHub: User {user_id} approved {client_id}.")\n'
        '        print(f"GitHub: Redirecting back with code = {code}")\n'
        '        return code\n'
        '\n'
        '    def exchange_code(self, code, client_id, client_secret):\n'
        '        """Step 5: App exchanges auth code for an access token."""\n'
        '        if code not in self.auth_codes:\n'
        '            return None  # invalid or expired code\n'
        '        user_id = self.auth_codes.pop(code)  # code is single-use!\n'
        '        token = secrets.token_hex(16)\n'
        '        self.tokens[token] = user_id\n'
        '        print(f"GitHub: Code valid. Issuing access token.")\n'
        '        return token\n'
        '\n'
        '    def get_user_info(self, access_token):\n'
        '        """Step 6: App uses token to fetch user profile."""\n'
        '        user_id = self.tokens.get(access_token)\n'
        '        if user_id is None:\n'
        '            return None\n'
        '        return self.users.get(user_id)'
    ))
    print()
    wait_for_enter()

    # Actually build the objects so we can demo them
    class FakeGitHub:
        def __init__(self):
            self.users = {
                "user_42": {"name": "Alice", "email": "alice@example.com"}
            }
            self.auth_codes = {}   # code -> user_id
            self.tokens = {}       # token -> user_id

        def authorize(self, client_id, user_id):
            code = secrets.token_hex(8)
            self.auth_codes[code] = user_id
            return code

        def exchange_code(self, code, client_id, client_secret):
            if code not in self.auth_codes:
                return None
            user_id = self.auth_codes.pop(code)
            token = secrets.token_hex(16)
            self.tokens[token] = user_id
            return token

        def get_user_info(self, access_token):
            user_id = self.tokens.get(access_token)
            if user_id is None:
                return None
            return self.users.get(user_id)

    github = FakeGitHub()

    # --- Step 1-2: User clicks login, app redirects ---
    print(info("Step 1-2: User clicks 'Login with GitHub'. App redirects."))
    print()
    print(code_block(
        'github = FakeGitHub()\n'
        'CLIENT_ID = "my_cool_app"\n'
        'CLIENT_SECRET = "super_secret_123"\n'
        '\n'
        '# User clicks login -> app redirects to GitHub\n'
        'print("App: Redirecting user to GitHub...")'
    ))
    print(code_output("App: Redirecting user to GitHub..."))
    print()

    # --- Step 3-4: User approves, GitHub returns code ---
    print(info("Step 3-4: User approves on GitHub. GitHub redirects back with a code."))
    print()

    CLIENT_ID = "my_cool_app"
    CLIENT_SECRET = "super_secret_123"

    auth_code = github.authorize(CLIENT_ID, "user_42")

    print(code_block(
        '# User approves access on GitHub\'s page\n'
        'auth_code = github.authorize(CLIENT_ID, user_id="user_42")\n'
        'print(f"App received auth code: {auth_code}")'
    ))
    print(code_output(f"App received auth code: {auth_code}"))
    print()
    wait_for_enter()

    # --- Step 5: Exchange code for token ---
    print(info("Step 5: App exchanges the code for an access token (server-to-server)."))
    print()

    access_token = github.exchange_code(auth_code, CLIENT_ID, CLIENT_SECRET)

    print(code_block(
        '# Server-to-server: app sends code + secret to GitHub\n'
        'access_token = github.exchange_code(\n'
        '    code=auth_code,\n'
        '    client_id=CLIENT_ID,\n'
        '    client_secret=CLIENT_SECRET,\n'
        ')\n'
        'print(f"App received access token: {access_token}")'
    ))
    print(code_output(f"App received access token: {access_token}"))
    print()

    # --- Step 6: Fetch user info ---
    print(info("Step 6: App uses the access token to get the user's profile."))
    print()

    user_info = github.get_user_info(access_token)

    print(code_block(
        '# App calls GitHub API with the token\n'
        'user_info = github.get_user_info(access_token)\n'
        'print(f"User info: {user_info}")'
    ))
    print(code_output(f"User info: {user_info}"))
    print()

    # Show that the code is single-use
    print(warning("The auth code is SINGLE-USE. Trying it again fails:"))
    print()

    second_try = github.exchange_code(auth_code, CLIENT_ID, CLIENT_SECRET)

    print(code_block(
        '# Try to reuse the same auth code\n'
        'second_try = github.exchange_code(auth_code, CLIENT_ID, CLIENT_SECRET)\n'
        'print(f"Second attempt: {second_try}")'
    ))
    print(code_output(f"Second attempt: {second_try}"))
    print()
    wait_for_enter()

    # -- Key Concept: Why Redirects? -----------------------------------------
    print(section_header("KEY CONCEPT: Why Does OAuth Use Redirects?"))
    print()
    print(info(
        "This is the most important security idea in OAuth2:\n\n"
        "  The user types their password on GITHUB'S site, not yours.\n"
        "  Your app NEVER sees the user's GitHub password.\n\n"
        "  Why does this matter?\n\n"
        "  1. If your app gets hacked, the attacker does NOT get\n"
        "     anyone's GitHub password.\n\n"
        "  2. Users only need to trust GitHub with their password,\n"
        "     not every random app on the internet.\n\n"
        "  3. GitHub can add extra protections (2FA, suspicious login\n"
        "     detection) in one place that protects all apps.\n\n"
        "  Back to our analogy: the nightclub never needs to know\n"
        "  your home address or date of birth. They just need the\n"
        "  government (GitHub) to confirm 'yes, this person is legit.'"
    ))
    print()
    wait_for_enter()

    # -- Summary -------------------------------------------------------------
    print(section_header("SUMMARY"))
    print()
    print(success("OAuth2 solves password fatigue by delegating trust to a provider"))
    print(success("The Authorization Code Flow has 6 steps: click -> redirect -> approve -> code -> token -> user info"))
    print(success("The auth code is short-lived and single-use"))
    print(success("The access token is what actually grants API access"))
    print(success("Redirects keep the user's password safe -- your app never sees it"))
    print()
    print(info("Next up: an exercise where YOU build a simulated OAuth flow!"))
    print()
    wait_for_enter()
