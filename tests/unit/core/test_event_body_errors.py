"""
A body the server cannot parse is the caller's error, not a size problem.

The web server reads an event POST in two steps: read the body under the
10 MB limit, then parse it. `/debug_events` and `/ai_events` ran both steps in
one ``try`` whose ``except ValueError`` answers 413 "Request body too large"
— and ``json.JSONDecodeError`` is a ``ValueError``, so an empty POST was
answered 413 and the handler's own invalid-JSON branch could never run.
"""

from typing import Any

import pytest
from fastapi.testclient import TestClient

from signalwire import AgentBase

AUTH = ("user", "pass")

PATHS = ["/debug_events", "/ai_events"]

# Neither is anywhere near the limit, and neither parses.
UNPARSEABLE = [b"", b'{"event_type": "ai.speech_detect", ']

# One byte over MAX_REQUEST_BODY_SIZE, so the size limit itself still fires.
OVERSIZED = b" " * (10 * 1024 * 1024 + 1)

JSON = {"Content-Type": "application/json"}


def _agent() -> AgentBase:
    return AgentBase(name="events", route="/", basic_auth=AUTH, suppress_logs=True)


def _post(path: str, body: bytes) -> tuple[int, Any]:
    agent = _agent()
    with TestClient(agent.get_app()) as client:
        response = client.post(path, content=body, auth=AUTH, headers=JSON)
    return response.status_code, response.json()


@pytest.mark.parametrize("path", PATHS)
@pytest.mark.parametrize("body", UNPARSEABLE, ids=["empty", "truncated"])
def test_a_body_that_is_not_json_is_not_a_size_problem(path: str, body: bytes) -> None:
    status, out = _post(path, body)
    assert (status, out) == (200, {"status": "error", "message": "invalid JSON"})


@pytest.mark.parametrize("path", PATHS)
def test_a_body_over_the_limit_is_still_a_413(path: str) -> None:
    status, out = _post(path, OVERSIZED)
    assert (status, out) == (413, {"error": "Request body too large"})


def test_the_sibling_input_check_answers_a_malformed_body() -> None:
    """The family's other reads answer an unparseable body with a status of its
    own, which is why the size answer here read as a size problem."""
    status, out = _post("/check_for_input", b'{"conversation_id": "abc"')
    assert (status, out) == (400, {"error": "Invalid JSON in request body"})
