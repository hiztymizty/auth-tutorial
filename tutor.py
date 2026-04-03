"""Auth Tutor — Interactive Authentication & Authorization Course.

Run this file to start the course:
    python tutor.py
"""

import sys
import os
import importlib

# Ensure UTF-8 output on Windows for Unicode characters (box-drawing, emoji)
if sys.platform == "win32":
    os.environ.setdefault("PYTHONUTF8", "1")
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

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

PROGRESS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "progress.json")


def show_main_menu(progress_data):
    """Display the main course menu."""
    clear_screen()
    print(banner("AUTH TUTOR — Main Menu"))
    print()
    for i, (_, title) in enumerate(LEVELS, 1):
        status = get_level_status(i, progress_data)
        print(menu_item(i, title, status))
    print()
    completed = len(progress_data.get("completed_levels", []))
    print(info(f"  Progress: {completed}/{TOTAL_LEVELS} levels completed"))
    print()


def run_level(level_num, progress_data):
    """Run a single level: lesson -> exercise -> quiz."""
    folder_name, title = LEVELS[level_num - 1]

    # Import the level's lesson and quiz modules
    lesson_module = importlib.import_module(f"lessons.{folder_name}.lesson")
    quiz_module = importlib.import_module(f"lessons.{folder_name}.quiz")

    # Run the lesson
    clear_screen()
    print(banner(f"Level {level_num}: {title}"))
    lesson_module.run_lesson()

    # Exercise section
    exercises_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "lessons", folder_name, "exercises"
    )
    exercise_file = os.path.join(exercises_path, "exercise_1.py")

    if os.path.exists(exercise_file):
        print(section_header("EXERCISE TIME"))
        print(info("Open this file in your editor and complete the TODOs:"))
        print(f"  📂 {exercise_file}\n")
        print(info("When you're done, come back here and press Enter to check your work."))
        wait_for_enter("Press Enter to check your exercise...")

        # Run the checker
        try:
            checker_module = importlib.import_module(
                f"lessons.{folder_name}.exercises.checker_1"
            )
            # Reload in case the student changed their code
            importlib.reload(checker_module)
            result = checker_module.check()
            from utils.checker import format_check_result
            print(format_check_result(result))
        except Exception as e:
            print(error(f"Error running checker: {e}"))
        wait_for_enter()

    # Quiz section
    print(section_header("QUIZ"))
    questions = quiz_module.QUESTIONS

    while True:
        score = run_quiz(questions)
        if passes_quiz(score):
            complete_level(level_num, int(score), progress_data)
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


def check_dependencies(level_num):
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
            print("\n  See you next time! Keep learning!\n")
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
