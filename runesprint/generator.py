"""Quest generation logic."""
import random
import threading
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from uuid import uuid4

from .content import THEME_CONTENT, TIERS, TITLE_PREFIXES
from .validation import validate_request

MAX_ATTEMPTS = 50


@dataclass(frozen=True)
class Quest:
    id: str
    theme: str
    difficulty: int
    tier: str
    title: str
    description: str
    created_at: str

    def to_dict(self) -> dict:
        return asdict(self)


class QuestGenerator:
    """Builds quests from content tables, guaranteeing unique descriptions.

    An RNG can be injected so tests are deterministic.
    """

    def __init__(self, rng: random.Random | None = None):
        self._rng = rng or random.Random()
        self._seen: set[str] = set()
        self._lock = threading.Lock()

    def _compose(self, theme: str, difficulty: int) -> tuple[str, str]:
        c = THEME_CONTENT[theme]
        tier, reward = TIERS[difficulty]
        place = self._rng.choice(c["places"])
        goal = self._rng.choice(c["goals"]).format(place=place)
        parts = [f"{goal}."]
        if difficulty >= 2:
            parts.append(f"Expect resistance from {self._rng.choice(c['foes'])}.")
        if difficulty >= 3:
            parts.append(f"Twist: {self._rng.choice(c['twists'])}.")
        if difficulty >= 4:
            parts.append(f"You have {self._rng.choice([20, 30, 45])} minutes before the window closes.")
        if difficulty >= 5:
            parts.append("There are no checkpoints: failure restarts the quest.")
        parts.append(f"Reward: {reward}.")
        title = f"{self._rng.choice(TITLE_PREFIXES)} {place}"
        return title, " ".join(parts)

    def generate(self, theme, difficulty) -> Quest:
        """Validate input, then return a quest whose description has not been issued before."""
        req = validate_request(theme, difficulty)
        with self._lock:
            title, description = self._compose(req.theme, req.difficulty)
            attempts = 1
            while description in self._seen and attempts < MAX_ATTEMPTS:
                title, description = self._compose(req.theme, req.difficulty)
                attempts += 1
            if description in self._seen:
                # Content space exhausted for this combo: guarantee uniqueness with a variant tag.
                n = 2
                while f"{description} (Variant {n})" in self._seen:
                    n += 1
                description = f"{description} (Variant {n})"
            self._seen.add(description)
        return Quest(
            id=str(uuid4()),
            theme=req.theme,
            difficulty=req.difficulty,
            tier=TIERS[req.difficulty][0],
            title=title,
            description=description,
            created_at=datetime.now(timezone.utc).isoformat(),
        )
