# AUTO-GENERATED from porting-sdk/rest-apis/pubsub/openapi.yaml — DO NOT EDIT.
# Regenerate: python3 porting-sdk/scripts/generate_python_rest_types.py
"""Typed ``pubsub`` REST resources, generated from the OpenAPI spec.

One resource class per spec collection: closed, typed ``create`` / ``update``
parameters (the explicit spec fields) and typed sub-operation methods, plus an
``extras`` escape hatch and a ``**_reserved_kw`` tail for unknown or reserved-word
wire fields.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, cast
from collections.abc import Mapping

from .._base import BaseResource, _required_via_extras

if TYPE_CHECKING:
    from .._request_options import RequestOptions

    from .pubsub_types_generated import (
        PubSubChannels,
        PubSubState,
        PubSubToken,
    )


class PubSub(BaseResource):
    """Typed resource for ``/tokens`` (generated).

    Bound to ``/api/pubsub/tokens``; construct it as ``PubSub(http)`` with the client's
    HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/pubsub/tokens")

    @_required_via_extras("ttl", "channels")
    def create_token(
        self,
        *,
        ttl: int,
        channels: PubSubChannels,
        member_id: str | None = None,
        state: PubSubState | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> PubSubToken:
        """Creates a time-limited PubSub Token that a client consumes to read from or publish to the channels allowed in the request.

        Call this operation from your server when granting PubSub access to a client;
        choose a lifetime from 1 minute through 30 days and never expose the project API
        token used to create it. Use [Create chat
        token](https://signalwire.com/docs/apis/rest/chat-tokens/create-chat-token) for
        Chat channels or [Create API
        token](https://signalwire.com/docs/apis/rest/project-tokens/create-token) for
        server-side REST authentication.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _PubSub_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            ttl: The maximum time, in minutes, for which the access token will be valid.
                Between 1 and 43,200 (30 days).
            channels: Each channel with `write` and `read` objects with boolean as
                values. Max of 500 channels inside main `channels`. Either `read`,
                `write`, or both are required inside each channel and default to false.
                Each channel name can be up to 250 characters. Must be valid JSON.
            member_id: The unique identifier of the member. Up to 250 characters. If not
                specified, a random UUID will be generated.
            state: An arbitrary JSON object available to store stateful application
                information in. Must be valid JSON and have a maximum size of 2,000
                characters.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            The request has succeeded.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "ttl": ttl,
                "channels": channels,
                "member_id": member_id,
                "state": state,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "PubSubToken",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )
