# RuneSprint: AI Quest Builder for EmberVale Studios

A small REST API that generates fresh in-game quests for a chosen **theme** and **difficulty (1-5)**, so a level designer can get varied quest ideas on demand.

## Run it

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn runesprint.api:app --reload
```

Interactive docs: http://127.0.0.1:8000/docs

## Try the API

```bash
# Generate a quest
curl -X POST http://127.0.0.1:8000/quests \
  -H "Content-Type: application/json" \
  -d '{"theme": "mystery", "difficulty": 3}'

# Last 5 quests (newest first)
curl http://127.0.0.1:8000/quests/recent

# Valid themes and difficulty range
curl http://127.0.0.1:8000/options
```

| Method | Path             | Purpose                               |
| ------ | ---------------- | ------------------------------------- |
| POST   | `/quests`        | Generate a quest (201) or return 400  |
| GET    | `/quests/recent` | Last 5 generated quests, newest first |
| GET    | `/options`       | Valid themes and difficulty range     |
| GET    | `/health`        | Liveness check                        |

Invalid input returns **400** with every problem listed:

```json
{
  "error": "invalid_request",
  "messages": [
    "theme is required. Choose one of: adventure, mystery, ...",
    "difficulty must be a whole number between 1 and 5."
  ]
}
```

## Tests

```bash
pytest
```

Covers validation (empty, wrong type, out of range, bool, float), generator (all themes, difficulty scaling, uniqueness, determinism), store (last-5 ordering, cap) and API (success, every error path, malformed JSON).

## Structure

```
runesprint/
  content.py     themes, tiers, text fragments (data only)
  validation.py  pure validation, no web dependency
  generator.py   quest composition + uniqueness
  store.py       thread-safe in-memory store
  api.py         FastAPI routes (thin layer)
tests/
```

## Key decisions

- **Template-based generation, no LLM call.** The brief needs a generation _function_; templates are free, offline, deterministic under a seeded RNG (easy to test), and cannot fail on a network error. Trade-off: less variety than an LLM. `QuestGenerator._compose` is the single place to swap in an LLM later.
- **Difficulty changes the content**, not just a label: higher tiers add opposition, a twist, a time limit, and no-checkpoint rules.
- **Uniqueness:** each description is checked against all previously issued ones; after 50 retries a `(Variant N)` tag guarantees uniqueness even when a theme/tier combination is exhausted.
- **Validation is separate from the web layer** and reports all errors at once. Bodies are parsed manually so missing/empty/mistyped fields give the same friendly 400 instead of a framework 422. Booleans and floats are rejected for difficulty.
- **In-memory store is capped (1000)** and lock-protected, so a long-running demo cannot grow unbounded.
- **App factory** (`create_app`) lets tests inject an isolated generator and store.

## AI usage

"Claude (Anthropic) drafted the project structure, generator, validation, API and tests. I ran the full test suite, tested every endpoint in Swagger, tried invalid inputs, and wrote the pirate theme myself."
