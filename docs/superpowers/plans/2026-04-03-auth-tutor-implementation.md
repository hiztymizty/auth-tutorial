# Auth Tutor Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build an interactive 7-level authentication & authorization course in Python with a terminal runner, auto-checked exercises, and quizzes.

**Architecture:** A `tutor.py` runner orchestrates level progression via `progress.json`. Each level is a self-contained module under `lessons/` with lesson content, quizzes, exercises, solutions, and checkers. Shared utilities handle terminal display, progress persistence, and exercise validation. Levels 1-4 are terminal-only (stdlib), Levels 5-7 add Flask.

**Tech Stack:** Python 3.10+, hashlib, secrets, bcrypt, Flask, Flask-Login, PyJWT, SQLite

---

## File Map

```
auth_tutor/
├── tutor.py                              # Main runner — menu, level dispatch, progression
├── requirements.txt                      # All dependencies
├── progress.json                         # Auto-generated at runtime
├── utils/
│   ├── __init__.py
│   ├── display.py                        # Terminal colors, boxes, banners, press-enter
│   ├── progress.py                       # Load/save progress, check unlocks
│   └── checker.py                        # Generic exercise checker framework
├── lessons/
│   ├── __init__.py
│   ├── level_1_authentication/
│   │   ├── __init__.py
│   │   ├── lesson.py                     # Story, code demo, explanation
│   │   ├── quiz.py                       # Quiz questions list
│   │   └── exercises/
│   │       ├── __init__.py
│   │       ├── exercise_1.py             # Student template
│   │       ├── solution_1.py             # Reference solution
│   │       └── checker_1.py             # Auto-grading
│   ├── level_2_hashing/                  # Same structure
│   ├── level_3_sessions/
│   ├── level_4_authorization/
│   ├── level_5_web_login/
│   │   ├── __init__.py
│   │   ├── lesson.py
│   │   ├── quiz.py
│   │   ├── app/
│   │   │   ├── app.py
│   │   │   └── templates/ (base.html, login.html, register.html, dashboard.html, change_password.html)
│   │   └── exercises/
│   ├── level_6_oauth/
│   └── level_7_jwt_api/
└── tests/
    ├── test_display.py
    ├── test_progress.py
    └── test_checker.py
```

---

## Task 1: Project Setup

**Files:**
- Create: `requirements.txt`
- Create: `utils/__init__.py`
- Create: `lessons/__init__.py`
- Create: all `__init__.py` files in level subdirectories

- [ ] **Step 1: Initialize git and create requirements.txt**

```bash
cd D:/Programming/python/auth_tutor
git init
```

Create `requirements.txt`:
```
bcrypt>=4.0.0
flask>=3.0.0
flask-login>=0.6.0
PyJWT>=2.8.0
```

- [ ] **Step 2: Create directory structure and __init__.py files**

```bash
mkdir -p utils lessons/level_1_authentication/exercises lessons/level_2_hashing/exercises lessons/level_3_sessions/exercises lessons/level_4_authorization/exercises lessons/level_5_web_login/exercises lessons/level_5_web_login/app/templates lessons/level_6_oauth/exercises lessons/level_7_jwt_api/exercises tests
```

Create empty `__init__.py` in: `utils/`, `lessons/`, and each `lessons/level_*/` and `lessons/level_*/exercises/`.

- [ ] **Step 3: Commit**

```bash
git add -A
git commit -m "chore: initialize project structure and dependencies"
```

---

## Task 2: Utils — Display Module

**Files:**
- Create: `utils/display.py`
- Create: `tests/test_display.py`

- [ ] **Step 1: Write tests for display utilities**

Create `tests/test_display.py`:
```python
import utils.display as display


def test_banner_returns_string():
    result = display.banner("Test Title")
    assert "Test Title" in result
    assert "═" in result


def test_section_header_returns_string():
    result = display.section_header("My Section")
    assert "My Section" in result


def test_success_contains_message():
    result = display.success("it worked")
    assert "it worked" in result


def test_error_contains_message():
    result = display.error("it broke")
    assert "it broke" in result


def test_info_contains_message():
    result = display.info("notice this")
    assert "notice this" in result


def test_code_block_wraps_code():
    result = display.code_block('print("hi")')
    assert 'print("hi")' in result


def test_story_text_contains_message():
    result = display.story_text("Once upon a time...")
    assert "Once upon a time..." in result
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
cd D:/Programming/python/auth_tutor
python -m pytest tests/test_display.py -v
```
Expected: FAIL — `utils.display` has no functions yet.

- [ ] **Step 3: Implement display.py**

Create `utils/display.py`:
```python
"""Terminal display utilities for Auth Tutor — colors, boxes, banners."""

# ANSI color codes
RESET = "\033[0m"
BOLD = "\033[1m"
DIM = "\033[2m"
RED = "\033[91m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"


def banner(title: str) -> str:
    """Big banner for level titles."""
    width = 50
    line = "═" * width
    padding = (width - len(title)) // 2
    return (
        f"\n{BOLD}{CYAN}"
        f"╔{line}╗\n"
        f"║{' ' * padding}{title}{' ' * (width - padding - len(title))}║\n"
        f"╚{line}╝"
        f"{RESET}\n"
    )


def section_header(title: str) -> str:
    """Section header within a level."""
    return f"\n{BOLD}{YELLOW}{'─' * 40}\n  {title}\n{'─' * 40}{RESET}\n"


def success(message: str) -> str:
    """Green success message."""
    return f"{GREEN}✓ {message}{RESET}"


def error(message: str) -> str:
    """Red error message."""
    return f"{RED}✗ {message}{RESET}"


def info(message: str) -> str:
    """Blue info message."""
    return f"{BLUE}ℹ {message}{RESET}"


def warning(message: str) -> str:
    """Yellow warning message."""
    return f"{YELLOW}⚠ {message}{RESET}"


def story_text(text: str) -> str:
    """Format story/analogy text with a book icon."""
    return f"\n{MAGENTA}📖 STORY TIME:{RESET}\n{DIM}{text}{RESET}\n"


def code_block(code: str) -> str:
    """Display code in a bordered block."""
    lines = code.strip().split("\n")
    width = max(len(line) for line in lines) + 4
    border = "─" * width
    result = f"\n{DIM}┌{border}┐{RESET}\n"
    for line in lines:
        result += f"{DIM}│{RESET}  {CYAN}{line}{' ' * (width - len(line) - 2)}{DIM}│{RESET}\n"
    result += f"{DIM}└{border}┘{RESET}\n"
    return result


def code_output(output: str) -> str:
    """Display code output."""
    return f"{GREEN}▶ Output:{RESET} {output}"


def wait_for_enter(prompt: str = "Press Enter to continue..."):
    """Pause and wait for Enter key."""
    input(f"\n{DIM}{prompt}{RESET}")


def clear_screen():
    """Clear the terminal screen."""
    import os
    os.system("cls" if os.name == "nt" else "clear")


def menu_item(number: int, title: str, status: str) -> str:
    """Format a single menu item. status: 'completed', 'unlocked', 'locked'."""
    icons = {"completed": f"{GREEN}✅", "unlocked": f"{YELLOW}🔓", "locked": f"{DIM}🔒"}
    icon = icons.get(status, "  ")
    suffix = f" {YELLOW}← NEXT{RESET}" if status == "unlocked" else ""
    color = DIM if status == "locked" else RESET
    return f"  {icon} {color}Level {number}: {title}{RESET}{suffix}"
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
python -m pytest tests/test_display.py -v
```
Expected: All tests PASS.

- [ ] **Step 5: Commit**

```bash
git add utils/display.py tests/test_display.py
git commit -m "feat: add terminal display utilities"
```

---

## Task 3: Utils — Progress Module

**Files:**
- Create: `utils/progress.py`
- Create: `tests/test_progress.py`

- [ ] **Step 1: Write tests for progress module**

Create `tests/test_progress.py`:
```python
import json
import os
import tempfile
import utils.progress as progress


def test_load_empty_progress(tmp_path):
    filepath = tmp_path / "progress.json"
    result = progress.load_progress(str(filepath))
    assert result == {"completed_levels": [], "quiz_scores": {}}


def test_save_and_load_progress(tmp_path):
    filepath = tmp_path / "progress.json"
    data = {"completed_levels": [1, 2], "quiz_scores": {"1": 100}}
    progress.save_progress(data, str(filepath))
    loaded = progress.load_progress(str(filepath))
    assert loaded == data


def test_is_level_unlocked_first_level(tmp_path):
    filepath = tmp_path / "progress.json"
    data = {"completed_levels": [], "quiz_scores": {}}
    assert progress.is_level_unlocked(1, data) is True


def test_is_level_unlocked_after_completing_previous(tmp_path):
    data = {"completed_levels": [1], "quiz_scores": {"1": 80}}
    assert progress.is_level_unlocked(2, data) is True


def test_is_level_locked(tmp_path):
    data = {"completed_levels": [], "quiz_scores": {}}
    assert progress.is_level_unlocked(3, data) is False


def test_complete_level():
    data = {"completed_levels": [], "quiz_scores": {}}
    progress.complete_level(1, 80, data)
    assert 1 in data["completed_levels"]
    assert data["quiz_scores"]["1"] == 80


def test_get_level_status_completed():
    data = {"completed_levels": [1, 2], "quiz_scores": {}}
    assert progress.get_level_status(1, data) == "completed"


def test_get_level_status_unlocked():
    data = {"completed_levels": [1], "quiz_scores": {}}
    assert progress.get_level_status(2, data) == "unlocked"


def test_get_level_status_locked():
    data = {"completed_levels": [], "quiz_scores": {}}
    assert progress.get_level_status(3, data) == "locked"
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
python -m pytest tests/test_progress.py -v
```

- [ ] **Step 3: Implement progress.py**

Create `utils/progress.py`:
```python
"""Progress tracking — save/load course progress to progress.json."""

import json
import os

TOTAL_LEVELS = 7


def load_progress(filepath: str = "progress.json") -> dict:
    """Load progress from JSON file. Returns default if file doesn't exist."""
    if os.path.exists(filepath):
        with open(filepath, "r") as f:
            return json.load(f)
    return {"completed_levels": [], "quiz_scores": {}}


def save_progress(data: dict, filepath: str = "progress.json"):
    """Save progress to JSON file."""
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)


def is_level_unlocked(level: int, data: dict) -> bool:
    """Check if a level is accessible. Level 1 is always unlocked."""
    if level == 1:
        return True
    return (level - 1) in data["completed_levels"]


def get_level_status(level: int, data: dict) -> str:
    """Return 'completed', 'unlocked', or 'locked' for a level."""
    if level in data["completed_levels"]:
        return "completed"
    if is_level_unlocked(level, data):
        return "unlocked"
    return "locked"


def complete_level(level: int, quiz_score: int, data: dict):
    """Mark a level as completed with its quiz score."""
    if level not in data["completed_levels"]:
        data["completed_levels"].append(level)
        data["completed_levels"].sort()
    data["quiz_scores"][str(level)] = quiz_score
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
python -m pytest tests/test_progress.py -v
```

- [ ] **Step 5: Commit**

```bash
git add utils/progress.py tests/test_progress.py
git commit -m "feat: add progress tracking module"
```

---

## Task 4: Utils — Exercise Checker Framework

**Files:**
- Create: `utils/checker.py`
- Create: `tests/test_checker.py`

- [ ] **Step 1: Write tests for checker framework**

Create `tests/test_checker.py`:
```python
import utils.checker as checker


def test_check_result_pass():
    result = checker.CheckResult(passed=True, message="Good job!", hints=[])
    assert result.passed is True


def test_check_result_fail_with_hints():
    result = checker.CheckResult(passed=False, message="Not quite.", hints=["Try X"])
    assert result.passed is False
    assert "Try X" in result.hints


def test_run_quiz_scoring():
    questions = [
        {
            "question": "What is 1+1?",
            "options": {"A": "1", "B": "2", "C": "3", "D": "4"},
            "answer": "B",
            "explanation": "Basic math.",
        }
    ]
    # Simulate correct answer
    score = checker.score_answers(questions, ["B"])
    assert score == 100


def test_run_quiz_scoring_partial():
    questions = [
        {
            "question": "Q1?",
            "options": {"A": "a", "B": "b"},
            "answer": "A",
            "explanation": "...",
        },
        {
            "question": "Q2?",
            "options": {"A": "a", "B": "b"},
            "answer": "B",
            "explanation": "...",
        },
    ]
    score = checker.score_answers(questions, ["A", "A"])  # 1 right, 1 wrong
    assert score == 50


def test_passes_quiz_threshold():
    assert checker.passes_quiz(60, threshold=60) is True
    assert checker.passes_quiz(59, threshold=60) is False
```

- [ ] **Step 2: Run tests to verify they fail**

```bash
python -m pytest tests/test_checker.py -v
```

- [ ] **Step 3: Implement checker.py**

Create `utils/checker.py`:
```python
"""Exercise checker and quiz scoring framework."""

from dataclasses import dataclass, field
from utils.display import success, error, info, warning


@dataclass
class CheckResult:
    """Result of checking a student exercise."""
    passed: bool
    message: str
    hints: list = field(default_factory=list)


def format_check_result(result: CheckResult) -> str:
    """Format a CheckResult for terminal display."""
    if result.passed:
        output = success(result.message)
    else:
        output = error(result.message)
        for hint in result.hints:
            output += f"\n  💡 Hint: {hint}"
    return output


def score_answers(questions: list[dict], answers: list[str]) -> int:
    """Score quiz answers. Returns percentage (0-100)."""
    if not questions:
        return 0
    correct = sum(
        1 for q, a in zip(questions, answers)
        if a.upper() == q["answer"].upper()
    )
    return round(correct / len(questions) * 100)


def passes_quiz(score: int, threshold: int = 60) -> bool:
    """Check if a quiz score meets the pass threshold."""
    return score >= threshold


def run_quiz(questions: list[dict]) -> int:
    """Run an interactive quiz in the terminal. Returns score percentage."""
    print(f"\n{'═' * 40}")
    print(f"  QUIZ TIME! ({len(questions)} questions)")
    print(f"{'═' * 40}\n")

    answers = []
    for i, q in enumerate(questions, 1):
        print(f"{info(f'Question {i}/{len(questions)}:')}")
        print(f"  {q['question']}\n")
        for key, value in q["options"].items():
            print(f"    {key}) {value}")

        while True:
            choice = input(f"\n  Your answer (A/B/C/D): ").strip().upper()
            if choice in q["options"]:
                break
            print(warning("  Please enter A, B, C, or D."))

        answers.append(choice)

        if choice == q["answer"].upper():
            print(success("  Correct!"))
        else:
            print(error(f"  Wrong! The answer is {q['answer']}."))
        print(f"  📝 {q['explanation']}\n")

    score = score_answers(questions, answers)
    print(f"{'═' * 40}")
    if passes_quiz(score):
        print(success(f"  You scored {score}%! Quiz PASSED!"))
    else:
        print(error(f"  You scored {score}%. Need 60% to pass. Try again!"))
    print(f"{'═' * 40}\n")

    return score
```

- [ ] **Step 4: Run tests to verify they pass**

```bash
python -m pytest tests/test_checker.py -v
```

- [ ] **Step 5: Commit**

```bash
git add utils/checker.py tests/test_checker.py
git commit -m "feat: add exercise checker and quiz scoring framework"
```

