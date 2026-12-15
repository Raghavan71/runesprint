"""REST API layer. Thin: parse request, call generator, shape response."""
import json

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from .content import MAX_DIFFICULTY, MIN_DIFFICULTY
from .generator import QuestGenerator
from .store import QuestStore
from .validation import THEMES, ValidationError

RECENT_COUNT = 5

# The body is parsed by hand (for friendly 400s), so FastAPI cannot infer it.
# Declare it explicitly so Swagger UI shows an editable request-body box.
CREATE_QUEST_BODY = {
    "required": True,
    "content": {
        "application/json": {
            "schema": {
                "type": "object",
                "properties": {
                    "theme": {"type": "string", "enum": list(THEMES)},
                    "difficulty": {"type": "integer", "minimum": MIN_DIFFICULTY, "maximum": MAX_DIFFICULTY},
                },
            },
            "example": {"theme": "mystery", "difficulty": 3},
        }
    },
}


def _error(status: int, messages: list[str]) -> JSONResponse:
    return JSONResponse(status_code=status, content={"error": "invalid_request", "messages": messages})


def create_app(generator: QuestGenerator | None = None, store: QuestStore | None = None) -> FastAPI:
    """App factory so tests can inject an isolated generator and store."""
    generator = generator or QuestGenerator()
    store = store or QuestStore()
    app = FastAPI(title="RuneSprint", description="Quest generator for EmberVale Studios", version="1.0.0")

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.get("/options")
    def options():
        return {"themes": list(THEMES), "difficulty": {"min": MIN_DIFFICULTY, "max": MAX_DIFFICULTY}}

    # Body is parsed manually (not via a pydantic model) so that missing, empty or
    # wrongly-typed fields all produce the same friendly 400 format instead of a 422.
    @app.post("/quests", status_code=201, openapi_extra={"requestBody": CREATE_QUEST_BODY})
    async def create_quest(request: Request):
        raw = await request.body()
        if not raw.strip():
            return _error(400, ["Request body is empty. Send JSON like {\"theme\": \"mystery\", \"difficulty\": 3}."])
        try:
            payload = json.loads(raw)
        except json.JSONDecodeError:
            return _error(400, ["Request body is not valid JSON."])
        if not isinstance(payload, dict):
            return _error(400, ["Request body must be a JSON object with 'theme' and 'difficulty'."])
        try:
            quest = generator.generate(payload.get("theme"), payload.get("difficulty"))
        except ValidationError as exc:
            return _error(400, exc.messages)
        store.add(quest)
        return quest.to_dict()

    @app.get("/quests/recent")
    def recent_quests():
        return {"quests": [q.to_dict() for q in store.last(RECENT_COUNT)]}

    return app


app = create_app()
