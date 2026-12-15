from runesprint.store import QuestStore


def test_last_returns_five_newest_first(generator):
    store = QuestStore()
    quests = [generator.generate("mystery", 2) for _ in range(8)]
    for q in quests:
        store.add(q)
    last = store.last(5)
    assert [q.id for q in last] == [q.id for q in reversed(quests[-5:])]


def test_last_with_fewer_items_and_empty(generator):
    store = QuestStore()
    assert store.last(5) == []
    store.add(generator.generate("mystery", 2))
    assert len(store.last(5)) == 1


def test_store_is_capped(generator):
    store = QuestStore(max_stored=3)
    for _ in range(10):
        store.add(generator.generate("horror", 1))
    assert len(store) == 3