---

## Task 5: Main Tutor Runner

**Files:**
- Create: `tutor.py`

- [ ] **Step 1: Create tutor.py**

Create `tutor.py`:
```python
"""Auth Tutor — Interactive Authentication & Authorization Course.

Run this file to start the course:
    python tutor.py
"""

import sys
import os
import importlib

from utils.display import (
    banner, menu_item, clear_screen, wait_for_enter,
    success, error, info, warning, section_header,
)
from utils.progress import (
    load_progress, save_progress, get_level_status,
    complete_level, is_level_unlocked, TOTAL_LEVELS,
)
from utils.checker import run_quiz, passes_quiz

# Level metadata: (folder_name, display_title)
LEVELS = [
    ("level_1_authentication", '"Who Are You?" — Intro to Authentication'),
    ("level_2_hashing", '"Prove It" — Hashing & Secure Passwords'),
    ("level_3_sessions", '"Remember Me" — Sessions & Tokens'),
    ("level_4_authorization", '"What Can You Do?" — Authorization & Roles'),
    ("level_5_web_login", '"The Real Deal" — Building a Web Login'),
    ("level_6_oauth", '"Trust Someone Else" — OAuth & Third-Party Login'),
    ("level_7_jwt_api", '"Keys to the Kingdom" — JWT & API Auth'),
]

PROGRESS_FILE = os.path.join(os.path.dirname(__file__), "progress.json")


def show_main_menu(progress_data: dict):
    """Display the main course menu."""
    clear_screen()
    print(banner("AUTH TUTOR — Main Menu"))
    print()
    for i, (_, title) in enumerate(LEVELS, 1):
        status = get_level_status(i, progress_data)
        print(menu_item(i, title, status))
    print()
    completed = len(progress_data["completed_levels"])
    print(info(f"  Progress: {completed}/{TOTAL_LEVELS} levels completed"))
    print()


def run_level(level_num: int, progress_data: dict):
    """Run a single level: lesson -> exercise -> quiz."""
    folder_name, title = LEVELS[level_num - 1]

    # Import the level's lesson module
    lesson_module = importlib.import_module(f"lessons.{folder_name}.lesson")
    quiz_module = importlib.import_module(f"lessons.{folder_name}.quiz")

    # Run the lesson
    clear_screen()
    print(banner(f"Level {level_num}: {title}"))
    lesson_module.run_lesson()

    # Exercise section
    exercises_path = os.path.join(
        os.path.dirname(__file__), "lessons", folder_name, "exercises"
    )
    exercise_file = os.path.join(exercises_path, "exercise_1.py")

    if os.path.exists(exercise_file):
        print(section_header("EXERCISE TIME"))
        print(info(f"Open this file in your editor and complete the TODOs:"))
        print(f"  📂 {exercise_file}\n")
        print(info("When you're done, come back here and press Enter to check your work."))
        wait_for_enter("Press Enter to check your exercise...")

        # Run the checker
        checker_module = importlib.import_module(
            f"lessons.{folder_name}.exercises.checker_1"
        )
        result = checker_module.check()
        from utils.checker import format_check_result
        print(format_check_result(result))
        wait_for_enter()

    # Quiz section
    print(section_header("QUIZ"))
    questions = quiz_module.QUESTIONS

    while True:
        score = run_quiz(questions)
        if passes_quiz(score):
            complete_level(level_num, score, progress_data)
            save_progress(progress_data, PROGRESS_FILE)
            if level_num < TOTAL_LEVELS:
                print(success(f"Level {level_num + 1} is now unlocked!"))
            else:
                print(banner("CONGRATULATIONS!"))
                print(success("You've completed the entire Auth Tutor course!"))
            wait_for_enter()
            break
        else:
            print()
            retry = input("  Would you like to retry the quiz? (y/n): ").strip().lower()
            if retry != "y":
                break


def check_dependencies(level_num: int) -> bool:
    """Check if required packages are installed for web levels."""
    if level_num < 5:
        return True
    try:
        import flask
        import flask_login
        if level_num >= 7:
            import jwt
        return True
    except ImportError as e:
        print(error(f"Missing dependency: {e.name}"))
        print(info("Run: pip install -r requirements.txt"))
        wait_for_enter()
        return False


def main():
    """Main entry point for Auth Tutor."""
    progress_data = load_progress(PROGRESS_FILE)

    while True:
        show_main_menu(progress_data)
        choice = input("  Enter level number (or 'q' to quit): ").strip().lower()

        if choice == "q":
            print("\n  👋 See you next time! Keep learning!\n")
            break

        try:
            level_num = int(choice)
        except ValueError:
            print(error("  Please enter a number or 'q'."))
            wait_for_enter()
            continue

        if level_num < 1 or level_num > TOTAL_LEVELS:
            print(error(f"  Please enter a number between 1 and {TOTAL_LEVELS}."))
            wait_for_enter()
            continue

        if not is_level_unlocked(level_num, progress_data):
            print(error("  That level is locked! Complete the previous level first."))
            wait_for_enter()
            continue

        if not check_dependencies(level_num):
            continue

        run_level(level_num, progress_data)


if __name__ == "__main__":
    main()
```

- [ ] **Step 2: Smoke test the runner**

```bash
cd D:/Programming/python/auth_tutor
python -c "from utils.display import banner; print(banner('Test'))"
python -c "from utils.progress import load_progress; print(load_progress('nonexistent.json'))"
```
Expected: Banner prints correctly, progress returns default dict.

- [ ] **Step 3: Commit**

```bash
git add tutor.py
git commit -m "feat: add main tutor runner with menu and level dispatch"
```

---

## Task 6: Level 1 — "Who Are You?" — Intro to Authentication

**Files:**
- Create: `lessons/level_1_authentication/lesson.py`
- Create: `lessons/level_1_authentication/quiz.py`
- Create: `lessons/level_1_authentication/exercises/exercise_1.py`
- Create: `lessons/level_1_authentication/exercises/solution_1.py`
- Create: `lessons/level_1_authentication/exercises/checker_1.py`

- [ ] **Step 1: Create lesson.py**

Create `lessons/level_1_authentication/lesson.py`:
```python
"""Level 1: "Who Are You?" — Intro to Authentication.

Teaches: Identity vs. authentication, username/password, why passwords exist.
"""

from utils.display import (
    story_text, code_block, code_output, section_header,
    info, success, error, warning, wait_for_enter,
)


def run_lesson():
    """Run the Level 1 lesson."""

    # --- PART 1: The Story ---
    print(story_text(
        "Imagine you walk up to a nightclub. There's a bouncer at the door\n"
        "with a guest list on a clipboard.\n\n"
        'The bouncer asks: "What\'s your name?"\n'
        'You say: "Alice."\n\n'
        "The bouncer checks the list... Alice IS on the list!\n"
        'He says: "Go right in!"\n\n'
        "But wait... how does the bouncer know YOU are actually Alice?\n"
        "Anyone could walk up and say they're Alice!\n"
        "That's the problem we're going to solve."
    ))
    wait_for_enter()

    # --- PART 2: Code Demo — Identification (NOT authentication) ---
    print(section_header("CODE DEMO: Identification (The Problem)"))
    print(info("Let's see what happens when we ONLY check the name:\n"))

    demo_code = '''\
# A simple guest list — just names, no passwords
guest_list = ["alice", "bob", "charlie"]

# Someone walks up and says their name
name = "alice"

# The bouncer checks the list
if name in guest_list:
    print(f"Welcome, {name}! Come on in.")
else:
    print(f"Sorry, {name}. You're not on the list.")'''

    print(code_block(demo_code))

    # Actually run it
    guest_list = ["alice", "bob", "charlie"]
    name = "alice"
    if name in guest_list:
        print(code_output(f"Welcome, {name}! Come on in."))
    else:
        print(code_output(f"Sorry, {name}. You're not on the list."))

    print()
    print(warning(
        "See the problem? We never verified that this person IS Alice.\n"
        "  Anyone could say 'I'm Alice' and walk right in!\n"
        "  This is IDENTIFICATION — just saying who you are.\n"
        "  It's NOT authentication."
    ))
    wait_for_enter()

    # --- PART 3: Explanation ---
    print(section_header("KEY CONCEPT: Identification vs. Authentication"))
    print(
        "  🪪  IDENTIFICATION = saying who you are\n"
        '       Example: "My name is Alice"\n'
        "       This is just a CLAIM. Anyone can claim to be anyone.\n"
        "\n"
        "  🔐  AUTHENTICATION = PROVING who you are\n"
        '       Example: "My name is Alice, and my password is Secret123"\n'
        "       This requires something only the real Alice would know.\n"
        "\n"
        "  Think of it like this:\n"
        "  - Identification = showing a name tag (anyone can write any name)\n"
        "  - Authentication = showing a name tag + a photo ID (proves it's you)\n"
    )
    wait_for_enter()

    # --- PART 4: Code Demo — Authentication (The Solution) ---
    print(section_header("CODE DEMO: Authentication (The Solution)"))
    print(info("Now let's add passwords to our guest list:\n"))

    demo_code_2 = '''\
# Guest list with passwords — this is a dictionary!
# The key is the username, the value is the password
users = {
    "alice": "wonderland99",
    "bob": "builder123",
    "charlie": "chocolate42",
}

# Someone tries to log in
username = "alice"
password = "wonderland99"

# Check BOTH the username AND password
if username in users and users[username] == password:
    print(f"✓ Welcome, {username}! You are authenticated.")
else:
    print("✗ Access denied. Wrong username or password.")'''

    print(code_block(demo_code_2))

    users = {
        "alice": "wonderland99",
        "bob": "builder123",
        "charlie": "chocolate42",
    }
    username = "alice"
    password = "wonderland99"
    if username in users and users[username] == password:
        print(code_output(f"✓ Welcome, {username}! You are authenticated."))
    else:
        print(code_output("✗ Access denied. Wrong username or password."))

    print()
    print(success(
        "Now we check TWO things:\n"
        "  1. Is this username on our list? (identification)\n"
        "  2. Does the password match? (authentication)\n"
        "  Both must be true for the person to get in!"
    ))
    wait_for_enter()

    # --- PART 5: What is a Credential? ---
    print(section_header("KEY CONCEPT: Credentials"))
    print(
        "  A CREDENTIAL is the proof you use to authenticate.\n"
        "\n"
        "  There are 3 types of credentials:\n"
        "\n"
        "  1. Something you KNOW → a password, a PIN, a secret question\n"
        '     "What\'s your password?" → "wonderland99"\n'
        "\n"
        "  2. Something you HAVE → a phone, a key card, a hardware token\n"
        '     "Enter the code from your phone" → "483921"\n'
        "\n"
        "  3. Something you ARE → fingerprint, face scan, voice\n"
        '     "Place your finger on the scanner"\n'
        "\n"
        "  In this course, we'll mostly work with passwords (type 1),\n"
        "  but real-world systems often combine multiple types.\n"
        "  That's called MULTI-FACTOR AUTHENTICATION (MFA).\n"
    )
    wait_for_enter()

    # --- PART 6: Why Not Just Use Names? ---
    print(section_header("WHY DOES THIS MATTER?"))
    print(info("Let's see what happens when someone tries to IMPERSONATE Alice:\n"))

    demo_code_3 = '''\
users = {
    "alice": "wonderland99",
    "bob": "builder123",
}

# An imposter tries to log in as Alice with the WRONG password
username = "alice"
password = "wrong_password"

if username in users and users[username] == password:
    print(f"Welcome, {username}!")
else:
    print("Access denied! Wrong username or password.")
    print("(We don't say WHICH one is wrong — that's a security tip!)")'''

    print(code_block(demo_code_3))

    username = "alice"
    password = "wrong_password"
    users = {"alice": "wonderland99", "bob": "builder123"}
    if username in users and users[username] == password:
        print(code_output(f"Welcome, {username}!"))
    else:
        print(code_output("Access denied! Wrong username or password."))
        print(code_output("(We don't say WHICH one is wrong — that's a security tip!)"))

    print()
    print(info(
        "🔒 Security Tip: Never tell the user whether the USERNAME or\n"
        "   PASSWORD was wrong. Just say 'wrong username or password'.\n"
        "   Why? If you say 'username not found', an attacker now knows\n"
        "   which usernames exist and which don't!"
    ))
    wait_for_enter()

    # --- SUMMARY ---
    print(section_header("LEVEL 1 SUMMARY"))
    print(
        "  What you learned:\n"
        "  ✓ IDENTIFICATION = claiming who you are (just a name)\n"
        "  ✓ AUTHENTICATION = proving who you are (name + password)\n"
        "  ✓ CREDENTIALS = the proof (something you know/have/are)\n"
        "  ✓ Always check BOTH username AND password\n"
        "  ✓ Never reveal which part of the login was wrong\n"
        "\n"
        "  Nightclub analogy:\n"
        "  ✓ Identification = telling the bouncer your name\n"
        "  ✓ Authentication = showing the bouncer your ID\n"
        "  ✓ The guest list with passwords = our users dictionary\n"
    )
    wait_for_enter()

    print(info(
        "Now it's YOUR turn! Time to build a login system.\n"
        "  Open the exercise file and follow the TODOs."
    ))
```

- [ ] **Step 2: Create quiz.py**

Create `lessons/level_1_authentication/quiz.py`:
```python
"""Level 1 Quiz: Authentication Basics."""

QUESTIONS = [
    {
        "question": "What is the difference between identification and authentication?",
        "options": {
            "A": "They are the same thing",
            "B": "Identification is claiming who you are; authentication is proving it",
            "C": "Authentication is claiming who you are; identification is proving it",
            "D": "Identification requires a password; authentication does not",
        },
        "answer": "B",
        "explanation": (
            "Identification is just stating your identity (like saying your name). "
            "Authentication is providing proof that you really are that person "
            "(like showing your password or ID card)."
        ),
    },
    {
        "question": "Which of these is a 'credential'?",
        "options": {
            "A": "Your username",
            "B": "Your email address",
            "C": "Your password",
            "D": "Your profile picture",
        },
        "answer": "C",
        "explanation": (
            "A credential is something that proves your identity. "
            "A password is 'something you know' — one of the three types of credentials. "
            "A username is just identification, not proof."
        ),
    },
    {
        "question": "Why should a login error message say 'wrong username or password' instead of 'wrong password'?",
        "options": {
            "A": "It's shorter to type",
            "B": "So attackers can't figure out which usernames exist",
            "C": "It doesn't matter — both are fine",
            "D": "Because passwords are always wrong",
        },
        "answer": "B",
        "explanation": (
            "If you say 'wrong password', the attacker now knows the username EXISTS. "
            "They can then focus on guessing just the password. By being vague, "
            "you don't give away any information."
        ),
    },
    {
        "question": "What does multi-factor authentication (MFA) mean?",
        "options": {
            "A": "Using a very long password",
            "B": "Logging in from multiple devices",
            "C": "Using two or more types of credentials to prove your identity",
            "D": "Having multiple user accounts",
        },
        "answer": "C",
        "explanation": (
            "MFA means combining different types of proof — for example, "
            "a password (something you know) AND a code from your phone "
            "(something you have). This makes it much harder for attackers."
        ),
    },
    {
        "question": "In our nightclub analogy, what does the guest list with passwords represent?",
        "options": {
            "A": "The bouncer",
            "B": "The wristband",
            "C": "A Python dictionary storing usernames and passwords",
            "D": "The dance floor",
        },
        "answer": "C",
        "explanation": (
            "The guest list with passwords is our Python dictionary: "
            "users = {'alice': 'password123'}. The key is the username "
            "(identification) and the value is the password (authentication)."
        ),
    },
]
```

