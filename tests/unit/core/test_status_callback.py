"""
Copyright (c) 2025 SignalWire

This file is part of the SignalWire SDK.

Licensed under the MIT License.
See LICENSE file in the project root for full license information.

A call's status callback (set_status_callback): the check of its URL and
states, the agent's setter, and the RELAY method.
"""

from __future__ import annotations

import json
from typing import Any
from unittest.mock import AsyncMock, MagicMock

import pytest

from signalwire import AgentBase
from signalwire.core._status_callback import status_callback_params
from signalwire.relay.call import Call

URL = "https://example.com/calls"


class TestTheCheck:
    def test_states_in_any_case_and_none_for_ended_only(self) -> None:
        assert status_callback_params(URL, ["Ringing", "ANSWERED", "ended"]) == {
            "status_url": URL,
            "status_events": ["Ringing", "ANSWERED", "ended"],
        }
        assert status_callback_params(URL) == {"status_url": URL}
        assert status_callback_params(URL, []) == {"status_url": URL, "status_events": []}

    @pytest.mark.parametrize(
        "url",
        ["ftp://example.com/x", "example.com/calls", "https://example.com/a b",
         "https://example.com/café", "https://example.com/" + "a" * 8192, ""],
    )
    def test_a_url_the_platform_refuses(self, url: str) -> None:
        with pytest.raises(ValueError, match="status_url"):
            status_callback_params(url)

    @pytest.mark.parametrize("events", [["rang"], "ended", [None]])
    def test_a_state_the_platform_refuses(self, events: Any) -> None:
        with pytest.raises(ValueError, match="status_events"):
            status_callback_params(URL, events)

    def test_variables_in_swml_only(self) -> None:
        assert status_callback_params("${call_url}", ["${event}"], allow_variables=True) == {
            "status_url": "${call_url}",
            "status_events": ["${event}"],
        }
        with pytest.raises(ValueError):
            status_callback_params(URL, ["${event}"])
        assert status_callback_params("%{vars.base}/calls", allow_variables=True) == {
            "status_url": "%{vars.base}/calls"
        }
        with pytest.raises(ValueError):  # the whole list can't be a variable
            status_callback_params(URL, "%{vars.events}", allow_variables=True)


def _main(agent: AgentBase) -> list[Any]:
    return list(json.loads(agent._render_swml())["sections"]["main"])


class TestTheAgent:
    def test_it_comes_first_before_answer(self) -> None:
        agent = AgentBase(name="desk", route="/desk", suppress_logs=True)
        agent.add_pre_answer_verb("play", {"url": "https://example.com/ring.wav"})
        agent.set_status_callback(URL, ["ringing", "answered", "ended"])
        main = _main(agent)
        assert main[0] == {"set_status_callback": {"status_url": URL, "status_events": ["ringing", "answered", "ended"]}}
        assert [next(iter(v)) for v in main[:3]] == ["set_status_callback", "play", "answer"]

    def test_none_removes_it_and_a_per_request_copy_keeps_it(self) -> None:
        agent = AgentBase(name="desk", route="/desk", suppress_logs=True)
        agent.set_status_callback(URL)
        agent.set_dynamic_config_callback(lambda q, b, h, copy: None)
        marker = agent.on_swml_request({})
        copied = json.loads(agent._render_swml(None, marker))["sections"]["main"]
        assert copied[0] == {"set_status_callback": {"status_url": URL}}
        agent.set_status_callback(None)
        assert all("set_status_callback" not in v for v in _main(agent))

    def test_it_may_be_a_pre_answer_verb(self) -> None:
        agent = AgentBase(name="desk", route="/desk", suppress_logs=True)
        agent.add_pre_answer_verb("set_status_callback", {"status_url": URL})
        assert _main(agent)[0] == {"set_status_callback": {"status_url": URL}}

    def test_a_bad_url_is_refused_when_set(self) -> None:
        with pytest.raises(ValueError, match="status_url"):
            AgentBase(name="desk", route="/desk", suppress_logs=True).set_status_callback("ftp://x")


class TestRelay:
    async def test_it_sends_the_two_params(self) -> None:
        client = MagicMock()
        client.execute = AsyncMock(return_value={"code": "200", "message": "Status callback set"})
        call = Call(client=client, call_id="c1", node_id="n1", project_id="p", context="office",
                    direction="inbound")
        await call.set_status_callback(URL, ["ringing", "answered"])
        client.execute.assert_called_once_with(
            "calling.set_status_callback",
            {"node_id": "n1", "call_id": "c1", "status_url": URL, "status_events": ["ringing", "answered"]},
        )
        client.execute.reset_mock()
        await call.set_status_callback(URL)  # no status_events, not null
        assert "status_events" not in client.execute.call_args.args[1]
