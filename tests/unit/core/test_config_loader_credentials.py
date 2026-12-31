"""
Copyright (c) 2025 SignalWire

This file is part of the SignalWire SDK.

Licensed under the MIT License.
See LICENSE file in the project root for full license information.

A credential in a configuration file is text, even when it reads as a number
or a boolean.
"""

import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from signalwire import AgentBase
from signalwire.core.config_loader import ConfigLoader


def _write(path: Path, config: dict[str, object]) -> str:
    path.write_text(json.dumps(config))
    return str(path)


@pytest.mark.parametrize("password", ["12345678", "00123456", "1.10", "true"])
@pytest.mark.parametrize("from_env", [False, True])
def test_an_agent_accepts_the_configured_password(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, password: str, from_env: bool
) -> None:
    monkeypatch.setenv("SW_TEST_PASSWORD", password)
    value = "${SW_TEST_PASSWORD}" if from_env else password
    config_file = _write(
        tmp_path / "config.json",
        {"security": {"auth": {"basic": {"user": "1001", "password": value}}}},
    )
    agent = AgentBase(name="test", route="/", config_file=config_file)

    assert agent.get_basic_auth_credentials() == ("1001", password)
    client = TestClient(agent.get_app())
    assert client.get("/", auth=("1001", password)).status_code == 200
    assert client.get("/", auth=("1001", "wrong")).status_code == 401


def test_gateway_credentials_stay_text_and_other_settings_convert(tmp_path: Path) -> None:
    server = {
        "port": "8080",
        "auth_user": "1001",
        "auth_password": "00123456",
        "auth_token": "42",
    }
    loader = ConfigLoader([_write(tmp_path / "config.json", {"server": server})])

    expected = {**server, "port": 8080}
    assert loader.substitute_vars(loader.get_config()) == {"server": expected}
    assert loader.get_section("server") == expected
    assert loader.get("server.auth_password") == "00123456"
    assert loader.get("server.port") == 8080
