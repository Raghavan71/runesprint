def test_create_quest_success(client):
    r = client.post("/quests", json={"theme": "mystery", "difficulty": 3})
    assert r.status_code == 201
    body = r.json()
    assert body["theme"] == "mystery" and body["difficulty"] == 3 and body["description"]


def test_invalid_theme_returns_400_with_message(client):
    r = client.post("/quests", json={"theme": "cooking", "difficulty": 3})
    assert r.status_code == 400
    assert "not a valid theme" in r.json()["messages"][0]


def test_invalid_difficulty_returns_400(client):
    for bad in (0, 6, "x", 2.5):
        r = client.post("/quests", json={"theme": "horror", "difficulty": bad})
        assert r.status_code == 400, bad


def test_empty_theme_and_missing_difficulty(client):
    r = client.post("/quests", json={"theme": ""})
    assert r.status_code == 400
    assert len(r.json()["messages"]) == 2


def test_empty_body_malformed_json_and_wrong_shape(client):
    assert client.post("/quests").status_code == 400
    assert client.post("/quests", content="{not json", headers={"content-type": "application/json"}).status_code == 400
    assert client.post("/quests", json=["mystery", 3]).status_code == 400


def test_recent_returns_last_five_newest_first(client):
    ids = [client.post("/quests", json={"theme": "fantasy", "difficulty": 2}).json()["id"] for _ in range(7)]
    recent = client.get("/quests/recent").json()["quests"]
    assert [q["id"] for q in recent] == list(reversed(ids[-5:]))


def test_failed_requests_are_not_stored(client):
    client.post("/quests", json={"theme": "bad", "difficulty": 1})
    assert client.get("/quests/recent").json()["quests"] == []


def test_options_and_health(client):
    assert client.get("/health").json() == {"status": "ok"}
    assert "mystery" in client.get("/options").json()["themes"]


def test_openapi_documents_request_body(client):
    spec = client.get("/openapi.json").json()
    body = spec["paths"]["/quests"]["post"]["requestBody"]
    assert body["content"]["application/json"]["example"] == {"theme": "mystery", "difficulty": 3}
