"""Progress tracking for the Auth Tutor course.

Save and load course progress to a JSON file, check level unlock status,
and record quiz scores as the learner advances through levels.
"""

import json
import os

TOTAL_LEVELS = 7


def load_progress(filepath="progress.json"):
    """Load progress from a JSON file.

    Returns the default progress dict if the file doesn't exist.
    """
    if not os.path.exists(filepath):
        return {"completed_levels": [], "quiz_scores": {}}
    with open(filepath, "r") as f:
        return json.load(f)


def save_progress(data, filepath="progress.json"):
    """Save progress data to a JSON file with indent=2."""
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)


def is_level_unlocked(level, data):
    """Check whether a level is unlocked.

    Level 1 is always unlocked. Any other level requires the previous
    level (level - 1) to be in completed_levels.
    """
    if level == 1:
        return True
    return (level - 1) in data.get("completed_levels", [])


def get_level_status(level, data):
    """Return the status of a level: "completed", "unlocked", or "locked"."""
    if level in data.get("completed_levels", []):
        return "completed"
    if is_level_unlocked(level, data):
        return "unlocked"
    return "locked"


def complete_level(level, quiz_score, data):
    """Mark a level as completed and store its quiz score.

    Adds the level to completed_levels (kept sorted) and records the
    score in quiz_scores under a string key.
    """
    completed = data.get("completed_levels", [])
    if level not in completed:
        completed.append(level)
        completed.sort()
    data["completed_levels"] = completed
    data.setdefault("quiz_scores", {})[str(level)] = quiz_score
    return data
