"""Tests for the exercise checker and quiz scoring framework."""

from utils.checker import CheckResult, score_answers, passes_quiz


def test_check_result_pass():
    """A passing CheckResult should have passed=True."""
    result = CheckResult(passed=True, message="Great job!")
    assert result.passed is True


def test_check_result_fail_with_hints():
    """A failing CheckResult should expose its hints list."""
    hints = ["Try hashing first", "Check the salt value"]
    result = CheckResult(passed=False, message="Not quite", hints=hints)
    assert result.passed is False
    assert result.hints == ["Try hashing first", "Check the salt value"]
    assert len(result.hints) == 2


def test_run_quiz_scoring():
    """Scoring 1 correct answer out of 1 question should return 100."""
    questions = [{"answer": "B"}]
    answers = ["B"]
    assert score_answers(questions, answers) == 100


def test_run_quiz_scoring_partial():
    """Scoring 1 correct answer out of 2 questions should return 50."""
    questions = [{"answer": "A"}, {"answer": "C"}]
    answers = ["A", "B"]
    assert score_answers(questions, answers) == 50


def test_passes_quiz_threshold():
    """Score of 60 passes at threshold 60; score of 59 does not."""
    assert passes_quiz(60, threshold=60) is True
    assert passes_quiz(59, threshold=60) is False