- [ ] **Step 3: Create exercise template**

Create `lessons/level_1_authentication/exercises/exercise_1.py`:
```python
"""
EXERCISE 1: Build a Login System
=================================

YOUR TASK:
Build a simple login system using a Python dictionary.

REQUIREMENTS:
1. Create a dictionary called 'users' with at least 3 username:password pairs
2. Write a function called 'authenticate' that takes a username and password
   and returns True if both match, False otherwise
3. Write a function called 'login' that:
   - Asks the user to type their username (using input())
   - Asks the user to type their password (using input())
   - Uses the authenticate function to check if they match
   - Prints a welcome message if successful
   - Prints "Access denied. Wrong username or password." if not
   (IMPORTANT: don't reveal which one was wrong!)

HINTS:
- Use a dictionary: users = {"name": "password", ...}
- To check if a key exists: if key in dictionary
- To get a value: dictionary[key]

When you're done, run this file to test: python exercise_1.py
Then go back to the tutor and press Enter to check your work!
"""

# ============================================================
# YOUR CODE BELOW — complete the TODOs
# ============================================================

# TODO 1: Create a dictionary called 'users' with at least 3 users
# Example: users = {"alice": "password123", "bob": "secret456", ...}
users = {}


# TODO 2: Write the authenticate function
def authenticate(username, password):
    """
    Check if the username exists AND the password matches.
    Return True if both match, False otherwise.
    """
    # TODO: Replace 'pass' with your code
    pass


# TODO 3: Write the login function
def login():
    """
    Ask for username and password, then authenticate.
    Print a welcome message or an access denied message.
    """
    # TODO: Replace 'pass' with your code
    pass


# ============================================================
# This runs when you execute the file directly
# ============================================================
if __name__ == "__main__":
    print("=== Login System ===")
    login()
```

- [ ] **Step 4: Create solution**

Create `lessons/level_1_authentication/exercises/solution_1.py`:
```python
"""Solution for Exercise 1: Build a Login System."""

# Step 1: Create users dictionary with at least 3 users
users = {
    "alice": "wonderland99",
    "bob": "builder123",
    "charlie": "chocolate42",
}


# Step 2: Authenticate function
def authenticate(username, password):
    """Check if username exists and password matches."""
    if username in users and users[username] == password:
        return True
    return False


# Step 3: Login function
def login():
    """Interactive login prompt."""
    username = input("Enter your username: ")
    password = input("Enter your password: ")

    if authenticate(username, password):
        print(f"Welcome, {username}! You are authenticated.")
    else:
        print("Access denied. Wrong username or password.")


if __name__ == "__main__":
    print("=== Login System ===")
    login()
```

- [ ] **Step 5: Create exercise checker**

Create `lessons/level_1_authentication/exercises/checker_1.py`:
```python
"""Auto-checker for Level 1, Exercise 1."""

import sys
import os
from utils.checker import CheckResult

def check() -> CheckResult:
    """Check the student's exercise_1.py."""
    try:
        # Import the student's exercise file
        exercise_dir = os.path.dirname(__file__)
        sys.path.insert(0, exercise_dir)

        # Remove cached version if exists (so re-checks work)
        if "exercise_1" in sys.modules:
            del sys.modules["exercise_1"]

        import exercise_1

        hints = []

        # Check 1: users dictionary exists and has at least 3 entries
        if not hasattr(exercise_1, "users"):
            return CheckResult(
                passed=False,
                message="Could not find a 'users' variable.",
                hints=["Create a dictionary called 'users' at the top of the file."],
            )

        if not isinstance(exercise_1.users, dict):
            return CheckResult(
                passed=False,
                message="'users' should be a dictionary.",
                hints=["Use this format: users = {\"name\": \"password\", ...}"],
            )

        if len(exercise_1.users) < 3:
            hints.append("Add at least 3 username:password pairs to your users dictionary.")

        # Check 2: authenticate function works
        if not hasattr(exercise_1, "authenticate"):
            return CheckResult(
                passed=False,
                message="Could not find an 'authenticate' function.",
                hints=["Define: def authenticate(username, password):"],
            )

        # Test with a known user from their dictionary
        if exercise_1.users:
            test_user = list(exercise_1.users.keys())[0]
            test_pass = exercise_1.users[test_user]

            if exercise_1.authenticate(test_user, test_pass) is not True:
                return CheckResult(
                    passed=False,
                    message="authenticate() should return True for valid credentials.",
                    hints=[
                        "Check if username is in users AND users[username] == password",
                        "Make sure you return True, not just print something.",
                    ],
                )

            if exercise_1.authenticate(test_user, "wrong_password") is not False:
                return CheckResult(
                    passed=False,
                    message="authenticate() should return False for wrong password.",
                    hints=["Return False when the password doesn't match."],
                )

            if exercise_1.authenticate("nonexistent_user", "anything") is not False:
                return CheckResult(
                    passed=False,
                    message="authenticate() should return False for unknown username.",
                    hints=["Check if the username exists in the dictionary first."],
                )

        # Check 3: login function exists
        if not hasattr(exercise_1, "login"):
            return CheckResult(
                passed=False,
                message="Could not find a 'login' function.",
                hints=["Define: def login():"],
            )

        if hints:
            return CheckResult(passed=False, message="Almost there!", hints=hints)

        return CheckResult(
            passed=True,
            message="Excellent! Your login system works perfectly! 🎉",
        )

    except SyntaxError as e:
        return CheckResult(
            passed=False,
            message=f"Syntax error in your code: {e}",
            hints=["Check for typos, missing colons, or incorrect indentation."],
        )
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"Error while checking: {e}",
            hints=["Make sure your code runs without errors first."],
        )
    finally:
        sys.path.pop(0)
```

- [ ] **Step 6: Test Level 1 end-to-end**

```bash
cd D:/Programming/python/auth_tutor
python -c "from lessons.level_1_authentication.lesson import run_lesson; print('Lesson loads OK')"
python -c "from lessons.level_1_authentication.quiz import QUESTIONS; print(f'{len(QUESTIONS)} quiz questions loaded')"
python -c "from lessons.level_1_authentication.exercises.checker_1 import check; r = check(); print(f'Checker works: passed={r.passed}')"
```
Expected: Lesson imports, 5 questions load, checker runs (should fail since exercise is empty).

- [ ] **Step 7: Commit**

```bash
git add lessons/level_1_authentication/
git commit -m "feat: add Level 1 — authentication basics lesson, quiz, and exercise"
```

---

## Task 7: Level 2 — "Prove It" — Hashing & Secure Passwords

**Files:**
- Create: `lessons/level_2_hashing/lesson.py`
- Create: `lessons/level_2_hashing/quiz.py`
- Create: `lessons/level_2_hashing/exercises/exercise_1.py`
- Create: `lessons/level_2_hashing/exercises/solution_1.py`
- Create: `lessons/level_2_hashing/exercises/checker_1.py`

- [ ] **Step 1: Create lesson.py**

Create `lessons/level_2_hashing/lesson.py`:
```python
"""Level 2: "Prove It" — Hashing & Secure Passwords.

Teaches: Why plaintext is dangerous, hashing, salting, bcrypt.
"""

import hashlib
import os

from utils.display import (
    story_text, code_block, code_output, section_header,
    info, success, error, warning, wait_for_enter,
)


def run_lesson():
    """Run the Level 2 lesson."""

    # --- PART 1: The Story ---
    print(story_text(
        "Remember our nightclub? The bouncer has a guest list with names\n"
        "and passwords written on it. It works great!\n\n"
        "But one night, a thief breaks in and STEALS the guest list.\n"
        "Now the thief can see:\n"
        '  alice → wonderland99\n'
        '  bob → builder123\n'
        '  charlie → chocolate42\n\n'
        "The thief now knows EVERYONE'S password! And since many people\n"
        "use the same password everywhere, the thief can log into their\n"
        "email, bank, social media... everything!\n\n"
        "This is exactly what happens when a website stores passwords\n"
        "in PLAIN TEXT and gets hacked. We need a better way."
    ))
    wait_for_enter()

    # --- PART 2: Code Demo — The Problem with Plaintext ---
    print(section_header("CODE DEMO: The Plaintext Problem"))
    print(info("Here's what a stolen database looks like with plaintext passwords:\n"))

    demo_code = '''\
# THIS IS DANGEROUS — never store passwords like this!
stolen_database = {
    "alice": "wonderland99",
    "bob": "builder123",
    "charlie": "chocolate42",
}

# The thief can read every password instantly
for username, password in stolen_database.items():
    print(f"  {username}'s password is: {password}")'''

    print(code_block(demo_code))

    stolen_database = {
        "alice": "wonderland99",
        "bob": "builder123",
        "charlie": "chocolate42",
    }
    for username, password in stolen_database.items():
        print(code_output(f"  {username}'s password is: {password}"))

    print()
    print(error("Every password is exposed! This is a catastrophe."))
    wait_for_enter()

    # --- PART 3: What is Hashing? ---
    print(section_header("KEY CONCEPT: What is Hashing?"))
    print(
        "  HASHING is a one-way transformation.\n"
        "  You put data IN, and you get a fixed-size scrambled string OUT.\n"
        "\n"
        "  🔑 Key properties of hashing:\n"
        "  1. ONE-WAY: You can't reverse it (can't get password from hash)\n"
        "  2. CONSISTENT: Same input ALWAYS gives same output\n"
        "  3. FIXED SIZE: Output is always the same length\n"
        "  4. UNIQUE-ISH: Different inputs give different outputs (usually)\n"
        "\n"
        "  Think of it like a paper shredder:\n"
        '  📄 "wonderland99" → 🔪 SHREDDER → 📊 "a3f2b8c9d1e4..."\n'
        "\n"
        "  You can always shred the same paper the same way,\n"
        "  but you can NEVER un-shred it back to the original!\n"
    )
    wait_for_enter()

    # --- PART 4: Code Demo — Hashing with hashlib ---
    print(section_header("CODE DEMO: Hashing a Password"))
    print(info("Let's hash a password using Python's built-in hashlib:\n"))

    demo_code_2 = '''\
import hashlib

# Hash a password using SHA-256
password = "wonderland99"
hashed = hashlib.sha256(password.encode()).hexdigest()
print(f"Password:  {password}")
print(f"SHA-256:   {hashed}")

# Hash it again — same input = same output!
hashed_again = hashlib.sha256(password.encode()).hexdigest()
print(f"Same hash? {hashed == hashed_again}")'''

    print(code_block(demo_code_2))

    password = "wonderland99"
    hashed = hashlib.sha256(password.encode()).hexdigest()
    print(code_output(f"Password:  {password}"))
    print(code_output(f"SHA-256:   {hashed}"))
    hashed_again = hashlib.sha256(password.encode()).hexdigest()
    print(code_output(f"Same hash? {hashed == hashed_again}"))

    print()
    print(info(
        "Notice:\n"
        "  - The hash looks like random letters and numbers\n"
        "  - It's always 64 characters long (SHA-256 = 256 bits = 64 hex chars)\n"
        "  - Hashing the same password twice gives the EXACT same hash\n"
        "  - You CANNOT reverse this to get 'wonderland99' back!"
    ))
    wait_for_enter()

    # --- PART 5: Code Demo — Secure Database ---
    print(section_header("CODE DEMO: A Secure Database"))
    print(info("Now if a thief steals THIS database, they see only hashes:\n"))

    demo_code_3 = '''\
import hashlib

# Store HASHED passwords instead of plaintext
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

secure_database = {
    "alice": hash_password("wonderland99"),
    "bob": hash_password("builder123"),
    "charlie": hash_password("chocolate42"),
}

# What the thief sees now:
for username, hashed_pw in secure_database.items():
    print(f"  {username} → {hashed_pw[:20]}...")'''

    print(code_block(demo_code_3))

    def hash_password(pw):
        return hashlib.sha256(pw.encode()).hexdigest()

    secure_database = {
        "alice": hash_password("wonderland99"),
        "bob": hash_password("builder123"),
        "charlie": hash_password("chocolate42"),
    }
    for username, hashed_pw in secure_database.items():
        print(code_output(f"  {username} → {hashed_pw[:20]}..."))

    print()
    print(success(
        "Now the thief can't read the passwords!\n"
        "  They'd have to try every possible password and hash each one\n"
        "  to find a match. That takes a VERY long time."
    ))
    wait_for_enter()

    # --- PART 6: Verifying a Login with Hashes ---
    print(section_header("CODE DEMO: Logging In with Hashes"))
    print(info("How do we check a password if we only stored the hash?\n"))

    demo_code_4 = '''\
import hashlib

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Our secure database
secure_db = {"alice": hash_password("wonderland99")}

# When Alice tries to log in:
attempt = "wonderland99"
attempt_hash = hash_password(attempt)

# Compare the HASHES, not the passwords!
if attempt_hash == secure_db["alice"]:
    print("✓ Login successful!")
else:
    print("✗ Wrong password!")'''

    print(code_block(demo_code_4))

    secure_db = {"alice": hash_password("wonderland99")}
    attempt = "wonderland99"
    attempt_hash = hash_password(attempt)
    if attempt_hash == secure_db["alice"]:
        print(code_output("✓ Login successful!"))
    else:
        print(code_output("✗ Wrong password!"))

    print()
    print(info(
        "The trick: we NEVER store the real password.\n"
        "  We store the hash, and when someone logs in, we hash\n"
        "  what they typed and compare the TWO HASHES.\n"
        "  Same hash = same password = access granted!"
    ))
    wait_for_enter()

    # --- PART 7: The Salt ---
    print(section_header("KEY CONCEPT: Salting"))
    print(
        "  There's still a problem. What if two users have the SAME password?\n"
        "\n"
        '  alice → hash("password123") → abc123...\n'
        '  bob   → hash("password123") → abc123...  ← SAME HASH!\n'
        "\n"
        "  An attacker can see they have the same password!\n"
        "  Even worse: attackers have pre-computed tables of common\n"
        "  password hashes (called RAINBOW TABLES).\n"
        "\n"
        "  The fix: add a SALT — a random string unique to each user.\n"
        "\n"
        '  alice → hash("RANDOM_SALT_1" + "password123") → xyz789...\n'
        '  bob   → hash("RANDOM_SALT_2" + "password123") → def456...\n'
        "\n"
        "  Now identical passwords produce DIFFERENT hashes!\n"
        "\n"
        "  Analogy: The salt is like a unique stamp on each letter\n"
        "  before you shred it. Two identical letters with different\n"
        "  stamps produce completely different shredded output.\n"
    )
    wait_for_enter()

    # --- PART 8: Code Demo — Salting ---
    print(section_header("CODE DEMO: Hashing with Salt"))

    demo_code_5 = '''\
import hashlib
import os

def hash_with_salt(password):
    # Generate a random 16-byte salt
    salt = os.urandom(16)
    # Combine salt + password, then hash
    hashed = hashlib.sha256(salt + password.encode()).hexdigest()
    # Return BOTH the salt and hash (we need the salt to verify later!)
    return salt.hex(), hashed

def verify_with_salt(password, stored_salt, stored_hash):
    # Re-create the hash using the same salt
    salt_bytes = bytes.fromhex(stored_salt)
    hashed = hashlib.sha256(salt_bytes + password.encode()).hexdigest()
    return hashed == stored_hash

# Same password, different salts = different hashes!
salt1, hash1 = hash_with_salt("password123")
salt2, hash2 = hash_with_salt("password123")
print(f"Hash 1: {hash1[:20]}...")
print(f"Hash 2: {hash2[:20]}...")
print(f"Same?   {hash1 == hash2}")  # False!'''

    print(code_block(demo_code_5))

    def hash_with_salt(pw):
        salt = os.urandom(16)
        hashed = hashlib.sha256(salt + pw.encode()).hexdigest()
        return salt.hex(), hashed

    salt1, hash1 = hash_with_salt("password123")
    salt2, hash2 = hash_with_salt("password123")
    print(code_output(f"Hash 1: {hash1[:20]}..."))
    print(code_output(f"Hash 2: {hash2[:20]}..."))
    print(code_output(f"Same?   {hash1 == hash2}"))

    print()
    print(success(
        "Even though both passwords are 'password123', the hashes\n"
        "  are completely different because each has its own random salt!"
    ))
    wait_for_enter()

    # --- PART 9: Why Not MD5/SHA-256 for Passwords? ---
    print(section_header("KEY CONCEPT: Use bcrypt, Not SHA-256"))
    print(
        "  SHA-256 is fast — and for passwords, FAST IS BAD.\n"
        "\n"
        "  Why? An attacker can try BILLIONS of hashes per second.\n"
        "  They'd crack 'password123' in under a second!\n"
        "\n"
        "  bcrypt is designed to be SLOW on purpose.\n"
        "  It has a 'work factor' that makes it take longer to compute.\n"
        "  This means:\n"
        "  - For a user logging in: 0.1 seconds (barely noticeable)\n"
        "  - For an attacker trying millions: YEARS instead of seconds\n"
        "\n"
        "  bcrypt also handles salting automatically!\n"
        "  You don't have to manage salts yourself.\n"
        "\n"
        "  Rule of thumb:\n"
        "  ✗ MD5 — NEVER use for passwords (broken)\n"
        "  ✗ SHA-256 — too fast for passwords (use for other things)\n"
        "  ✓ bcrypt — designed for passwords (slow + auto-salt)\n"
    )
    wait_for_enter()

    # --- SUMMARY ---
    print(section_header("LEVEL 2 SUMMARY"))
    print(
        "  What you learned:\n"
        "  ✓ Plaintext passwords are NEVER safe to store\n"
        "  ✓ HASHING is a one-way transformation (can't reverse it)\n"
        "  ✓ Same input → same hash (that's how we verify passwords)\n"
        "  ✓ SALTING adds randomness so identical passwords differ\n"
        "  ✓ Use bcrypt for passwords (slow = secure)\n"
        "  ✓ Never use MD5 or bare SHA-256 for password storage\n"
        "\n"
        "  Nightclub analogy:\n"
        "  ✓ Plaintext = guest list anyone can read if stolen\n"
        "  ✓ Hashing = shredding the passwords on the list\n"
        "  ✓ Salt = unique stamp on each entry before shredding\n"
    )
    wait_for_enter()

    print(info(
        "Now it's YOUR turn! Convert the Level 1 login system to use hashes.\n"
        "  Open the exercise file and follow the TODOs."
    ))
```

