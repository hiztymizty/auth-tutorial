# Auth Tutor — Interactive Authentication & Authorization Course

## Context

A complete beginner to both programming and security concepts wants to learn authentication and authorization from scratch. They know basic Python (variables, functions, lists, dictionaries, pip) but nothing about auth. The goal is both deep conceptual understanding AND practical skills to build real things. The course uses Python exclusively and progresses from terminal-based exercises to a Flask web application.

## Course Philosophy

- **Code first, explain after** — every concept is demonstrated with running code before being explained
- **One running analogy** — a nightclub security system ties all concepts together across levels
- **Learn by doing** — every level has hands-on exercises that are auto-checked
- **Progressive unlocking** — levels build on each other; quizzes gate progression
- **Terminal to web** — start with pure Python scripts, graduate to Flask web apps

## Course Structure: 7 Levels

### Level 1: "Who Are You?" — Intro to Authentication

- **Concepts:** Identity vs. authentication, username/password pairs, why passwords exist
- **Analogy:** Showing your ID at the nightclub door — saying your name (identification) vs. proving you are who you say you are (authentication)
- **Code Demo:** Simple dictionary-based login system (`users = {"alice": "password123"}`)
- **Exercise:** Build a login checker that accepts username + password from terminal input, checks against a user dictionary, and prints success/failure
- **Quiz (3-5 questions):** Difference between identification and authentication, what a credential is, why just a username isn't enough

### Level 2: "Prove It" — Hashing & Secure Passwords

- **Concepts:** Why plaintext passwords are dangerous, what hashing is (one-way transformation), hash collisions, salting, Python's `hashlib` and `bcrypt`
- **Analogy:** Hashing is like putting a letter through a shredder — you can always shred the same letter the same way, but you can never un-shred it. Salting is like adding a unique stamp to each letter before shredding, so identical letters produce different shreds.
- **Code Demo:** Hash a password with hashlib, show that same input = same hash, demonstrate why plaintext is bad, introduce salting, show bcrypt
- **Exercise:** Convert the Level 1 login system to store and verify hashed passwords instead of plaintext
- **Quiz:** Can you reverse a hash, what is a salt, why not use MD5 for passwords

### Level 3: "Remember Me" — Sessions & Tokens

- **Concepts:** Why re-entering passwords on every action is impractical, what sessions are, session IDs/tokens, token generation, expiration, storage
- **Analogy:** Getting a wristband at the nightclub — once you show your ID at the door, you get a wristband. For the rest of the night, staff just check the wristband, not your ID. The wristband expires when the club closes.
- **Code Demo:** Generate random session tokens, store active sessions in a dictionary with expiration times, validate tokens, expire old sessions
- **Exercise:** Build a session manager class that can: create a session for a user, validate a session token, expire/revoke a session, auto-expire sessions older than N seconds
- **Quiz:** Why do sessions expire, what happens if someone steals your session token, difference between a session and a token

### Level 4: "What Can You Do?" — Authorization & Roles

- **Concepts:** Authentication vs. authorization, roles (admin/user/guest), permissions, access control lists (ACLs), the principle of least privilege
- **Analogy:** VIP wristband gets you into the VIP room, staff badge gets you backstage, regular wristband only gets you on the dance floor — same nightclub, different access levels based on your role
- **Code Demo:** Role-based access control system with users, roles, and permissions. Demonstrate checking permissions before allowing actions.
- **Exercise:** Build a simple file system simulation where users can only read/write/delete files their role permits. Admin can do everything, editor can read/write, viewer can only read.
- **Quiz:** Can you be authorized without being authenticated, what is principle of least privilege, difference between role-based and action-based permissions

### Level 5: "The Real Deal" — Building a Web Login (Flask)

- **Concepts:** HTTP basics (requests, responses, GET vs POST), HTML forms, Flask routing, templates, SQLite database for user storage, cookies, Flask-Login
- **Analogy:** Building the actual nightclub — the front door (login page), the guest list (database), the wristband dispenser (session creation), the VIP check (protected routes)
- **Code Demo:** Complete Flask app with: registration page, login page, protected dashboard that shows "Welcome, username!", logout functionality
- **Exercise:** Add a "change password" feature — a protected page where logged-in users can update their password (must verify old password first, hash the new one)
- **Quiz:** Why hash before storing in the database, what is a POST request, why not use GET for login forms, how do cookies relate to sessions

### Level 6: "Trust Someone Else" — OAuth & Third-Party Login

- **Concepts:** What OAuth2 is, why "Login with Google" exists, the OAuth flow (authorization code grant), redirect URIs, access tokens, trust delegation
- **Analogy:** Using your driver's license at the nightclub instead of making a new club-specific ID — the club trusts the government (Google/GitHub) to verify your identity, so you don't need to create yet another account
- **Code Demo:** Step-by-step walkthrough of the OAuth2 authorization code flow, simulated with a local "fake OAuth provider" so no external accounts are needed
- **Exercise:** Implement a simulated "Login with GitHub" flow in the Flask app — understand the redirect, callback, and token exchange steps
- **Quiz:** What problem does OAuth solve, what is an authorization code, why does OAuth use redirects

