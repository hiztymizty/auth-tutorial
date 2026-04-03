"""
Exercise checker and quiz scoring framework for Auth Tutor.

Provides tools to check exercise answers, score quizzes,
and run interactive terminal-based quizzes with immediate feedback.
"""

from dataclasses import dataclass, field


@dataclass
class CheckResult:
    """Result of checking an exercise answer.

    Attributes:
        passed: Whether the check passed.
        message: Human-readable result message.
        hints: Optional list of hint strings to help the learner.
    """
    passed: bool
    message: str
    hints: list = field(default_factory=list)


def format_check_result(result: CheckResult) -> str:
    """Format a CheckResult for terminal display.

    Uses green success() for passing results and red error() for failures.
    Appends any hints prefixed with a lightbulb emoji.

    Args:
        result: The CheckResult to format.

    Returns:
        Formatted string ready for printing.
    """
    from utils.display import success, error

    lines = []
    if result.passed:
        lines.append(success(result.message))
    else:
        lines.append(error(result.message))

    for hint in result.hints:
        lines.append(f"  💡 {hint}")

    return "\n".join(lines)


def score_answers(questions: list, answers: list) -> float:
    """Score quiz answers against correct answers.

    Compares each answer (case-insensitive) to the correct answer
    stored in each question dict.

    Args:
        questions: List of question dicts, each with an "answer" key.
        answers: List of answer strings from the user.

    Returns:
        Score as a percentage from 0 to 100.
    """
    if not questions:
        return 0.0

    correct = 0
    for question, answer in zip(questions, answers):
        if answer.upper() == question["answer"].upper():
            correct += 1

    return (correct / len(questions)) * 100


def passes_quiz(score: float, threshold: float = 60) -> bool:
    """Check whether a quiz score meets the passing threshold.

    Args:
        score: The quiz score as a percentage (0-100).
        threshold: Minimum passing score (default 60).

    Returns:
        True if score >= threshold, False otherwise.
    """
    return score >= threshold


def run_quiz(questions: list) -> float:
    """Run an interactive terminal quiz.

    Displays each question with its A/B/C/D options, collects the
    user's answer via input(), and shows immediate feedback including
    the explanation.

    Args:
        questions: List of question dicts with keys:
            - "question": The question text.
            - "options": Dict mapping "A", "B", "C", "D" to option text.
            - "answer": The correct answer letter (e.g. "B").
            - "explanation": Explanation shown after answering.

    Returns:
        Final score as a percentage from 0 to 100.
    """
    from utils.display import success, error, info, warning

    answers = []

    for i, q in enumerate(questions, 1):
        print(f"\nQuestion {i}/{len(questions)}")
        print(f"  {q['question']}\n")

        for letter in ("A", "B", "C", "D"):
            if letter in q.get("options", {}):
                print(f"    {letter}) {q['options'][letter]}")

        print()
        user_answer = input("Your answer (A/B/C/D): ").strip().upper()
        answers.append(user_answer)

        if user_answer == q["answer"].upper():
            print(success("Correct!"))
        else:
            print(error(f"Incorrect. The correct answer is {q['answer']}."))

        print(info(f"Explanation: {q['explanation']}"))

    score = score_answers(questions, answers)

    print()
    if passes_quiz(score):
        print(success(f"You passed! Score: {score:.0f}%"))
    else:
        print(warning(f"You didn't pass this time. Score: {score:.0f}% (need 60%)"))

    return score