- [ ] **Step 2: Create quiz.py**

Create `lessons/level_2_hashing/quiz.py`:
```python
"""Level 2 Quiz: Hashing & Passwords."""

QUESTIONS = [
    {
        "question": "What does 'one-way' mean when we say hashing is a one-way function?",
        "options": {
            "A": "You can only hash a password once",
            "B": "You can turn a password into a hash, but you can't turn a hash back into a password",
            "C": "The hash only works in one direction of the alphabet",
            "D": "You can only send hashes over the network in one direction",
        },
        "answer": "B",
        "explanation": (
            "One-way means the process cannot be reversed. You can hash 'password123' "
            "into 'a3f2b8...', but there's no way to compute 'password123' from 'a3f2b8...'. "
            "That's what makes it safe — even if someone steals the hash, they can't get the password."
        ),
    },
    {
        "question": "What is a 'salt' in password hashing?",
        "options": {
            "A": "A secret key shared between all users",
            "B": "A random string unique to each user, added before hashing",
            "C": "An extra password the user has to remember",
            "D": "The name of a hashing algorithm",
        },
        "answer": "B",
        "explanation": (
            "A salt is a random string generated for EACH user. It's added to their "
            "password before hashing. This means two users with the same password "
            "will have completely different hashes."
        ),
    },
    {
        "question": "Why is SHA-256 NOT recommended for password hashing?",
        "options": {
            "A": "It produces hashes that are too long",
            "B": "It's broken and produces wrong results",
            "C": "It's too fast — attackers can try billions of guesses per second",
            "D": "It doesn't work with Python",
        },
        "answer": "C",
        "explanation": (
            "SHA-256 is designed to be FAST, which is great for file checksums but "
            "terrible for passwords. An attacker with a powerful computer can try "
            "billions of SHA-256 hashes per second. bcrypt is intentionally SLOW, "
            "making brute-force attacks impractical."
        ),
    },
    {
        "question": "How do you verify a password if you only stored the hash?",
        "options": {
            "A": "Reverse the hash to get the original password and compare",
            "B": "Hash the attempt and compare it to the stored hash",
            "C": "Ask the user to type their hash instead of their password",
            "D": "You can't — you need to store the plaintext password too",
        },
        "answer": "B",
        "explanation": (
            "When a user logs in, you hash the password they typed using the same "
            "algorithm and salt. If the resulting hash matches the stored hash, "
            "the password is correct. You NEVER need to reverse the hash."
        ),
    },
    {
        "question": "What is a rainbow table attack?",
        "options": {
            "A": "An attack that uses colorful graphics to confuse users",
            "B": "A pre-computed table of common passwords and their hashes",
            "C": "An attack that targets rainbow-colored websites",
            "D": "A type of denial-of-service attack",
        },
        "answer": "B",
        "explanation": (
            "Attackers pre-compute hashes for millions of common passwords and "
            "store them in a table. When they steal hashed passwords, they just "
            "look up the hash in the table. Salting defeats this because each "
            "user's hash is different even for the same password."
        ),
    },
]
```

- [ ] **Step 3: Create exercise template**

Create `lessons/level_2_hashing/exercises/exercise_1.py`:
```python
"""
EXERCISE 2: Secure Password Storage with Hashing
==================================================

YOUR TASK:
Convert the Level 1 login system to use HASHED passwords
instead of storing them in plain text.

REQUIREMENTS:
1. Write a function called 'hash_password' that takes a password string
   and returns its SHA-256 hash as a hex string
2. Create a dictionary called 'users' where the passwords are HASHED
   (use your hash_password function to hash them)
3. Write a function called 'verify_password' that takes a password attempt
   and a stored hash, and returns True if they match
4. Write a function called 'authenticate' that takes username and password,
   hashes the password attempt, and checks against the stored hash

HINTS:
- import hashlib
- hashlib.sha256(text.encode()).hexdigest() gives you the hash
- .encode() converts a string to bytes (hashlib needs bytes)
- Compare the HASH of the attempt with the stored hash

When you're done, run this file to test it!
"""

import hashlib

# ============================================================
# YOUR CODE BELOW — complete the TODOs
# ============================================================

# TODO 1: Write the hash_password function
def hash_password(password):
    """
    Take a password string, return its SHA-256 hash as a hex string.
    """
    # TODO: Replace 'pass' with your code
    pass


# TODO 2: Create users dictionary with HASHED passwords
# Use hash_password() to hash each password before storing
# Example: "alice": hash_password("wonderland99")
users = {}


# TODO 3: Write the verify_password function
def verify_password(password_attempt, stored_hash):
    """
    Hash the attempt and compare with the stored hash.
    Return True if they match, False otherwise.
    """
    # TODO: Replace 'pass' with your code
    pass


# TODO 4: Write the authenticate function
def authenticate(username, password):
    """
    Check if username exists and password hash matches stored hash.
    Return True if authenticated, False otherwise.
    """
    # TODO: Replace 'pass' with your code
    pass


# ============================================================
# Test your code
# ============================================================
if __name__ == "__main__":
    print("=== Secure Login System ===")
    print()

    # Test hashing
    if hash_password:
        test_hash = hash_password("test")
        print(f"Hash of 'test': {test_hash}")
        print(f"Same hash again: {hash_password('test')}")
        print(f"Hashes match: {test_hash == hash_password('test')}")
    print()

    # Test login
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    if authenticate(username, password):
        print(f"Welcome, {username}!")
    else:
        print("Access denied. Wrong username or password.")
```

- [ ] **Step 4: Create solution**

Create `lessons/level_2_hashing/exercises/solution_1.py`:
```python
"""Solution for Exercise 2: Secure Password Storage."""

import hashlib


def hash_password(password):
    """Hash a password using SHA-256."""
    return hashlib.sha256(password.encode()).hexdigest()


users = {
    "alice": hash_password("wonderland99"),
    "bob": hash_password("builder123"),
    "charlie": hash_password("chocolate42"),
}


def verify_password(password_attempt, stored_hash):
    """Hash the attempt and compare with stored hash."""
    return hash_password(password_attempt) == stored_hash


def authenticate(username, password):
    """Check username exists and password hash matches."""
    if username in users:
        return verify_password(password, users[username])
    return False


if __name__ == "__main__":
    print("=== Secure Login System ===")
    username = input("Enter your username: ")
    password = input("Enter your password: ")
    if authenticate(username, password):
        print(f"Welcome, {username}!")
    else:
        print("Access denied. Wrong username or password.")
```

- [ ] **Step 5: Create checker**

Create `lessons/level_2_hashing/exercises/checker_1.py`:
```python
"""Auto-checker for Level 2, Exercise 1."""

import sys
import os
import hashlib
from utils.checker import CheckResult


def check() -> CheckResult:
    """Check the student's exercise_1.py for Level 2."""
    try:
        exercise_dir = os.path.dirname(__file__)
        sys.path.insert(0, exercise_dir)
        if "exercise_1" in sys.modules:
            del sys.modules["exercise_1"]

        import exercise_1

        # Check 1: hash_password function exists and works
        if not hasattr(exercise_1, "hash_password"):
            return CheckResult(
                passed=False,
                message="Could not find a 'hash_password' function.",
                hints=["Define: def hash_password(password):"],
            )

        test_hash = exercise_1.hash_password("test123")
        expected_hash = hashlib.sha256("test123".encode()).hexdigest()
        if test_hash != expected_hash:
            return CheckResult(
                passed=False,
                message="hash_password() doesn't return the correct SHA-256 hash.",
                hints=[
                    "Use: hashlib.sha256(password.encode()).hexdigest()",
                    f"Expected hash of 'test123': {expected_hash[:20]}...",
                    f"Your hash of 'test123':     {str(test_hash)[:20]}...",
                ],
            )

        # Check consistency
        if exercise_1.hash_password("test123") != exercise_1.hash_password("test123"):
            return CheckResult(
                passed=False,
                message="hash_password() should return the same hash for the same input.",
                hints=["Don't add random salt — just use plain SHA-256 for this exercise."],
            )

        # Check 2: users dictionary has hashed passwords
        if not hasattr(exercise_1, "users"):
            return CheckResult(
                passed=False,
                message="Could not find a 'users' dictionary.",
                hints=["Create: users = {'alice': hash_password('wonderland99'), ...}"],
            )

        if len(exercise_1.users) < 3:
            return CheckResult(
                passed=False,
                message="users dictionary should have at least 3 entries.",
                hints=["Add at least 3 username:hashed_password pairs."],
            )

        # Check that passwords are actually hashed (not plaintext)
        for username, stored_pw in exercise_1.users.items():
            if len(stored_pw) != 64 or not all(c in "0123456789abcdef" for c in stored_pw):
                return CheckResult(
                    passed=False,
                    message=f"Password for '{username}' doesn't look like a SHA-256 hash.",
                    hints=[
                        "Make sure you're storing hash_password('...'), not the plaintext.",
                        "A SHA-256 hash is always 64 hex characters.",
                    ],
                )

        # Check 3: verify_password function
        if not hasattr(exercise_1, "verify_password"):
            return CheckResult(
                passed=False,
                message="Could not find a 'verify_password' function.",
                hints=["Define: def verify_password(password_attempt, stored_hash):"],
            )

        test_stored = hashlib.sha256("mypassword".encode()).hexdigest()
        if exercise_1.verify_password("mypassword", test_stored) is not True:
            return CheckResult(
                passed=False,
                message="verify_password() should return True when password matches.",
                hints=["Hash the attempt and compare: hash_password(attempt) == stored_hash"],
            )

        if exercise_1.verify_password("wrongpassword", test_stored) is not False:
            return CheckResult(
                passed=False,
                message="verify_password() should return False when password doesn't match.",
                hints=["Different passwords produce different hashes."],
            )

        # Check 4: authenticate function
        if not hasattr(exercise_1, "authenticate"):
            return CheckResult(
                passed=False,
                message="Could not find an 'authenticate' function.",
                hints=["Define: def authenticate(username, password):"],
            )

        first_user = list(exercise_1.users.keys())[0]
        # We don't know the plaintext password, so test with a known hash
        if exercise_1.authenticate("nonexistent_user_xyz", "anything") is not False:
            return CheckResult(
                passed=False,
                message="authenticate() should return False for unknown users.",
                hints=["Check if the username exists in users first."],
            )

        return CheckResult(
            passed=True,
            message="Your hashed login system works! No more plaintext passwords! 🔐",
        )

    except SyntaxError as e:
        return CheckResult(
            passed=False,
            message=f"Syntax error in your code: {e}",
            hints=["Check for typos, missing colons, or incorrect indentation."],
        )
    except Exception as e:
        return CheckResult(
            passed=False,
            message=f"Error while checking: {e}",
            hints=["Make sure your code runs without errors. Did you import hashlib?"],
        )
    finally:
        sys.path.pop(0)
```

- [ ] **Step 6: Test Level 2 loads correctly**

```bash
python -c "from lessons.level_2_hashing.lesson import run_lesson; print('Level 2 lesson loads OK')"
python -c "from lessons.level_2_hashing.quiz import QUESTIONS; print(f'{len(QUESTIONS)} questions')"
python -c "from lessons.level_2_hashing.exercises.checker_1 import check; r = check(); print(f'Checker: passed={r.passed}')"
```

- [ ] **Step 7: Commit**

```bash
git add lessons/level_2_hashing/
git commit -m "feat: add Level 2 — hashing and secure passwords"
```

---

## Task 8: Level 3 — "Remember Me" — Sessions & Tokens

**Files:**
- Create: `lessons/level_3_sessions/lesson.py`
- Create: `lessons/level_3_sessions/quiz.py`
- Create: `lessons/level_3_sessions/exercises/exercise_1.py`
- Create: `lessons/level_3_sessions/exercises/solution_1.py`
- Create: `lessons/level_3_sessions/exercises/checker_1.py`

- [ ] **Step 1: Create lesson.py**