### Level 7: "Keys to the Kingdom" — JWT & API Authentication

- **Concepts:** What JWTs are (header.payload.signature), how they differ from sessions, JWT signing and verification, API keys, when to use tokens vs sessions vs API keys
- **Analogy:** A sealed, stamped letter (JWT) vs. a wristband (session) — JWTs carry their own proof inside them (self-contained), while sessions require checking a list at the door. API keys are like employee ID badges — long-lived, identify the system, not the person.
- **Code Demo:** Create and decode JWTs with PyJWT, show what's inside a JWT, demonstrate tampering detection, build a protected API endpoint
- **Exercise:** Add JWT-based API authentication to the Flask app — create a `/api/login` endpoint that returns a JWT, and a `/api/dashboard` endpoint that requires a valid JWT in the header
- **Final Quiz:** Comprehensive quiz covering all 7 levels (10-15 questions)

## Interactive Tutor Runner (`tutor.py`)

### Main Menu
- Displays all 7 levels with status indicators: completed, unlocked (next), locked
- Completed levels can be revisited
- Progress persists across sessions via `progress.json`
- Enter a level number to start/continue, 'q' to quit

### Within Each Level
1. **Story/Analogy** — printed to terminal, sets the scene
2. **Code Demo** — working code runs live in the terminal, output displayed
3. **Explanation** — line-by-line walkthrough of what just ran and why
4. **Exercise** — tutor tells you which file to edit and what to implement; press Enter when ready for auto-check
5. **Quiz** — multiple choice questions in terminal; immediate right/wrong feedback with explanations
6. **Optional Challenge** — harder exercise for extra practice (not required to progress)

### Progression
- Must pass quiz (>= 60% correct) to unlock the next level
- Can retry quizzes immediately
- Can revisit completed levels anytime

## File Structure

```
auth_tutor/
├── tutor.py                    # Main runner
├── requirements.txt            # Python packages
├── progress.json               # Auto-generated progress tracker
│
├── lessons/
│   ├── level_1_authentication/
│   │   ├── lesson.py           # Story, code demos, explanations
│   │   ├── quiz.py             # Quiz questions, answers, explanations
│   │   └── exercises/
│   │       ├── exercise_1.py   # Template for student to fill in
│   │       ├── solution_1.py   # Reference solution
│   │       └── checker_1.py    # Auto-grading logic
│   ├── level_2_hashing/
│   │   └── (same structure)
│   ├── level_3_sessions/
│   │   └── (same structure)
│   ├── level_4_authorization/
│   │   └── (same structure)
│   ├── level_5_web_login/
│   │   ├── lesson.py
│   │   ├── quiz.py
│   │   ├── app/                # Flask app built during this level
│   │   │   ├── app.py
│   │   │   ├── templates/
│   │   │   │   ├── base.html
│   │   │   │   ├── login.html
│   │   │   │   ├── register.html
│   │   │   │   └── dashboard.html
│   │   │   └── auth.db         # SQLite database (auto-created)
│   │   └── exercises/
│   ├── level_6_oauth/
│   │   └── (same structure)
│   └── level_7_jwt_api/
│       └── (same structure)
│
└── utils/
    ├── display.py              # Terminal formatting (colors, boxes, progress bars)
    ├── progress.py             # Save/load progress to progress.json
    └── checker.py              # Exercise validation framework
```

## Dependencies

- **Levels 1-4:** Python standard library only (`hashlib`, `secrets`, `json`, `os`, `time`)
- **Level 5+:** `flask`, `flask-login`, `bcrypt`, `werkzeug`
- **Level 7:** `PyJWT`

All listed in `requirements.txt`. The tutor will prompt the user to install when reaching Level 5.

## Quiz Design

- 3-5 questions per level (except Level 7 final quiz: 10-15 questions)
- Multiple choice (A/B/C/D) format
- Immediate feedback: correct/incorrect + explanation of the right answer
- Pass threshold: 60% (e.g., 2 out of 3, or 3 out of 5)
- Can retry immediately on failure
- Questions test conceptual understanding, not code syntax

## Exercise Design

- Each exercise is a Python file with clear `# TODO` comments marking what the student needs to write
- Existing code in the template provides structure and context
- The checker imports the student's exercise file, calls expected functions with test inputs, and compares outputs to expected results
- Clear pass/fail messages with hints on failure
- Solutions are available but the tutor encourages trying first

## Verification Plan

1. Run `python tutor.py` — main menu should display with Level 1 unlocked
2. Enter Level 1 — story, code demo, and explanation should print correctly
3. Open and complete `exercises/level_1/exercise_1.py`
4. Return to tutor, auto-check should validate the exercise
5. Complete the quiz — should unlock Level 2
6. Repeat for each level
7. At Level 5, run `pip install -r requirements.txt` and verify the Flask app runs on `localhost:5000`
8. Complete all 7 levels and verify the final quiz covers all topics
