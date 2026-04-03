"""Tests for the progress tracking module."""

import os
import sys

# Ensure the project root is on the import path so 'utils' is importable.
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from utils.progress import (
    complete_level,
    get_level_status,
    is_level_unlocked,
    load_progress,
    save_progress,
)


def test_load_empty_progress(tmp_path):
    """Loading from a nonexistent file returns the default dict."""
    filepath = tmp_path / "nonexistent.json"
    data = load_progress(str(filepath))
    assert data == {"completed_levels": [], "quiz_scores": {}}


def test_save_and_load_progress(tmp_path):
    """Round-trip: save then load returns the same data."""
    filepath = tmp_path / "progress.json"
    original = {"completed_levels": [1, 2], "quiz_scores": {"1": 90, "2": 85}}
    save_progress(original, str(filepath))
    loaded = load_progress(str(filepath))
    assert loaded == original


def test_is_level_unlocked_first_level():
    """Level 1 is always unlocked regardless of progress."""
    data = {"completed_levels": [], "quiz_scores": {}}
    assert is_level_unlocked(1, data) is True


def test_is_level_unlocked_after_completing_previous():
    """Level 2 is unlocked when level 1 is completed."""
    data = {"completed_levels": [1], "quiz_scores": {"1": 100}}
    assert is_level_unlocked(2, data) is True


def test_is_level_locked():
    """Level 3 is locked when no levels are completed."""
    data = {"completed_levels": [], "quiz_scores": {}}
    assert is_level_unlocked(3, data) is False


def test_complete_level():
    """complete_level adds the level and stores the quiz score."""
    data = {"completed_levels": [], "quiz_scores": {}}
    result = complete_level(1, 95, data)
    assert 1 in result["completed_levels"]
    assert result["quiz_scores"]["1"] == 95


def test_get_level_status_completed():
    """A completed level reports status 'completed'."""
    data = {"completed_levels": [1], "quiz_scores": {"1": 100}}
    assert get_level_status(1, data) == "completed"


def test_get_level_status_unlocked():
    """An unlocked-but-not-completed level reports status 'unlocked'."""
    data = {"completed_levels": [1], "quiz_scores": {"1": 100}}
    assert get_level_status(2, data) == "unlocked"


def test_get_level_status_locked():
    """A locked level reports status 'locked'."""
    data = {"completed_levels": [], "quiz_scores": {}}
    assert get_level_status(3, data) == "locked"