Create `lessons/level_3_sessions/lesson.py`:
```python
"""Level 3: "Remember Me" — Sessions & Tokens.

Teaches: Sessions, session IDs, tokens, expiration.
"""

import secrets
import time

from utils.display import (
    story_text, code_block, code_output, section_header,
    info, success, error, warning, wait_for_enter,
)


def run_lesson():
    """Run the Level 3 lesson."""

    # --- PART 1: The Story ---
    print(story_text(
        "Back at our nightclub, the bouncer checks your ID at the door.\n"
        "You're authenticated — you're in!\n\n"
        "But now you walk to the bar. The bartender asks: 'Who are you?'\n"
        "You walk to the dance floor. Security asks: 'Who are you?'\n"
        "You go to the bathroom. A guard asks: 'Who are you?'\n\n"
        "Imagine having to show your ID at EVERY. SINGLE. PLACE.\n"
        "That would be exhausting!\n\n"
        "The solution? When you enter, the bouncer gives you a WRISTBAND.\n"
        "Now everyone inside just checks your wristband — quick and easy.\n"
        "No need to show your ID again until the wristband expires.\n\n"
        "That wristband is what we call a SESSION TOKEN."
    ))
    wait_for_enter()

    # --- PART 2: Code Demo — The Problem ---
    print(section_header("CODE DEMO: The Problem Without Sessions"))
    print(info("Without sessions, every action requires re-authentication:\n"))

    demo_code = '''\
# Without sessions — authenticate EVERY time
def check_email(username, password):
    if authenticate(username, password):
        return "Here are your emails..."
    return "Access denied!"

def send_email(username, password):
    if authenticate(username, password):
        return "Email sent!"
    return "Access denied!"

def view_profile(username, password):
    if authenticate(username, password):
        return "Here's your profile..."
    return "Access denied!"

# The user has to type their password for EVERYTHING
# That's annoying AND insecure (password sent many times)'''

    print(code_block(demo_code))
    print(warning(
        "Every function needs the password. The user types it constantly.\n"
        "  And each time, the password is sent over the network — risky!"
    ))
    wait_for_enter()

    # --- PART 3: What is a Session? ---
    print(section_header("KEY CONCEPT: Sessions"))
    print(
        "  A SESSION is a temporary connection between you and a system.\n"
        "\n"
        "  When you log in:\n"
        "  1. You prove your identity (username + password)\n"
        "  2. The system creates a SESSION and gives you a SESSION TOKEN\n"
        "  3. For future actions, you show the token instead of your password\n"
        "  4. When you log out (or the session expires), the token is destroyed\n"
        "\n"
        "  It's exactly like the nightclub wristband:\n"
        "  1. Show ID at the door (log in)\n"
        "  2. Get a wristband (session token)\n"
        "  3. Staff check wristband, not ID (use token)\n"
        "  4. Wristband removed when you leave / club closes (session ends)\n"
    )
    wait_for_enter()

    # --- PART 4: Code Demo — Session Tokens ---
    print(section_header("CODE DEMO: Creating Session Tokens"))
    print(info("Let's build a simple session system:\n"))

    demo_code_2 = '''\
import secrets
import time

# Active sessions: token -> {user, created_at, expires_at}
sessions = {}

def create_session(username, duration=3600):
    """Create a session token. Default: expires in 1 hour."""
    token = secrets.token_hex(32)  # Random 64-char hex string
    sessions[token] = {
        "username": username,
        "created_at": time.time(),
        "expires_at": time.time() + duration,
    }
    return token

# Alice logs in and gets a token
token = create_session("alice")
print(f"Alice's session token: {token[:20]}...")
print(f"Session data: {sessions[token]}")'''

    print(code_block(demo_code_2))

    sessions = {}

    def create_session(username, duration=3600):
        token = secrets.token_hex(32)
        sessions[token] = {
            "username": username,
            "created_at": time.time(),
            "expires_at": time.time() + duration,
        }
        return token

    token = create_session("alice")
    print(code_output(f"Alice's session token: {token[:20]}..."))
    print(code_output(f"Session data: username=alice, expires in 3600 seconds"))
    wait_for_enter()

    # --- PART 5: Validating Tokens ---
    print(section_header("CODE DEMO: Validating Tokens"))

    demo_code_3 = '''\
def validate_session(token):
    """Check if a session token is valid and not expired."""
    if token not in sessions:
        return None  # Token doesn't exist

    session = sessions[token]
    if time.time() > session["expires_at"]:
        # Session has expired — delete it
        del sessions[token]
        return None

    return session["username"]  # Return who this token belongs to

# Test with Alice's token
user = validate_session(token)
print(f"Token belongs to: {user}")  # "alice"

# Test with a fake token
fake_user = validate_session("fake_token_123")
print(f"Fake token result: {fake_user}")  # None'''

    print(code_block(demo_code_3))

    def validate_session(tok):
        if tok not in sessions:
            return None
        session = sessions[tok]
        if time.time() > session["expires_at"]:
            del sessions[tok]
            return None
        return session["username"]

    user = validate_session(token)
    print(code_output(f"Token belongs to: {user}"))
    fake_user = validate_session("fake_token_123")
    print(code_output(f"Fake token result: {fake_user}"))
    wait_for_enter()

    # --- PART 6: Why Tokens Expire ---
    print(section_header("KEY CONCEPT: Why Sessions Expire"))
    print(
        "  Sessions expire for SECURITY reasons:\n"
        "\n"
        "  1. STOLEN TOKENS: If someone steals your token (like a thief\n"
        "     copying your wristband), the damage is limited to the\n"
        "     session duration. After it expires, the stolen token is useless.\n"
        "\n"
        "  2. FORGOTTEN LOGOUTS: If you forget to log out of a public\n"
        "     computer, the session expires automatically.\n"
        "\n"
        "  3. RESOURCE MANAGEMENT: Old sessions take up memory.\n"
        "     Expiring them keeps the system clean.\n"
        "\n"
        "  Typical expiration times:\n"
        "  - Bank websites: 5-15 minutes (very sensitive)\n"
        "  - Social media: days to weeks (less sensitive)\n"
        "  - 'Remember me' checkbox: up to 30 days\n"
    )
    wait_for_enter()

    # --- PART 7: Revoking Sessions ---
    print(section_header("CODE DEMO: Logging Out (Revoking Sessions)"))

    demo_code_4 = '''\
def logout(token):
    """Destroy a session (log out)."""
    if token in sessions:
        del sessions[token]
        return True
    return False

# Alice logs out
print(f"Before logout: {validate_session(token)}")
logout(token)
print(f"After logout:  {validate_session(token)}")'''

    print(code_block(demo_code_4))

    def logout(tok):
        if tok in sessions:
            del sessions[tok]
            return True
        return False

    # Recreate for demo
    token = create_session("alice")
    print(code_output(f"Before logout: {validate_session(token)}"))
    logout(token)
    print(code_output(f"After logout:  {validate_session(token)}"))
    wait_for_enter()

    # --- SUMMARY ---
    print(section_header("LEVEL 3 SUMMARY"))
    print(
        "  What you learned:\n"
        "  ✓ SESSIONS let users stay logged in without re-entering passwords\n"
        "  ✓ A SESSION TOKEN is a random string that identifies your session\n"
        "  ✓ secrets.token_hex() generates secure random tokens\n"
        "  ✓ Sessions EXPIRE for security (limits damage from stolen tokens)\n"
        "  ✓ LOGOUT = destroying/revoking the session token\n"
        "\n"
        "  Nightclub analogy:\n"
        "  ✓ Logging in = showing ID at the door\n"
        "  ✓ Session token = the wristband you get\n"
        "  ✓ Using the token = staff checking your wristband\n"
        "  ✓ Expiration = the club closing / wristband being removed\n"
    )
    wait_for_enter()

    print(info(
        "Now it's YOUR turn! Build a session manager.\n"
        "  Open the exercise file and follow the TODOs."
    ))
```

- [ ] **Step 2: Create quiz.py**

Create `lessons/level_3_sessions/quiz.py`:
```python
"""Level 3 Quiz: Sessions & Tokens."""

QUESTIONS = [
    {
        "question": "Why do we use session tokens instead of sending the password with every request?",
        "options": {
            "A": "Tokens are easier to remember than passwords",
            "B": "Sending passwords repeatedly is risky and annoying for users",
            "C": "Tokens are more colorful than passwords",
            "D": "Passwords can only be used once",
        },
        "answer": "B",
        "explanation": (
            "Every time a password is sent over the network, it could be intercepted. "
            "Session tokens are temporary and can be revoked, so they're much safer "
            "for repeated use. Plus, users don't have to keep typing their password."
        ),
    },
    {
        "question": "What happens when a session token expires?",
        "options": {
            "A": "The user's account is deleted",
            "B": "The token becomes invalid and the user must log in again",
            "C": "The token automatically renews itself",
            "D": "Nothing — expired tokens still work",
        },
        "answer": "B",
        "explanation": (
            "When a session expires, the token is no longer valid. The user needs "
            "to authenticate again (log in with username/password) to get a new "
            "session token. This limits the damage if a token is stolen."
        ),
    },
    {
        "question": "If someone steals your session token, what can they do?",
        "options": {
            "A": "Nothing — tokens are encrypted",
            "B": "Change your password permanently",
            "C": "Pretend to be you until the session expires or you log out",
            "D": "Access your account forever",
        },
        "answer": "C",
        "explanation": (
            "A stolen session token lets the thief impersonate you for as long as "
            "the session is valid. That's why sessions expire and why logging out "
            "(destroying the token) is important. It's like someone copying your "
            "wristband — it works until the club closes."
        ),
    },
    {
        "question": "What Python module do we use to generate secure random tokens?",
        "options": {
            "A": "random",
            "B": "secrets",
            "C": "hashlib",
            "D": "os",
        },
        "answer": "B",
        "explanation": (
            "The 'secrets' module is designed for generating secure random data "
            "like tokens and passwords. The 'random' module is NOT secure — it's "
            "predictable and should only be used for games and simulations, "
            "never for security-sensitive code."
        ),
    },
]
```

- [ ] **Step 3: Create exercise template**

Create `lessons/level_3_sessions/exercises/exercise_1.py`:
```python
"""
EXERCISE 3: Build a Session Manager
=====================================

YOUR TASK:
Build a SessionManager class that handles creating, validating,
and revoking user sessions.

REQUIREMENTS:
1. Create a class called 'SessionManager'
2. The __init__ method should set up an empty sessions dictionary
3. Write a method 'create_session(username)' that:
   - Generates a random token using secrets.token_hex(32)
   - Stores it with the username and expiration time (30 seconds from now)
   - Returns the token
4. Write a method 'validate_session(token)' that:
   - Returns the username if the token is valid and not expired
   - Returns None if the token doesn't exist or is expired
   - Deletes expired tokens when found
5. Write a method 'revoke_session(token)' that:
   - Deletes the session if it exists
   - Returns True if deleted, False if not found

HINTS:
- import secrets, time
- secrets.token_hex(32) generates a 64-character random hex string
- time.time() gives the current time in seconds
- To expire in 30 seconds: time.time() + 30

When you're done, run this file to test it!
"""

import secrets
import time

# ============================================================
# YOUR CODE BELOW
# ============================================================

class SessionManager:
    def __init__(self):
        # TODO: Initialize an empty dictionary to store sessions
        pass

    def create_session(self, username, duration=30):
        """
        Create a new session for the given username.
        Return the session token.
        """
        # TODO: Generate token, store session data, return token
        pass

    def validate_session(self, token):
        """
        Check if a token is valid and not expired.
        Return the username if valid, None otherwise.
        Delete expired sessions when found.
        """
        # TODO: Check token exists, check expiration, return username or None
        pass

    def revoke_session(self, token):
        """
        Delete a session (logout).
        Return True if session was deleted, False if not found.
        """
        # TODO: Delete the session if it exists
        pass


# ============================================================
# Test your code
# ============================================================
if __name__ == "__main__":
    print("=== Session Manager Test ===\n")
    manager = SessionManager()

    # Test creating a session
    token = manager.create_session("alice")
    print(f"Created session for alice: {token[:20]}...")

    # Test validating
    user = manager.validate_session(token)
    print(f"Token belongs to: {user}")

    # Test with fake token
    fake = manager.validate_session("fake_token")
    print(f"Fake token result: {fake}")

    # Test revoking
    result = manager.revoke_session(token)
    print(f"Revoked: {result}")
    print(f"After revoke: {manager.validate_session(token)}")
```

- [ ] **Step 4: Create solution**

Create `lessons/level_3_sessions/exercises/solution_1.py`:
```python
"""Solution for Exercise 3: Session Manager."""

import secrets
import time


class SessionManager:
    def __init__(self):
        self.sessions = {}

    def create_session(self, username, duration=30):
        """Create a new session for the given username."""
        token = secrets.token_hex(32)
        self.sessions[token] = {
            "username": username,
            "created_at": time.time(),
            "expires_at": time.time() + duration,
        }
        return token

    def validate_session(self, token):
        """Check if a token is valid and not expired."""
        if token not in self.sessions:
            return None
        session = self.sessions[token]
        if time.time() > session["expires_at"]:
            del self.sessions[token]
            return None
        return session["username"]

    def revoke_session(self, token):
        """Delete a session (logout)."""
        if token in self.sessions:
            del self.sessions[token]
            return True
        return False


if __name__ == "__main__":
    print("=== Session Manager Test ===\n")
    manager = SessionManager()
    token = manager.create_session("alice")
    print(f"Created session for alice: {token[:20]}...")
    print(f"Token belongs to: {manager.validate_session(token)}")
    print(f"Fake token: {manager.validate_session('fake')}")
    manager.revoke_session(token)
    print(f"After revoke: {manager.validate_session(token)}")
```

- [ ] **Step 5: Create checker**

Create `lessons/level_3_sessions/exercises/checker_1.py`:
```python
"""Auto-checker for Level 3, Exercise 1."""

import sys
import os
import time
from utils.checker import CheckResult


def check() -> CheckResult:
    """Check the student's SessionManager."""
    try:
        exercise_dir = os.path.dirname(__file__)
        sys.path.insert(0, exercise_dir)
        if "exercise_1" in sys.modules:
            del sys.modules["exercise_1"]

        import exercise_1

        # Check class exists
        if not hasattr(exercise_1, "SessionManager"):
            return CheckResult(
                passed=False,
                message="Could not find a 'SessionManager' class.",
                hints=["Define: class SessionManager:"],
            )

        manager = exercise_1.SessionManager()

        # Check sessions dict exists
        if not hasattr(manager, "sessions"):
            return CheckResult(
                passed=False,
                message="SessionManager should have a 'sessions' attribute.",
                hints=["In __init__, set: self.sessions = {}"],
            )

        # Check create_session
        token = manager.create_session("testuser")
        if not token or not isinstance(token, str):
            return CheckResult(
                passed=False,
                message="create_session() should return a string token.",
                hints=["Use: token = secrets.token_hex(32) and return it."],
            )

        if len(token) < 10:
            return CheckResult(
                passed=False,
                message="Token is too short. Use secrets.token_hex(32).",
                hints=["secrets.token_hex(32) produces a 64-character token."],
            )

        # Check validate_session
        user = manager.validate_session(token)
        if user != "testuser":
            return CheckResult(
                passed=False,
                message="validate_session() should return the username for a valid token.",
                hints=["Return self.sessions[token]['username'] if valid."],
            )

        none_result = manager.validate_session("nonexistent_token")
        if none_result is not None:
            return CheckResult(
                passed=False,
                message="validate_session() should return None for unknown tokens.",
                hints=["Check: if token not in self.sessions: return None"],
            )

        # Check revoke_session
        revoke_result = manager.revoke_session(token)
        if revoke_result is not True:
            return CheckResult(
                passed=False,
                message="revoke_session() should return True when session is deleted.",
                hints=["Delete the session and return True."],
            )

        after_revoke = manager.validate_session(token)
        if after_revoke is not None:
            return CheckResult(
                passed=False,
                message="After revoking, validate_session should return None.",
                hints=["Make sure revoke_session deletes the token from self.sessions."],
            )

        false_result = manager.revoke_session("nonexistent")
        if false_result is not False:
            return CheckResult(
                passed=False,
                message="revoke_session() should return False for unknown tokens.",
                hints=["If the token isn't in sessions, return False."],
            )

        # Check expiration (create with very short duration)
        short_token = manager.create_session("expireuser", duration=0)
        time.sleep(0.1)
        expired_result = manager.validate_session(short_token)
        if expired_result is not None:
            return CheckResult(
                passed=False,
                message="validate_session() should return None for expired tokens.",
                hints=[
                    "Check: if time.time() > session['expires_at']",
                    "Delete the expired session and return None.",
                ],
            )

        return CheckResult(
            passed=True,
            message="Your Session Manager works perfectly! Wristbands for everyone! 🎉",
        )

    except SyntaxError as e:
        return CheckResult(passed=False, message=f"Syntax error: {e}", hints=["Check for typos."])
    except Exception as e:
        return CheckResult(passed=False, message=f"Error: {e}", hints=["Make sure your code runs without errors."])
    finally:
        sys.path.pop(0)
```

