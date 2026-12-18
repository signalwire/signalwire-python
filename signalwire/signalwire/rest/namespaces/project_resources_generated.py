# AUTO-GENERATED from porting-sdk/rest-apis/project/openapi.yaml — DO NOT EDIT.
# Regenerate: python3 porting-sdk/scripts/generate_python_rest_types.py
"""Typed ``project`` REST resources, generated from the OpenAPI spec.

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

    from .project_types_generated import (
        TokenPermission,
        TokenResponse,
        TokenUpdateResponse,
    )


class ProjectTokens(BaseResource):
    """Typed resource for ``/tokens`` (generated).

    Bound to ``/api/project/tokens``; construct it as ``ProjectTokens(http)`` with the
    client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/project/tokens")

    @_required_via_extras("name", "permissions")
    def create(
        self,
        *,
        name: str,
        permissions: list[TokenPermission],
        subproject_id: str | None = None,
        project_id: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> TokenResponse:
        """Creates a project API token for server-side authentication to SignalWire REST APIs, with only the permission categories supplied in the request.

        Use it when a backend service needs durable project credentials; client
        applications should receive a service-specific token such as a [Chat
        Token](https://signalwire.com/docs/apis/rest/chat-tokens/create-chat-token),
        [PubSub Token](https://signalwire.com/docs/apis/rest/pubsub/create-token), [Room
        Token](https://signalwire.com/docs/apis/rest/video/room-tokens/create-room-token),
        or [Subscriber
        Token](https://signalwire.com/docs/apis/rest/subscribers/tokens/create-subscriber-token)
        instead. The token remains usable until you delete it or remove required
        permissions.

        The response is the only place the token secret is returned. Store it securely;
        no later request, including [Update API
        token](https://signalwire.com/docs/apis/rest/project-tokens/update-token), can
        read it back.

        With a project API token, the new token belongs to the authenticated project, or
        to one of its subprojects when `subproject_id` is given; `project_id` is
        ignored. With a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens),
        `project_id` is required and names the project the token is created for, which
        is how a root project created with [Create a
        project](https://signalwire.com/docs/apis/rest/projects/create-subproject) gets
        its first credential.

        **Permissions**

        With a project API token, the token must have the following scope(s) enabled to
        make a successful request: _Management_.

        With a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        there are no scopes. The token holder must be an owner or admin of the space,
        and the request reaches only the projects the holder is enabled for, plus their
        subprojects.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        **Token Permissions**

        You must set the functions allowed by this API Token by selecting which types of
        requests this API Token is allowed to make.

        Valid options are: calling, chat, datasphere, fax, management, messaging,
        numbers, pubsub, storage, tasking, and video

        Args:
            name: The name representing the API token.
            permissions: The permissions you would like to enable for this token. Valid
                permissions are calling, chat, datasphere, fax, management, messaging,
                numbers, pubsub, storage, tasking, and video
            subproject_id: The unique identifier of the subproject you would like to
                create a token for. The subproject passed must be a child of the project
                used to authenticate the request, or of `project_id` when authenticating
                with a Personal access token.
            project_id: The project to create the token in. Required under Personal
                Access Token auth; ignored when authenticating with a project API token.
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
                "name": name,
                "permissions": permissions,
                "subproject_id": subproject_id,
                "project_id": project_id,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "TokenResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def update(
        self,
        token_id: str,
        *,
        name: str | None = None,
        permissions: list[TokenPermission] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> TokenUpdateResponse:
        """Changes the name or enabled permission categories of an existing project API token.

        Use it to rotate a token's responsibilities without replacing its identifier;
        remove permissions that the token's server-side caller no longer needs.

        The response contains the token's `id`, `name`, and `permissions` only. The
        token secret is returned once, by [Create API
        token](https://signalwire.com/docs/apis/rest/project-tokens/create-token), and
        cannot be retrieved afterwards.

        **Permissions**

        With a project API token, the token must have the following scope(s) enabled to
        make a successful request: _Management_.

        With a [Personal access
        token](https://signalwire.com/docs/apis/authorization#personal-access-tokens)
        there are no scopes. The token holder must be an owner or admin of the space,
        and the request reaches only the projects the holder is enabled for, plus their
        subprojects.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        **Token Permissions**

        You can modify the functions allowed by this API Token by selecting which types
        of requests this API Token is allowed to make.

        Valid options are: calling, chat, datasphere, fax, management, messaging,
        numbers, pubsub, storage, tasking, and video

        Args:
            token_id: The unique identifier of the token to update.
            name: The name representing the API token.
            permissions: The permissions you would like to enable for this token. Valid
                permissions are calling, chat, datasphere, fax, management, messaging,
                numbers, pubsub, storage, tasking, and video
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
            for k, v in {"name": name, "permissions": permissions}.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "TokenUpdateResponse",
            self._http.patch(
                self._path(token_id), body=body, request_options=request_options
            ),
        )

    def delete(
        self, token_id: str, *, request_options: RequestOptions | None = None
    ) -> dict[str, Any]:
        """Delete an API Token.

        This action cannot be undone.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Management_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            token_id: The unique identifier of the token that you want to delete.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The decoded JSON response (an empty dict when the server sends no body).
        """
        return cast(
            "dict[str, Any]",
            self._http.delete(self._path(token_id), request_options=request_options),
        )
