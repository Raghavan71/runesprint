import random

import pytest

from runesprint.generator import QuestGenerator
from runesprint.validation import THEMES, ValidationError


def test_returns_quest_with_expected_fields(generator):
    q = generator.generate("adventure", 3)
    assert q.theme == "adventure" and q.difficulty == 3
    assert q.title and q.description and q.id and q.created_at


@pytest.mark.parametrize("theme", THEMES)
def test_every_theme_generates(theme, generator):
    assert generator.generate(theme, 1).description


def test_difficulty_scales_description_detail(generator):
    easy = generator.generate("sci-fi", 1).description
    hard = generator.generate("sci-fi", 5).description
    assert "Twist" not in easy and "no checkpoints" not in easy
    assert "Twist" in hard and "no checkpoints" in hard


def test_descriptions_are_unique_even_under_heavy_use():
    gen = QuestGenerator(rng=random.Random(0))
    descriptions = [gen.generate("horror", 1).description for _ in range(300)]
    assert len(set(descriptions)) == 300  # falls back to variant tags when content is exhausted


def test_same_seed_is_deterministic():
    a = QuestGenerator(rng=random.Random(7)).generate("fantasy", 4).description
    b = QuestGenerator(rng=random.Random(7)).generate("fantasy", 4).description
    assert a == b


def test_invalid_input_raises(generator):
    with pytest.raises(ValidationError):
        generator.generate("nope", 9)
