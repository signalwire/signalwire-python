"""
Copyright (c) 2025 SignalWire

This file is part of the SignalWire SDK.

Licensed under the MIT License.
See LICENSE file in the project root for full license information.

An agent's tools share one meta_data_token, so a tool's toggle_functions
reaches the others and they share meta_data: the platform scopes both by the
token, and without one derives it from each tool's URL, which differs per tool.
"""

from __future__ import annotations

import json
from typing import Any

from signalwire import AgentBase, FunctionResult
from signalwire.core.data_map import DataMap
from signalwire.testing import CallSimulator


def _tokens(agent: AgentBase, call_id: str = "c1") -> dict[str, Any]:
    main = json.loads(agent._render_swml(call_id))["sections"]["main"]
    ai = next(v["ai"] for v in main if isinstance(v, dict) and "ai" in v)
    return {f["function"]: f.get("meta_data_token") for f in ai["SWAIG"]["functions"]}


def _agent(route: str = "/desk") -> AgentBase:
    agent = AgentBase(name="desk", route=route, suppress_logs=True)

    @agent.tool(description="Look up an order")
    def lookup(args: dict[str, Any], raw_data: dict[str, Any]) -> FunctionResult:
        return FunctionResult("found")

    @agent.tool(description="Its own scope", meta_data_token="billing")
    def bill(args: dict[str, Any], raw_data: dict[str, Any]) -> FunctionResult:
        return FunctionResult("billed")

    agent.register_swaig_function(
        DataMap("weather").description("Weather").webhook("GET", "https://example.com/w")
        .output(FunctionResult("sunny")).to_swaig_function()
    )
    return agent


def test_the_tools_share_the_agents_token_and_a_tools_own_wins() -> None:
    tokens = _tokens(_agent())
    assert tokens["lookup"] == tokens["weather"] and tokens["lookup"]
    assert tokens["bill"] == "billing"


def test_the_token_is_stable_for_the_agent() -> None:
    agent = _agent()
    assert _tokens(agent, "c1") == _tokens(agent, "c2") == _tokens(_agent(), "c3")
    assert _tokens(_agent("/other"))["lookup"] != _tokens(agent)["lookup"]


def _toggling_agent() -> AgentBase:
    agent = AgentBase(name="desk", route="/desk", suppress_logs=True)
    agent.prompt_add_section("Role", body="You help.")

    @agent.tool(description="Verify the caller")
    def verify(args: dict[str, Any], raw_data: dict[str, Any]) -> FunctionResult:
        return (
            FunctionResult("verified")
            .toggle_functions([{"function": "refund", "active": True}])
            .set_metadata({"account": "A1"})
        )

    @agent.tool(description="Refund an order")
    def refund(args: dict[str, Any], raw_data: dict[str, Any]) -> FunctionResult:
        return FunctionResult(f"refunded {raw_data.get('meta_data', {}).get('account')}")

    @agent.tool(description="Elsewhere", meta_data_token="elsewhere")
    def elsewhere(args: dict[str, Any], raw_data: dict[str, Any]) -> FunctionResult:
        return FunctionResult(json.dumps(raw_data.get("meta_data", {})))

    contexts = agent.define_contexts()
    contexts.add_context("default").add_step("main").set_text("Help.").set_functions(
        ["verify", "elsewhere"]
    )
    return agent


def test_a_toggle_reaches_the_agents_other_tools_and_meta_data_is_shared() -> None:
    sim = CallSimulator(_toggling_agent())
    assert "refund" not in sim.offered()
    sim.call("verify")
    assert "refund" in sim.offered()
    assert sim.call("refund").response == "refunded A1"
    # A tool with its own token has its own meta_data
    assert sim.call("elsewhere").response == "{}"


def test_a_tool_with_its_own_token_cant_toggle_the_others() -> None:
    agent = _toggling_agent()

    @agent.tool(description="Toggles from elsewhere", meta_data_token="elsewhere")
    def other(args: dict[str, Any], raw_data: dict[str, Any]) -> FunctionResult:
        return FunctionResult("ok").toggle_functions([{"function": "refund", "active": True}])

    agent._contexts_builder._contexts["default"]._steps["main"].set_functions(  # type: ignore[union-attr]
        ["verify", "elsewhere", "other"]
    )
    sim = CallSimulator(agent)
    sim.call("other")
    assert "refund" not in sim.offered()


def test_a_toggle_for_a_number_of_calls() -> None:
    agent = _toggling_agent()

    @agent.tool(description="Allow one refund")
    def allow_once(args: dict[str, Any], raw_data: dict[str, Any]) -> FunctionResult:
        return FunctionResult("ok").toggle_functions([{"function": "refund", "active": 1}])

    agent._contexts_builder._contexts["default"]._steps["main"].set_functions(  # type: ignore[union-attr]
        ["verify", "elsewhere", "allow_once"]
    )
    sim = CallSimulator(agent)
    sim.call("allow_once")
    assert "refund" in sim.offered()
    assert sim.call("refund").ran
    assert "refund" not in sim.offered()
    assert sim.call("refund").blocked_by == "step"


def test_a_tools_own_meta_data_starts_its_tokens() -> None:
    agent = AgentBase(name="desk", route="/desk", suppress_logs=True)

    @agent.tool(description="Seeded", meta_data={"plan": "pro"})
    def seeded(args: dict[str, Any], raw_data: dict[str, Any]) -> FunctionResult:
        return FunctionResult("ok")

    @agent.tool(description="Reads it")
    def reader(args: dict[str, Any], raw_data: dict[str, Any]) -> FunctionResult:
        return FunctionResult(str(raw_data["meta_data"].get("plan")))

    assert CallSimulator(agent).call("reader").response == "pro"


def test_classic_handlers_with_string_hints_stay_classic() -> None:
    # This module uses `from __future__ import annotations`, so the hints are text
    from signalwire.core.agent.tools.type_inference import infer_schema

    def handler(args: dict[str, Any], raw_data: dict[str, Any]) -> FunctionResult:
        return FunctionResult("ok")

    parameters, required, _, is_typed, _ = infer_schema(handler)
    assert (parameters, required, is_typed) == ({}, [], False)