- [ ] **Step 6: Test Level 3 loads correctly**

```bash
python -c "from lessons.level_3_sessions.lesson import run_lesson; print('Level 3 OK')"
python -c "from lessons.level_3_sessions.quiz import QUESTIONS; print(f'{len(QUESTIONS)} questions')"
python -c "from lessons.level_3_sessions.exercises.checker_1 import check; r = check(); print(f'passed={r.passed}')"
```

- [ ] **Step 7: Commit**

```bash
git add lessons/level_3_sessions/
git commit -m "feat: add Level 3 — sessions and tokens"
```

---

## Task 9: Level 4 — "What Can You Do?" — Authorization & Roles

**Files:**
- Create: `lessons/level_4_authorization/lesson.py`
- Create: `lessons/level_4_authorization/quiz.py`
- Create: `lessons/level_4_authorization/exercises/exercise_1.py`
- Create: `lessons/level_4_authorization/exercises/solution_1.py`
- Create: `lessons/level_4_authorization/exercises/checker_1.py`

- [ ] **Step 1: Create lesson.py**

Create `lessons/level_4_authorization/lesson.py`:
```python
"""Level 4: "What Can You Do?" — Authorization & Roles.

Teaches: Auth vs authz, roles, permissions, access control.
"""

from utils.display import (
    story_text, code_block, code_output, section_header,
    info, success, error, warning, wait_for_enter,
)


def run_lesson():
    """Run the Level 4 lesson."""

    # --- PART 1: The Story ---
    print(story_text(
        "You're inside the nightclub now. You showed your ID (authentication)\n"
        "and got a wristband (session token). Great!\n\n"
        "But not all wristbands are the same:\n"
        "  🟢 GREEN wristband = regular guest (dance floor only)\n"
        "  🟡 GOLD wristband = VIP (dance floor + VIP lounge)\n"
        "  🔴 RED wristband = staff (everywhere, including backstage)\n\n"
        "You have a green wristband. You try to enter the VIP lounge.\n"
        'The guard says: "Sorry, VIPs only."\n\n'
        "You ARE authenticated (you proved who you are).\n"
        "But you're NOT authorized (you don't have permission for VIP).\n\n"
        "That's the difference between AUTHENTICATION and AUTHORIZATION."
    ))
    wait_for_enter()

    # --- PART 2: Key Concept ---
    print(section_header("KEY CONCEPT: Authentication vs. Authorization"))
    print(
        "  🔐 AUTHENTICATION (AuthN) = WHO are you?\n"
        '     "Prove your identity" → username + password\n'
        "\n"
        "  🛡️  AUTHORIZATION (AuthZ) = WHAT can you do?\n"
        '     "Check your permissions" → roles + access control\n'
        "\n"
        "  They work together but are DIFFERENT things:\n"
        "  - You can be authenticated but NOT authorized\n"
        "    (you proved you're Bob, but Bob can't access admin panel)\n"
        "  - You CANNOT be authorized without being authenticated first\n"
        "    (you must prove who you are before we check what you can do)\n"
        "\n"
        "  Order: Authenticate FIRST, then authorize.\n"
    )
    wait_for_enter()

    # --- PART 3: Roles ---
    print(section_header("CODE DEMO: Role-Based Access Control"))
    print(info("Let's build a system with roles and permissions:\n"))

    demo_code = '''\
# Define what each role can do
PERMISSIONS = {
    "admin": ["read", "write", "delete", "manage_users"],
    "editor": ["read", "write"],
    "viewer": ["read"],
}

# Users and their roles
users = {
    "alice": {"password": "pass123", "role": "admin"},
    "bob": {"password": "pass456", "role": "editor"},
    "charlie": {"password": "pass789", "role": "viewer"},
}

def has_permission(username, action):
    """Check if a user has permission to perform an action."""
    role = users[username]["role"]
    allowed_actions = PERMISSIONS[role]
    return action in allowed_actions

# Test permissions
print(f"alice can delete?       {has_permission('alice', 'delete')}")
print(f"bob can write?          {has_permission('bob', 'write')}")
print(f"charlie can write?      {has_permission('charlie', 'write')}")
print(f"charlie can read?       {has_permission('charlie', 'read')}")'''

    print(code_block(demo_code))

    PERMISSIONS = {
        "admin": ["read", "write", "delete", "manage_users"],
        "editor": ["read", "write"],
        "viewer": ["read"],
    }
    users = {
        "alice": {"role": "admin"},
        "bob": {"role": "editor"},
        "charlie": {"role": "viewer"},
    }

    def has_permission(username, action):
        role = users[username]["role"]
        return action in PERMISSIONS[role]

    print(code_output(f"alice can delete?       {has_permission('alice', 'delete')}"))
    print(code_output(f"bob can write?          {has_permission('bob', 'write')}"))
    print(code_output(f"charlie can write?      {has_permission('charlie', 'write')}"))
    print(code_output(f"charlie can read?       {has_permission('charlie', 'read')}"))
    wait_for_enter()

    # --- PART 4: Principle of Least Privilege ---
    print(section_header("KEY CONCEPT: Principle of Least Privilege"))
    print(
        "  Give each user the MINIMUM permissions they need.\n"
        "  No more, no less.\n"
        "\n"
        "  Why? Because:\n"
        "  - If Bob only needs to read, don't give him write access\n"
        "  - If Bob's account gets hacked, the damage is limited\n"
        "  - If Bob accidentally clicks 'delete', nothing happens\n"
        "\n"
        "  Real-world examples:\n"
        "  - A bank teller can view your balance, but not transfer\n"
        "    money to their own account\n"
        "  - A hotel cleaner has a key to guest rooms, but not the safe\n"
        "  - An intern at a company can read documents, but not\n"
        "    approve purchases\n"
    )
    wait_for_enter()

    # --- PART 5: Code Demo — Protected Actions ---
    print(section_header("CODE DEMO: Protecting Actions"))

    demo_code_2 = '''\
def protected_action(username, action, target):
    """Try to perform an action — check permission first."""
    if not has_permission(username, action):
        print(f"  ✗ DENIED: {username} cannot '{action}' (role: {users[username]['role']})")
        return False
    print(f"  ✓ ALLOWED: {username} performed '{action}' on {target}")
    return True

# Test different users trying different things
protected_action("alice", "delete", "old_report.pdf")
protected_action("bob", "write", "new_article.txt")
protected_action("bob", "delete", "old_report.pdf")
protected_action("charlie", "read", "public_doc.txt")
protected_action("charlie", "write", "public_doc.txt")'''

    print(code_block(demo_code_2))

    def protected_action(username, action, target):
        if not has_permission(username, action):
            print(code_output(f"  ✗ DENIED: {username} cannot '{action}' (role: {users[username]['role']})"))
            return False
        print(code_output(f"  ✓ ALLOWED: {username} performed '{action}' on {target}"))
        return True

    protected_action("alice", "delete", "old_report.pdf")
    protected_action("bob", "write", "new_article.txt")
    protected_action("bob", "delete", "old_report.pdf")
    protected_action("charlie", "read", "public_doc.txt")
    protected_action("charlie", "write", "public_doc.txt")
    wait_for_enter()

    # --- SUMMARY ---
    print(section_header("LEVEL 4 SUMMARY"))
    print(
        "  What you learned:\n"
        "  ✓ AUTHENTICATION = who you are, AUTHORIZATION = what you can do\n"
        "  ✓ ROLES group users by their permission level\n"
        "  ✓ PERMISSIONS define what actions each role allows\n"
        "  ✓ PRINCIPLE OF LEAST PRIVILEGE: give minimum access needed\n"
        "  ✓ Always authenticate BEFORE authorizing\n"
        "\n"
        "  Nightclub analogy:\n"
        "  ✓ Authentication = getting into the club (ID check)\n"
        "  ✓ Authorization = what rooms you can enter (wristband color)\n"
        "  ✓ Roles = green (guest), gold (VIP), red (staff)\n"
    )
    wait_for_enter()

    print(info(
        "Now it's YOUR turn! Build a file access control system.\n"
        "  Open the exercise file and follow the TODOs."
    ))
```

- [ ] **Step 2: Create quiz.py**

Create `lessons/level_4_authorization/quiz.py`:
```python
"""Level 4 Quiz: Authorization & Roles."""

QUESTIONS = [
    {
        "question": "What is the difference between authentication and authorization?",
        "options": {
            "A": "They are the same thing",
            "B": "Authentication is proving WHO you are; authorization is checking WHAT you can do",
            "C": "Authorization comes before authentication",
            "D": "Authentication is for admins; authorization is for regular users",
        },
        "answer": "B",
        "explanation": (
            "Authentication (AuthN) verifies your identity: 'Are you really Alice?' "
            "Authorization (AuthZ) checks your permissions: 'Can Alice delete files?' "
            "Authentication always comes FIRST."
        ),
    },
    {
        "question": "Can you be authorized without being authenticated?",
        "options": {
            "A": "Yes — anyone can have permissions",
            "B": "No — you must prove who you are before we can check what you're allowed to do",
            "C": "Only admins can skip authentication",
            "D": "It depends on the system",
        },
        "answer": "B",
        "explanation": (
            "You can't check someone's permissions if you don't know who they are. "
            "Authentication must happen first, then the system looks up that user's "
            "role and permissions."
        ),
    },
    {
        "question": "What is the Principle of Least Privilege?",
        "options": {
            "A": "Admins should have fewer permissions than regular users",
            "B": "Every user should have all permissions just in case",
            "C": "Each user should have only the minimum permissions they need",
            "D": "Privileges should be assigned randomly",
        },
        "answer": "C",
        "explanation": (
            "Least Privilege means giving users the bare minimum access required "
            "for their job. This limits damage if an account is compromised and "
            "prevents accidental misuse."
        ),
    },
    {
        "question": "In a role-based system, what is a 'role'?",
        "options": {
            "A": "A user's password",
            "B": "A label that groups users and defines their permissions",
            "C": "A type of session token",
            "D": "A database table",
        },
        "answer": "B",
        "explanation": (
            "A role (like 'admin', 'editor', 'viewer') groups users with similar "
            "access needs. Instead of assigning permissions to each user individually, "
            "you assign permissions to roles, then give users a role."
        ),
    },
]
```

- [ ] **Step 3: Create exercise template**

Create `lessons/level_4_authorization/exercises/exercise_1.py`:
```python
"""
EXERCISE 4: Build a File Access Control System
================================================

YOUR TASK:
Build a system that controls who can read, write, and delete files
based on their role.

REQUIREMENTS:
1. Create a PERMISSIONS dictionary that defines what each role can do:
   - "admin": can "read", "write", "delete"
   - "editor": can "read", "write"
   - "viewer": can "read"

2. Create a USERS dictionary with at least 3 users, each having a "role" key:
   - At least one admin, one editor, and one viewer

3. Write a function 'check_permission(username, action)' that:
   - Returns True if the user's role allows the action
   - Returns False otherwise
   - Returns False if the user doesn't exist

4. Write a function 'perform_file_action(username, action, filename)' that:
   - First checks permission using check_permission
   - If allowed: prints a success message and returns True
   - If denied: prints a denied message and returns False

HINTS:
- PERMISSIONS is a dict of lists: {"admin": ["read", "write", "delete"], ...}
- Get a user's role: USERS[username]["role"]
- Check if action is in the list: action in PERMISSIONS[role]
"""

# ============================================================
# YOUR CODE BELOW
# ============================================================

# TODO 1: Create the PERMISSIONS dictionary
PERMISSIONS = {}

# TODO 2: Create the USERS dictionary (at least 3 users with roles)
USERS = {}


# TODO 3: Write check_permission function
def check_permission(username, action):
    """
    Check if a user has permission to perform an action.
    Return True if allowed, False otherwise.
    Return False if user doesn't exist.
    """
    pass


# TODO 4: Write perform_file_action function
def perform_file_action(username, action, filename):
    """
    Try to perform a file action. Check permission first.
    Print success/denied message. Return True/False.
    """
    pass


# ============================================================
# Test your code
# ============================================================
if __name__ == "__main__":
    print("=== File Access Control Test ===\n")

    # These should succeed
    perform_file_action("alice", "delete", "old_file.txt")
    perform_file_action("bob", "write", "article.txt")
    perform_file_action("charlie", "read", "report.pdf")

    print()

    # These should be denied
    perform_file_action("bob", "delete", "important.txt")
    perform_file_action("charlie", "write", "notes.txt")
    perform_file_action("unknown_user", "read", "secret.txt")
```

- [ ] **Step 4: Create solution**

Create `lessons/level_4_authorization/exercises/solution_1.py`:
```python
"""Solution for Exercise 4: File Access Control."""

PERMISSIONS = {
    "admin": ["read", "write", "delete"],
    "editor": ["read", "write"],
    "viewer": ["read"],
}

USERS = {
    "alice": {"role": "admin"},
    "bob": {"role": "editor"},
    "charlie": {"role": "viewer"},
}


def check_permission(username, action):
    """Check if user has permission for the action."""
    if username not in USERS:
        return False
    role = USERS[username]["role"]
    return action in PERMISSIONS.get(role, [])


def perform_file_action(username, action, filename):
    """Try to perform a file action with permission check."""
    if check_permission(username, action):
        print(f"  ✓ {username} performed '{action}' on {filename}")
        return True
    else:
        print(f"  ✗ DENIED: {username} cannot '{action}' on {filename}")
        return False


if __name__ == "__main__":
    print("=== File Access Control Test ===\n")
    perform_file_action("alice", "delete", "old_file.txt")
    perform_file_action("bob", "write", "article.txt")
    perform_file_action("charlie", "read", "report.pdf")
    print()
    perform_file_action("bob", "delete", "important.txt")
    perform_file_action("charlie", "write", "notes.txt")
    perform_file_action("unknown_user", "read", "secret.txt")
```

