"""Simple thread-safe in-memory quest store."""
import threading

from .generator import Quest

MAX_STORED = 1000  # cap so a long-running demo server cannot grow without bound


class QuestStore:
    def __init__(self, max_stored: int = MAX_STORED):
        self._quests: list[Quest] = []
        self._max = max_stored
        self._lock = threading.Lock()

    def add(self, quest: Quest) -> None:
        with self._lock:
            self._quests.append(quest)
            if len(self._quests) > self._max:
                del self._quests[: len(self._quests) - self._max]

    def last(self, n: int = 5) -> list[Quest]:
        """Return up to n most recent quests, newest first."""
        with self._lock:
            return list(reversed(self._quests[-n:])) if n > 0 else []

    def __len__(self) -> int:
        with self._lock:
            return len(self._quests)
