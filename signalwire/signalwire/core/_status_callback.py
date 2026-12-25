"""
Copyright (c) 2025 SignalWire

This file is part of the SignalWire SDK.

Licensed under the MIT License.
See LICENSE file in the project root for full license information.

A call's status callback (set_status_callback): the URL a call's states are
sent to, checked as the platform checks it.
"""

from __future__ import annotations

import re
from collections.abc import Sequence
from typing import Any

STATUS_EVENTS = ("created", "ringing", "answered", "ending", "ended")
"""The call states a status callback can send, in any case."""

MAX_STATUS_URL_BYTES = 8192
"""The longest status_url the platform takes, in bytes."""


# A SWML variable anywhere in a value, ${...} or %{...}: the value is only
# checked once it's expanded
_VARIABLE = re.compile(r"[%$]\{[\s\S]*\}")


def _is_variable(text: str) -> bool:
    return bool(_VARIABLE.search(text))


def status_callback_params(
    status_url: str,
    status_events: Sequence[str] | None = None,
    *,
    allow_variables: bool = False,
) -> dict[str, Any]:
    """
    The params of set_status_callback, checked.

    Args:
        status_url: An http or https URL of printable ASCII, at most 8192
            bytes; a space or other character goes percent-encoded.
        status_events: The states to send, from created, ringing, answered,
            ending and ended, in any case. None sends ended only, and an
            empty list none, turning off a callback set earlier.
        allow_variables: Whether the URL or a state may hold a SWML variable
            (``${...}`` or ``%{...}``), as in a SWML document; it's checked
            once expanded, and a state's must expand to one state.

    Raises:
        ValueError: For a URL or a state the platform would refuse.
    """
    if not isinstance(status_url, str) or not status_url:
        raise ValueError("status_url must be a URL")
    if not (allow_variables and _is_variable(status_url)):
        if not status_url.lower().startswith(("http://", "https://")):
            raise ValueError(f"status_url must be http or https, got {status_url!r}")
        if any(not ("!" <= char <= "~") for char in status_url):
            raise ValueError(
                "status_url must be printable ASCII, with a space or other "
                f"character percent-encoded, got {status_url!r}"
            )
        if len(status_url.encode("utf-8")) > MAX_STATUS_URL_BYTES:
            raise ValueError(f"status_url is longer than {MAX_STATUS_URL_BYTES} bytes")
    params: dict[str, Any] = {"status_url": status_url}
    if status_events is None:
        return params
    if isinstance(status_events, str) or not isinstance(status_events, Sequence):
        raise ValueError("status_events must be a list of states")
    for event in status_events:
        if allow_variables and isinstance(event, str) and _is_variable(event):
            continue
        if not isinstance(event, str) or event.lower() not in STATUS_EVENTS:
            raise ValueError(
                f"status_events takes {', '.join(STATUS_EVENTS)}, got {event!r}"
            )
    params["status_events"] = list(status_events)
    return params


__all__: list[str] = []