- [ ] **Step 5: Create checker**

Create `lessons/level_4_authorization/exercises/checker_1.py`:
```python
"""Auto-checker for Level 4, Exercise 1."""

import sys
import os
from utils.checker import CheckResult


def check() -> CheckResult:
    """Check the student's file access control system."""
    try:
        exercise_dir = os.path.dirname(__file__)
        sys.path.insert(0, exercise_dir)
        if "exercise_1" in sys.modules:
            del sys.modules["exercise_1"]

        import exercise_1

        # Check PERMISSIONS dict
        if not hasattr(exercise_1, "PERMISSIONS") or not isinstance(exercise_1.PERMISSIONS, dict):
            return CheckResult(passed=False, message="Missing PERMISSIONS dictionary.",
                             hints=['Create: PERMISSIONS = {"admin": ["read", "write", "delete"], ...}'])

        perms = exercise_1.PERMISSIONS
        if "admin" not in perms or "editor" not in perms or "viewer" not in perms:
            return CheckResult(passed=False, message="PERMISSIONS needs admin, editor, and viewer roles.",
                             hints=["Add all three roles to the PERMISSIONS dictionary."])

        if "delete" not in perms.get("admin", []):
            return CheckResult(passed=False, message="admin should have 'delete' permission.",
                             hints=['PERMISSIONS = {"admin": ["read", "write", "delete"], ...}'])

        if "write" not in perms.get("editor", []):
            return CheckResult(passed=False, message="editor should have 'write' permission.", hints=[])

        if "delete" in perms.get("editor", []):
            return CheckResult(passed=False, message="editor should NOT have 'delete' permission.",
                             hints=["Only admin can delete."])

        if "write" in perms.get("viewer", []):
            return CheckResult(passed=False, message="viewer should NOT have 'write' permission.",
                             hints=["Viewer can only read."])

        # Check USERS dict
        if not hasattr(exercise_1, "USERS") or not isinstance(exercise_1.USERS, dict):
            return CheckResult(passed=False, message="Missing USERS dictionary.", hints=[])

        if len(exercise_1.USERS) < 3:
            return CheckResult(passed=False, message="Need at least 3 users.", hints=[])

        roles_present = {u.get("role") for u in exercise_1.USERS.values() if isinstance(u, dict)}
        if not {"admin", "editor", "viewer"}.issubset(roles_present):
            return CheckResult(passed=False, message="Need at least one admin, one editor, and one viewer.",
                             hints=["Each user should have a 'role' key."])

        # Check check_permission function
        if not hasattr(exercise_1, "check_permission"):
            return CheckResult(passed=False, message="Missing check_permission function.", hints=[])

        admin_user = [u for u, d in exercise_1.USERS.items() if d.get("role") == "admin"][0]
        editor_user = [u for u, d in exercise_1.USERS.items() if d.get("role") == "editor"][0]
        viewer_user = [u for u, d in exercise_1.USERS.items() if d.get("role") == "viewer"][0]

        if exercise_1.check_permission(admin_user, "delete") is not True:
            return CheckResult(passed=False, message="Admin should be able to delete.", hints=[])
        if exercise_1.check_permission(editor_user, "delete") is not False:
            return CheckResult(passed=False, message="Editor should NOT be able to delete.", hints=[])
        if exercise_1.check_permission(viewer_user, "write") is not False:
            return CheckResult(passed=False, message="Viewer should NOT be able to write.", hints=[])
        if exercise_1.check_permission(viewer_user, "read") is not True:
            return CheckResult(passed=False, message="Viewer should be able to read.", hints=[])
        if exercise_1.check_permission("nonexistent_user_xyz", "read") is not False:
            return CheckResult(passed=False, message="Unknown users should be denied.",
                             hints=["Return False if username not in USERS."])

        # Check perform_file_action
        if not hasattr(exercise_1, "perform_file_action"):
            return CheckResult(passed=False, message="Missing perform_file_action function.", hints=[])

        if exercise_1.perform_file_action(admin_user, "delete", "test.txt") is not True:
            return CheckResult(passed=False, message="perform_file_action should return True when allowed.", hints=[])
        if exercise_1.perform_file_action(viewer_user, "delete", "test.txt") is not False:
            return CheckResult(passed=False, message="perform_file_action should return False when denied.", hints=[])

        return CheckResult(passed=True, message="Your access control system works! The right people have the right access! 🛡️")

    except SyntaxError as e:
        return CheckResult(passed=False, message=f"Syntax error: {e}", hints=["Check for typos."])
    except Exception as e:
        return CheckResult(passed=False, message=f"Error: {e}", hints=["Make sure your code runs without errors."])
    finally:
        sys.path.pop(0)
```

- [ ] **Step 6: Test Level 4 and commit**

```bash
python -c "from lessons.level_4_authorization.lesson import run_lesson; print('Level 4 OK')"
python -c "from lessons.level_4_authorization.quiz import QUESTIONS; print(f'{len(QUESTIONS)} questions')"
git add lessons/level_4_authorization/
git commit -m "feat: add Level 4 — authorization and roles"
```

---

## Task 10: Level 5 — "The Real Deal" — Building a Web Login (Flask)

**Files:**
- Create: `lessons/level_5_web_login/lesson.py`
- Create: `lessons/level_5_web_login/quiz.py`
- Create: `lessons/level_5_web_login/app/app.py`
- Create: `lessons/level_5_web_login/app/templates/base.html`
- Create: `lessons/level_5_web_login/app/templates/login.html`
- Create: `lessons/level_5_web_login/app/templates/register.html`
- Create: `lessons/level_5_web_login/app/templates/dashboard.html`
- Create: `lessons/level_5_web_login/exercises/exercise_1.py`
- Create: `lessons/level_5_web_login/exercises/solution_1.py`
- Create: `lessons/level_5_web_login/exercises/checker_1.py`

This is a larger task. See the spec for full Flask app details. The lesson walks through how HTTP works, what Flask does, and then the code demo IS the Flask app itself. The exercise is adding a "change password" feature.

- [ ] **Step 1: Create the Flask app — app.py**

Create `lessons/level_5_web_login/app/app.py`:
```python
"""A complete Flask web app with registration, login, dashboard, and logout.

Run: python app.py
Then open: http://localhost:5000
"""

import os
import sqlite3
import hashlib
import secrets
from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)
DB_PATH = os.path.join(os.path.dirname(__file__), "auth.db")


def get_db():
    """Connect to the SQLite database."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Create the users table if it doesn't exist."""
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


def hash_password(password):
    """Hash a password with SHA-256 and a salt."""
    salt = secrets.token_hex(16)
    hashed = hashlib.sha256((salt + password).encode()).hexdigest()
    return f"{salt}${hashed}"


def verify_password(password, stored):
    """Verify a password against the stored salt$hash."""
    salt, stored_hash = stored.split("$")
    attempt_hash = hashlib.sha256((salt + password).encode()).hexdigest()
    return attempt_hash == stored_hash


@app.route("/")
def home():
    if "username" in session:
        return redirect(url_for("dashboard"))
    return redirect(url_for("login"))


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if not username or not password:
            flash("Username and password are required.", "error")
            return render_template("register.html")

        conn = get_db()
        try:
            conn.execute(
                "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                (username, hash_password(password)),
            )
            conn.commit()
            flash("Account created! Please log in.", "success")
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            flash("Username already taken.", "error")
        finally:
            conn.close()

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = get_db()
        user = conn.execute(
            "SELECT * FROM users WHERE username = ?", (username,)
        ).fetchone()
        conn.close()

        if user and verify_password(password, user["password_hash"]):
            session["username"] = username
            flash(f"Welcome back, {username}!", "success")
            return redirect(url_for("dashboard"))
        else:
            flash("Wrong username or password.", "error")

    return render_template("login.html")


@app.route("/dashboard")
def dashboard():
    if "username" not in session:
        flash("Please log in first.", "error")
        return redirect(url_for("login"))
    return render_template("dashboard.html", username=session["username"])


@app.route("/logout")
def logout():
    session.pop("username", None)
    flash("You have been logged out.", "success")
    return redirect(url_for("login"))


if __name__ == "__main__":
    init_db()
    print("Starting Auth Tutor Web App...")
    print("Open http://localhost:5000 in your browser")
    app.run(debug=True, port=5000)
```

- [ ] **Step 2: Create HTML templates**

