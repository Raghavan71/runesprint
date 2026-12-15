import random

import pytest
from fastapi.testclient import TestClient

from runesprint.api import create_app
from runesprint.generator import QuestGenerator
from runesprint.store import QuestStore


@pytest.fixture
def generator():
    return QuestGenerator(rng=random.Random(42))


@pytest.fixture
def client():
    return TestClient(create_app(QuestGenerator(rng=random.Random(1)), QuestStore()))
