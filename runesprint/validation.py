"""Input validation. Pure functions, no web framework dependency."""
from dataclasses import dataclass
from typing import Any

from .content import MAX_DIFFICULTY, MIN_DIFFICULTY, THEME_CONTENT

THEMES = tuple(THEME_CONTENT)


class ValidationError(Exception):
    """Raised when theme/difficulty are invalid. Holds every problem found."""

    def __init__(self, messages: list[str]):
        super().__init__("; ".join(messages))
        self.messages = messages


@dataclass(frozen=True)
class QuestRequest:
    theme: str
    difficulty: int


def _parse_theme(value: Any) -> tuple[str | None, str | None]:
    if value is None or (isinstance(value, str) and not value.strip()):
        return None, f"theme is required. Choose one of: {', '.join(THEMES)}."
    if not isinstance(value, str):
        return None, f"theme must be a string. Choose one of: {', '.join(THEMES)}."
    theme = value.strip().lower()
    if theme not in THEMES:
        return None, f"'{value.strip()}' is not a valid theme. Choose one of: {', '.join(THEMES)}."
    return theme, None


def _parse_difficulty(value: Any) -> tuple[int | None, str | None]:
    range_msg = f"difficulty must be a whole number between {MIN_DIFFICULTY} and {MAX_DIFFICULTY}."
    if value is None or (isinstance(value, str) and not value.strip()):
        return None, f"difficulty is required. It must be between {MIN_DIFFICULTY} and {MAX_DIFFICULTY}."
    if isinstance(value, bool):  # bool is a subclass of int; reject explicitly
        return None, range_msg
    if isinstance(value, str):
        try:
            value = int(value.strip())
        except ValueError:
            return None, range_msg
    if not isinstance(value, int):
        return None, range_msg
    if not MIN_DIFFICULTY <= value <= MAX_DIFFICULTY:
        return None, range_msg
    return value, None


def validate_request(theme: Any, difficulty: Any) -> QuestRequest:
    """Return a normalised QuestRequest or raise ValidationError with all problems."""
    theme_val, theme_err = _parse_theme(theme)
    diff_val, diff_err = _parse_difficulty(difficulty)
    errors = [e for e in (theme_err, diff_err) if e]
    if errors:
        raise ValidationError(errors)
    return QuestRequest(theme=theme_val, difficulty=diff_val)  # type: ignore[arg-type]
