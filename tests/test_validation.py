import pytest

from runesprint.validation import THEMES, ValidationError, validate_request


@pytest.mark.parametrize("theme", THEMES)
@pytest.mark.parametrize("difficulty", [1, 2, 3, 4, 5])
def test_valid_inputs(theme, difficulty):
    req = validate_request(theme, difficulty)
    assert req.theme == theme and req.difficulty == difficulty


def test_theme_is_normalised():
    assert validate_request("  MyStery ", "3").difficulty == 3


@pytest.mark.parametrize("theme", [None, "", "   ", "cooking", 5, ["mystery"]])
def test_invalid_theme(theme):
    with pytest.raises(ValidationError) as exc:
        validate_request(theme, 3)
    assert any("theme" in m for m in exc.value.messages)


@pytest.mark.parametrize("difficulty", [None, "", 0, 6, -1, 2.5, "abc", True, [3]])
def test_invalid_difficulty(difficulty):
    with pytest.raises(ValidationError) as exc:
        validate_request("mystery", difficulty)
    assert any("difficulty" in m for m in exc.value.messages)


def test_reports_all_errors_at_once():
    with pytest.raises(ValidationError) as exc:
        validate_request("", None)
    assert len(exc.value.messages) == 2