Create `lessons/level_5_web_login/app/templates/base.html`:
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Auth Tutor - {% block title %}{% endblock %}</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 500px; margin: 50px auto; padding: 20px; background: #1a1a2e; color: #eee; }
        h1 { color: #e94560; text-align: center; }
        form { background: #16213e; padding: 20px; border-radius: 8px; }
        input[type="text"], input[type="password"] { width: 100%; padding: 10px; margin: 8px 0; box-sizing: border-box; border: 1px solid #0f3460; border-radius: 4px; background: #1a1a2e; color: #eee; }
        button { width: 100%; padding: 10px; background: #e94560; color: white; border: none; border-radius: 4px; cursor: pointer; font-size: 16px; margin-top: 10px; }
        button:hover { background: #c81e45; }
        a { color: #e94560; }
        .flash { padding: 10px; margin: 10px 0; border-radius: 4px; }
        .flash.success { background: #1b4332; color: #95d5b2; }
        .flash.error { background: #4a1525; color: #f4a0a0; }
        .card { background: #16213e; padding: 20px; border-radius: 8px; text-align: center; }
    </style>
</head>
<body>
    <h1>🔐 Auth Tutor</h1>
    {% with messages = get_flashed_messages(with_categories=true) %}
        {% for category, message in messages %}
            <div class="flash {{ category }}">{{ message }}</div>
        {% endfor %}
    {% endwith %}
    {% block content %}{% endblock %}
</body>
</html>
```

Create `lessons/level_5_web_login/app/templates/login.html`:
```html
{% extends "base.html" %}
{% block title %}Login{% endblock %}
{% block content %}
<form method="POST">
    <h2>Login</h2>
    <input type="text" name="username" placeholder="Username" required>
    <input type="password" name="password" placeholder="Password" required>
    <button type="submit">Log In</button>
</form>
<p style="text-align:center; margin-top:15px;">
    Don't have an account? <a href="{{ url_for('register') }}">Register here</a>
</p>
{% endblock %}
```

Create `lessons/level_5_web_login/app/templates/register.html`:
```html
{% extends "base.html" %}
{% block title %}Register{% endblock %}
{% block content %}
<form method="POST">
    <h2>Create Account</h2>
    <input type="text" name="username" placeholder="Choose a username" required>
    <input type="password" name="password" placeholder="Choose a password" required>
    <button type="submit">Register</button>
</form>
<p style="text-align:center; margin-top:15px;">
    Already have an account? <a href="{{ url_for('login') }}">Log in here</a>
</p>
{% endblock %}
```

Create `lessons/level_5_web_login/app/templates/dashboard.html`:
```html
{% extends "base.html" %}
{% block title %}Dashboard{% endblock %}
{% block content %}
<div class="card">
    <h2>Welcome, {{ username }}! 🎉</h2>
    <p>You are logged in and authenticated.</p>
    <p>This page is <strong>protected</strong> — only logged-in users can see it.</p>
    <p style="margin-top:20px;">
        <a href="{{ url_for('logout') }}">
            <button>Log Out</button>
        </a>
    </p>
</div>
{% endblock %}
```

- [ ] **Step 3: Create lesson.py**

Create `lessons/level_5_web_login/lesson.py`:
```python
"""Level 5: "The Real Deal" — Building a Web Login.

Teaches: HTTP, Flask, databases, cookies, real web authentication.
"""

import os
from utils.display import (
    story_text, code_block, section_header,
    info, success, warning, wait_for_enter,
)


def run_lesson():
    """Run the Level 5 lesson."""

    print(story_text(
        "So far we've built everything in the terminal.\n"
        "But real authentication happens on WEBSITES.\n\n"
        "When you log into Gmail, Instagram, or any website, here's what happens:\n"
        "1. You type your username and password into a FORM\n"
        "2. Your browser sends that data to the server (an HTTP POST request)\n"
        "3. The server checks your credentials\n"
        "4. If correct, the server creates a session and sends back a COOKIE\n"
        "5. Your browser stores the cookie and sends it with every future request\n\n"
        "Let's build a REAL web app with all of this!"
    ))
    wait_for_enter()

    print(section_header("KEY CONCEPT: How the Web Works"))
    print(
        "  HTTP REQUESTS are how your browser talks to a server:\n"
        "\n"
        "  GET  = 'Give me this page'       (loading a page)\n"
        "  POST = 'Here's some data for you' (submitting a form)\n"
        "\n"
        "  When you click 'Login':\n"
        "  Your browser sends: POST /login with username=alice&password=secret\n"
        "  The server responds: 'OK, here's a cookie' or 'Wrong password'\n"
        "\n"
        "  COOKIES are small pieces of data stored in your browser.\n"
        "  They're like the wristband from our nightclub — once you have one,\n"
        "  your browser sends it automatically with every request.\n"
    )
    wait_for_enter()

    print(section_header("KEY CONCEPT: Flask — A Python Web Framework"))
    print(
        "  Flask is a Python library that lets you build web apps.\n"
        "  It handles:\n"
        "  - Receiving HTTP requests (GET, POST)\n"
        "  - Routing URLs to your Python functions\n"
        "  - Rendering HTML templates\n"
        "  - Managing sessions and cookies\n"
        "\n"
        "  Think of Flask as the nightclub building itself:\n"
        "  - Routes are the doors (each URL is a different door)\n"
        "  - Templates are the rooms (what you see inside)\n"
        "  - Sessions are the wristband system\n"
    )
    wait_for_enter()

    app_dir = os.path.join(os.path.dirname(__file__), "app")
    print(section_header("CODE DEMO: The Flask App"))
    print(info("We've built a complete web app for you! Here's what it includes:\n"))
    print(
        "  📂 app/app.py — The main Flask application\n"
        "     - /register → Create a new account (form + database)\n"
        "     - /login    → Log in with username/password\n"
        "     - /dashboard → Protected page (must be logged in)\n"
        "     - /logout   → Destroy session and log out\n"
        "\n"
        "  📂 app/templates/ — The HTML pages\n"
        "     - base.html      → Shared layout (header, styles)\n"
        "     - register.html  → Registration form\n"
        "     - login.html     → Login form\n"
        "     - dashboard.html → Protected dashboard\n"
        "\n"
        "  📂 app/auth.db — SQLite database (created when you run the app)\n"
        "     - Stores usernames and HASHED passwords\n"
    )
    wait_for_enter()

    print(section_header("TRY IT: Run the Web App"))
    print(info("To see it in action, open a NEW terminal and run:\n"))
    print(code_block(f"cd {app_dir}\npython app.py"))
    print(
        "  Then open your browser to: http://localhost:5000\n"
        "\n"
        "  Try:\n"
        "  1. Register a new account\n"
        "  2. Log in with that account\n"
        "  3. See the protected dashboard\n"
        "  4. Log out\n"
        "  5. Try accessing /dashboard without logging in (you'll be redirected!)\n"
    )
    wait_for_enter()

    print(section_header("HOW IT WORKS: Step by Step"))
    print(
        "  1. REGISTRATION:\n"
        "     - User fills in username + password\n"
        "     - Browser sends POST /register\n"
        "     - Server hashes the password (salt + SHA-256)\n"
        "     - Server stores username + hash in SQLite database\n"
        "\n"
        "  2. LOGIN:\n"
        "     - User fills in username + password\n"
        "     - Browser sends POST /login\n"
        "     - Server looks up the user in the database\n"
        "     - Server hashes the attempt and compares with stored hash\n"
        "     - If match: server creates a session (stores username in cookie)\n"
        "     - Browser stores the session cookie\n"
        "\n"
        "  3. PROTECTED PAGES:\n"
        "     - Browser sends GET /dashboard (cookie included automatically)\n"
        "     - Server checks if 'username' is in the session\n"
        "     - If yes: show the dashboard\n"
        "     - If no: redirect to login page\n"
        "\n"
        "  4. LOGOUT:\n"
        "     - Server deletes 'username' from the session\n"
        "     - Cookie is now empty → user is logged out\n"
    )
    wait_for_enter()

    print(info(
        "Now it's YOUR turn! Add a 'change password' feature to the app.\n"
        "  Open the exercise file and follow the TODOs."
    ))
```

- [ ] **Step 4: Create quiz.py**

Create `lessons/level_5_web_login/quiz.py`:
```python
"""Level 5 Quiz: Web Authentication with Flask."""

QUESTIONS = [
    {
        "question": "What HTTP method is used when submitting a login form?",
        "options": {
            "A": "GET — because you're 'getting' access",
            "B": "POST — because you're sending data (username/password) to the server",
            "C": "DELETE — because you're removing the logged-out state",
            "D": "PUT — because you're putting your credentials in",
        },
        "answer": "B",
        "explanation": (
            "POST is used for sending data to the server. Login forms send the "
            "username and password via POST because: (1) POST data isn't visible "
            "in the URL, and (2) POST is the standard for form submissions that "
            "change state (like creating a session)."
        ),
    },
    {
        "question": "Why should you NOT use GET for login forms?",
        "options": {
            "A": "GET is slower than POST",
            "B": "GET puts data in the URL, making passwords visible in browser history and logs",
            "C": "GET doesn't work with forms",
            "D": "GET requests can't reach the server",
        },
        "answer": "B",
        "explanation": (
            "GET puts form data in the URL: /login?username=alice&password=secret. "
            "This means the password appears in browser history, server logs, "
            "and can be shared if you copy the URL. POST sends data in the "
            "request body, which is much more private."
        ),
    },
    {
        "question": "What is a cookie in web authentication?",
        "options": {
            "A": "A reward for logging in successfully",
            "B": "A small piece of data stored by the browser, sent with every request to the same site",
            "C": "A type of encryption algorithm",
            "D": "The password stored on the server",
        },
        "answer": "B",
        "explanation": (
            "A cookie is data that the server asks the browser to store. "
            "The browser then sends this cookie with every future request to that "
            "site. For authentication, the cookie typically contains a session ID "
            "that identifies the logged-in user — just like a wristband!"
        ),
    },
    {
        "question": "Why do we hash passwords before storing them in the database?",
        "options": {
            "A": "To make the database smaller",
            "B": "To make passwords look more professional",
            "C": "So that if the database is stolen, attackers can't read the passwords",
            "D": "Databases can't store plain text",
        },
        "answer": "C",
        "explanation": (
            "If a database is breached and passwords are stored in plain text, "
            "every user's password is immediately exposed. By storing only hashes, "
            "attackers would need to crack each hash individually — which is "
            "extremely time-consuming with proper hashing (like bcrypt)."
        ),
    },
    {
        "question": "What happens when you visit a protected page without being logged in?",
        "options": {
            "A": "The page loads normally",
            "B": "Your computer crashes",
            "C": "The server checks the session, finds no user, and redirects you to the login page",
            "D": "The server deletes your account",
        },
        "answer": "C",
        "explanation": (
            "Protected routes check if 'username' exists in the session. "
            "If it doesn't (no valid session cookie), the server redirects "
            "the user to the login page. This is how authentication protects pages."
        ),
    },
]
```

- [ ] **Step 5: Create exercise template, solution, and checker for change password**

Create `lessons/level_5_web_login/exercises/exercise_1.py`:
```python
"""
EXERCISE 5: Add a Change Password Feature
===========================================

YOUR TASK:
Add a "change password" feature to the Flask app.

REQUIREMENTS:
1. Open app/app.py in your editor
2. Add a new route '/change-password' that:
   - Only works for logged-in users (check session)
   - On GET: shows a form asking for old password and new password
   - On POST: verifies the old password, then updates to the new password
3. Create a template: app/templates/change_password.html
4. Add a link to "Change Password" on the dashboard page

The function should be named 'change_password' and the route '/change-password'.

HINTS:
- Check if user is logged in: if "username" not in session
- Get current password hash from database: SELECT password_hash FROM users WHERE username = ?
- Verify old password: verify_password(old_password, stored_hash)
- Update password: UPDATE users SET password_hash = ? WHERE username = ?
- Don't forget to hash the new password before storing!

When you're done, run the Flask app and test:
1. Log in
2. Go to /change-password
3. Change your password
4. Log out
5. Log in with the new password
"""

# This exercise modifies the Flask app directly.
# The checker will look for the changes in app/app.py and templates/.
#
# STEP-BY-STEP GUIDE:
#
# 1. Add this route to app/app.py (after the /dashboard route):
#
#    @app.route("/change-password", methods=["GET", "POST"])
#    def change_password():
#        if "username" not in session:
#            flash("Please log in first.", "error")
#            return redirect(url_for("login"))
#
#        if request.method == "POST":
#            old_password = request.form["old_password"]
#            new_password = request.form["new_password"]
#
#            conn = get_db()
#            user = conn.execute(
#                "SELECT * FROM users WHERE username = ?", (session["username"],)
#            ).fetchone()
#
#            if not verify_password(old_password, user["password_hash"]):
#                flash("Current password is incorrect.", "error")
#                conn.close()
#                return render_template("change_password.html")
#
#            conn.execute(
#                "UPDATE users SET password_hash = ? WHERE username = ?",
#                (hash_password(new_password), session["username"]),
#            )
#            conn.commit()
#            conn.close()
#            flash("Password changed successfully!", "success")
#            return redirect(url_for("dashboard"))
#
#        return render_template("change_password.html")
#
#
# 2. Create app/templates/change_password.html:
#
#    {% extends "base.html" %}
#    {% block title %}Change Password{% endblock %}
#    {% block content %}
#    <form method="POST">
#        <h2>Change Password</h2>
#        <input type="password" name="old_password" placeholder="Current password" required>
#        <input type="password" name="new_password" placeholder="New password" required>
#        <button type="submit">Change Password</button>
#    </form>
#    <p style="text-align:center; margin-top:15px;">
#        <a href="{{ url_for('dashboard') }}">Back to Dashboard</a>
#    </p>
#    {% endblock %}
#
#
# 3. Add a link in app/templates/dashboard.html (before the logout button):
#
#    <p><a href="{{ url_for('change_password') }}">Change Password</a></p>
```

Create `lessons/level_5_web_login/exercises/solution_1.py`:
```python
"""Solution for Exercise 5 — the change_password route to add to app.py."""

# Add this route to app/app.py after the /dashboard route:

ROUTE_CODE = '''
@app.route("/change-password", methods=["GET", "POST"])
def change_password():
    if "username" not in session:
        flash("Please log in first.", "error")
        return redirect(url_for("login"))

    if request.method == "POST":
        old_password = request.form["old_password"]
        new_password = request.form["new_password"]

        conn = get_db()
        user = conn.execute(
            "SELECT * FROM users WHERE username = ?", (session["username"],)
        ).fetchone()

        if not verify_password(old_password, user["password_hash"]):
            flash("Current password is incorrect.", "error")
            conn.close()
            return render_template("change_password.html")

        conn.execute(
            "UPDATE users SET password_hash = ? WHERE username = ?",
            (hash_password(new_password), session["username"]),
        )
        conn.commit()
        conn.close()
        flash("Password changed successfully!", "success")
        return redirect(url_for("dashboard"))

    return render_template("change_password.html")
'''

TEMPLATE_CODE = '''
{% extends "base.html" %}
{% block title %}Change Password{% endblock %}
{% block content %}
<form method="POST">
    <h2>Change Password</h2>
    <input type="password" name="old_password" placeholder="Current password" required>
    <input type="password" name="new_password" placeholder="New password" required>
    <button type="submit">Change Password</button>
</form>
<p style="text-align:center; margin-top:15px;">
    <a href="{{ url_for('dashboard') }}">Back to Dashboard</a>
</p>
{% endblock %}
'''
```

Create `lessons/level_5_web_login/exercises/checker_1.py`:
```python
"""Auto-checker for Level 5, Exercise 1."""

import os
from utils.checker import CheckResult


def check() -> CheckResult:
    """Check that the change password feature was added."""
    app_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "app")
    app_file = os.path.join(app_dir, "app.py")
    template_file = os.path.join(app_dir, "templates", "change_password.html")

    # Check 1: change_password route in app.py
    if not os.path.exists(app_file):
        return CheckResult(passed=False, message="app/app.py not found.", hints=[])

    with open(app_file, "r") as f:
        app_code = f.read()

    if "change_password" not in app_code or "change-password" not in app_code:
        return CheckResult(
            passed=False,
            message="Could not find a 'change_password' route in app.py.",
            hints=[
                "Add a route: @app.route('/change-password', methods=['GET', 'POST'])",
                "Define: def change_password():",
            ],
        )

    if "verify_password" not in app_code.split("change_password")[1][:500]:
        return CheckResult(
            passed=False,
            message="The change_password route should verify the old password.",
            hints=["Use verify_password(old_password, user['password_hash'])"],
        )

    if "hash_password" not in app_code.split("change_password")[1][:500]:
        return CheckResult(
            passed=False,
            message="The change_password route should hash the new password.",
            hints=["Use hash_password(new_password) before storing."],
        )

    # Check 2: change_password.html template exists
    if not os.path.exists(template_file):
        return CheckResult(
            passed=False,
            message="Template 'change_password.html' not found.",
            hints=["Create: app/templates/change_password.html"],
        )

    with open(template_file, "r") as f:
        template_code = f.read()

    if "old_password" not in template_code or "new_password" not in template_code:
        return CheckResult(
            passed=False,
            message="Template should have fields for old_password and new_password.",
            hints=["Add input fields with name='old_password' and name='new_password'."],
        )

    return CheckResult(
        passed=True,
        message="Change password feature added successfully! Your web app is complete! 🌐",
    )
```

- [ ] **Step 6: Test and commit**

```bash
python -c "from lessons.level_5_web_login.lesson import run_lesson; print('Level 5 OK')"
python -c "from lessons.level_5_web_login.quiz import QUESTIONS; print(f'{len(QUESTIONS)} questions')"
git add lessons/level_5_web_login/
git commit -m "feat: add Level 5 — Flask web login app"
```

---

## Task 11: Level 6 — "Trust Someone Else" — OAuth

**Files:**
- Create: `lessons/level_6_oauth/lesson.py`
- Create: `lessons/level_6_oauth/quiz.py`
- Create: `lessons/level_6_oauth/exercises/exercise_1.py`
- Create: `lessons/level_6_oauth/exercises/solution_1.py`
- Create: `lessons/level_6_oauth/exercises/checker_1.py`

The lesson simulates the OAuth2 authorization code flow locally — no external accounts needed. It creates a "fake GitHub" server to demonstrate the redirect/callback/token exchange dance.

- [ ] **Step 1: Create lesson.py**

Create `lessons/level_6_oauth/lesson.py` — covers OAuth2 concepts with the driver's license analogy, walks through the authorization code flow step by step, and shows a simulated OAuth flow in pure Python.

- [ ] **Step 2: Create quiz.py**

Create `lessons/level_6_oauth/quiz.py` with 4 questions about OAuth2: what problem it solves, authorization codes, redirect-based flow, and trust delegation.

- [ ] **Step 3: Create exercise and checker**

Create exercise that simulates a "Login with GitHub" OAuth flow with `exercise_1.py` (template with TODO functions for each OAuth step), `solution_1.py`, and `checker_1.py`.

- [ ] **Step 4: Test and commit**

```bash
python -c "from lessons.level_6_oauth.lesson import run_lesson; print('Level 6 OK')"
git add lessons/level_6_oauth/
git commit -m "feat: add Level 6 — OAuth2 and third-party login"
```

---

## Task 12: Level 7 — "Keys to the Kingdom" — JWT & API Auth

**Files:**
- Create: `lessons/level_7_jwt_api/lesson.py`
- Create: `lessons/level_7_jwt_api/quiz.py`
- Create: `lessons/level_7_jwt_api/exercises/exercise_1.py`
- Create: `lessons/level_7_jwt_api/exercises/solution_1.py`
- Create: `lessons/level_7_jwt_api/exercises/checker_1.py`

Lesson teaches JWTs (header.payload.signature), shows creating/decoding with PyJWT, demonstrates tamper detection, and covers API keys. Final quiz is comprehensive across all 7 levels.

- [ ] **Step 1: Create lesson.py**

Create `lessons/level_7_jwt_api/lesson.py` — sealed letter analogy, JWT structure demo, encode/decode with PyJWT, tamper detection, API key concepts.

- [ ] **Step 2: Create quiz.py (Final Comprehensive Quiz)**

Create `lessons/level_7_jwt_api/quiz.py` with 12 questions covering ALL 7 levels: authentication basics, hashing, sessions, authorization, web auth, OAuth, and JWT.

- [ ] **Step 3: Create exercise and checker**

Create exercise for adding JWT API endpoints to the Flask app: `/api/login` returns a JWT, `/api/dashboard` requires valid JWT in Authorization header.

- [ ] **Step 4: Test and commit**

```bash
python -c "from lessons.level_7_jwt_api.lesson import run_lesson; print('Level 7 OK')"
git add lessons/level_7_jwt_api/
git commit -m "feat: add Level 7 — JWT and API authentication"
```

---

## Task 13: End-to-End Verification

- [ ] **Step 1: Run the tutor and verify menu**

```bash
cd D:/Programming/python/auth_tutor
python -c "
from utils.progress import load_progress
from utils.display import banner, menu_item
from tutor import LEVELS
data = load_progress('nonexistent.json')
print(banner('AUTH TUTOR'))
for i, (_, title) in enumerate(LEVELS, 1):
    from utils.progress import get_level_status
    print(menu_item(i, title, get_level_status(i, data)))
print('\\nMenu renders correctly!')
"
```

- [ ] **Step 2: Run all unit tests**

```bash
python -m pytest tests/ -v
```

- [ ] **Step 3: Verify all levels load without import errors**

```bash
python -c "
import importlib
levels = [
    'level_1_authentication', 'level_2_hashing', 'level_3_sessions',
    'level_4_authorization', 'level_5_web_login', 'level_6_oauth', 'level_7_jwt_api',
]
for level in levels:
    mod = importlib.import_module(f'lessons.{level}.lesson')
    quiz = importlib.import_module(f'lessons.{level}.quiz')
    print(f'  ✓ {level}: lesson OK, {len(quiz.QUESTIONS)} quiz questions')
print('All levels verified!')
"
```

- [ ] **Step 4: Final commit**

```bash
git add -A
git commit -m "chore: verify all levels load and tests pass"
```
