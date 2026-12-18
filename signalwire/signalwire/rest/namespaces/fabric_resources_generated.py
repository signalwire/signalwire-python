# AUTO-GENERATED from porting-sdk/rest-apis/fabric/openapi.yaml — DO NOT EDIT.
# Regenerate: python3 porting-sdk/scripts/generate_python_rest_types.py
"""Typed ``fabric`` REST resources, generated from the OpenAPI spec.

One resource class per spec collection: closed, typed ``create`` / ``update``
parameters (the explicit spec fields) and typed sub-operation methods, plus an
``extras`` escape hatch and a ``**_reserved_kw`` tail for unknown or reserved-word
wire fields.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, Literal, cast
from collections.abc import Mapping

from .._base import (
    BaseResource,
    CrudResource,
    FabricResource,
    ReadResource,
    _required_via_extras,
)

if TYPE_CHECKING:
    from .._request_options import RequestOptions

    from .fabric_types_generated import (
        AIAgentConversationLogListResponse,
        AIAgentCreateRequest,
        AIAgentLanguage,
        AIAgentListResponse,
        AIAgentPostPrompt,
        AIAgentPrompt,
        AIAgentPronounce,
        AIAgentResponse,
        AIAgentSWAIG,
        AIAgentUpdateRequest,
        AIAgentVoice,
        AIParams,
        AliasAddress,
        AliasAddressCreateRequest,
        AliasAddressListResponse,
        AliasAddressUpdateRequest,
        CXMLScriptCreateRequest,
        CXMLScriptListResponse,
        CXMLScriptResponse,
        CXMLScriptUpdateRequest,
        CXMLWebhookCreateRequest,
        CXMLWebhookListResponse,
        CXMLWebhookResponse,
        CXMLWebhookUpdateRequest,
        CallFlowAddressListResponse,
        CallFlowCreateRequest,
        CallFlowListResponse,
        CallFlowResponse,
        CallFlowUpdateRequest,
        CallFlowVersionDeployRequest,
        CallFlowVersionDeployResponse,
        CallFlowVersionListResponse,
        CallHandlerType,
        Ciphers,
        Codecs,
        ConferenceRoomAddressListResponse,
        ConferenceRoomCreateRequest,
        ConferenceRoomListResponse,
        ConferenceRoomResponse,
        ConferenceRoomUpdateRequest,
        CxmlApplicationAddressListResponse,
        CxmlApplicationListResponse,
        CxmlApplicationResponse,
        CxmlWebhookUsedForType,
        DomainApplicationResponse,
        EmbedsTokensResponse,
        Encryption,
        FabricAddressItem,
        FabricAddressListResponse,
        FreeswitchConnectorCreateRequest,
        FreeswitchConnectorListResponse,
        FreeswitchConnectorResponse,
        FreeswitchConnectorUpdateRequest,
        Layout,
        PhoneNumberAddress,
        PhoneNumberAddressCreateRequest,
        PhoneNumberAddressListResponse,
        PhoneNumberAddressUpdateRequest,
        PhoneRouteResponse,
        RelayApplicationCreateRequest,
        RelayApplicationListResponse,
        RelayApplicationResponse,
        RelayApplicationUpdateRequest,
        ResourceAddressListResponse,
        ResourceListResponse,
        ResourceResponse,
        ResourceResponseSipEndpoint,
        SWMLWebhookCreateRequest,
        SWMLWebhookListResponse,
        SWMLWebhookResponse,
        SWMLWebhookUpdateRequest,
        SipAddress,
        SipAddressCreateRequest,
        SipAddressListResponse,
        SipAddressUpdateRequest,
        SipEndpointCreateRequest,
        SipEndpointListResponse,
        SipEndpointResponse,
        SipEndpointUpdateRequest,
        SipGatewayEncryption,
        SipGatewayListResponse,
        SipGatewayRequest,
        SipGatewayRequestUpdate,
        SipGatewayResponse,
        SubscriberGuestTokenCreateResponse,
        SubscriberListResponse,
        SubscriberRefreshTokenResponse,
        SubscriberRequest,
        SubscriberResponse,
        SubscriberSIPEndpoint,
        SubscriberSipEndpointListResponse,
        SubscriberTokenResponse,
        SubscriberUpdateRequest,
        SwmlScriptCreateRequest,
        SwmlScriptListResponse,
        SwmlScriptResponse,
        SwmlScriptUpdateRequest,
        UsedForType,
        WhatsappNumberAddressResponse,
        jwt,
        uuid,
    )


class AliasAddresses(
    CrudResource[
        "AliasAddressListResponse",
        "AliasAddress",
        "AliasAddressCreateRequest",
        "AliasAddressUpdateRequest",
    ]
):
    """Typed resource for ``/addresses/alias`` (generated).

    Bound to ``/api/fabric/addresses/alias``; construct it as ``AliasAddresses(http)``
    with the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/fabric/addresses/alias")

    @_required_via_extras("name", "resource_id")
    def create(  # type: ignore[override]
        self,
        *,
        name: str,
        resource_id: uuid,
        display_name: str | None = None,
        channels: list[Literal["audio", "messaging", "video"]] | None = None,
        codecs: list[
            Literal[
                "OPUS",
                "OPUS@48000H@20I",
                "OPUS@24000H@20I",
                "OPUS@16000H@20I",
                "OPUS@8000H@20I",
                "G722",
                "PCMU",
                "PCMA",
                "G729",
                "VP8",
                "H264",
            ]
        ]
        | None = None,
        context: Literal["private", "public"] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> AliasAddress:
        """Creates an alias address that forwards to an existing resource in your project.

        `name` and `resource_id` are required; `display_name` defaults to `name`,
        `channels` to all three, `codecs` to none, and `context` to `public`. The
        handler resource can't be changed later: to point an alias at a different
        resource, delete it and create a new one.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Calling_, _Fax_, _Messaging_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            name: URL-safe name for the alias — lowercase letters and numbers, with
                underscores or dashes in place of spaces. Dashes can't start or end the
                name or appear twice in a row. Must be unique within its context and is
                used to build the alias's address.
            resource_id: ID of the resource that handles calls and messages to this
                alias. Must reference a resource in your project. Cannot be changed
                after creation: to point an alias at a different resource, delete it and
                create a new one.
            display_name: Human-friendly label for the alias. Defaults to `name`.
            channels: Channels to enable on the alias. At least one is required.
                Defaults to all three.
            codecs: Codecs to enable for calls to the alias. Defaults to none.
            context: Access context to create the alias in. Defaults to `public`.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            The request has succeeded and a new resource has been created as a result.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "name": name,
                "display_name": display_name,
                "resource_id": resource_id,
                "channels": channels,
                "codecs": codecs,
                "context": context,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "AliasAddress",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def update(
        self,
        id: str,
        /,
        *,
        name: str | None = None,
        display_name: str | None = None,
        channels: list[Literal["audio", "messaging", "video"]] | None = None,
        codecs: list[
            Literal[
                "OPUS",
                "OPUS@48000H@20I",
                "OPUS@24000H@20I",
                "OPUS@16000H@20I",
                "OPUS@8000H@20I",
                "G722",
                "PCMU",
                "PCMA",
                "G729",
                "VP8",
                "H264",
            ]
        ]
        | None = None,
        context: Literal["private", "public"] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> AliasAddress:
        """Partially updates an alias address by ID; omitted fields keep their current values.

        Use it to rename the alias, change its display name, channels, or codecs, or
        move it between the `public` and `private` contexts. `resource_id` isn't
        accepted: to point an alias at a different resource, delete it and create a new
        one. An ID that belongs to a different kind of address, such as a SIP address,
        returns a 404.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Calling_, _Fax_, _Messaging_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of a FabricAddress.
            name: URL-safe name for the alias — lowercase letters and numbers, with
                underscores or dashes in place of spaces. Dashes can't start or end the
                name or appear twice in a row. Must be unique within its context. Keeps
                the current value when omitted.
            display_name: Human-friendly label for the alias.
            channels: Channels to enable on the alias. At least one is required.
            codecs: Codecs to enable for calls to the alias.
            context: Access context to move the alias to. Only changed when supplied;
                otherwise the alias stays in its current context.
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
                "display_name": display_name,
                "channels": channels,
                "codecs": codecs,
                "context": context,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "AliasAddress",
            self._http.patch(
                self._path(id), body=body, request_options=request_options
            ),
        )


class SipAddresses(
    CrudResource[
        "SipAddressListResponse",
        "SipAddress",
        "SipAddressCreateRequest",
        "SipAddressUpdateRequest",
    ]
):
    """Typed resource for ``/addresses/sip`` (generated).

    Bound to ``/api/fabric/addresses/sip``; construct it as ``SipAddresses(http)`` with
    the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/fabric/addresses/sip")

    @_required_via_extras("name", "calling_handler_resource_id")
    def create(  # type: ignore[override]
        self,
        *,
        name: str,
        calling_handler_resource_id: uuid,
        user: str | None = None,
        context_id: uuid | None = None,
        ip_auth_enabled: bool | None = None,
        ip_auth: list[str] | None = None,
        codecs: list[
            Literal[
                "OPUS",
                "OPUS@48000H@20I",
                "OPUS@24000H@20I",
                "OPUS@16000H@20I",
                "OPUS@8000H@20I",
                "G722",
                "PCMU",
                "PCMA",
                "G729",
                "VP8",
                "H264",
            ]
        ]
        | None = None,
        ciphers: list[
            Literal[
                "AEAD_AES_256_GCM_8",
                "AES_256_CM_HMAC_SHA1_80",
                "AES_CM_128_HMAC_SHA1_80",
                "AES_256_CM_HMAC_SHA1_32",
                "AES_CM_128_HMAC_SHA1_32",
            ]
        ]
        | None = None,
        encryption: Literal["required", "optional", "forbidden"] | None = None,
        password: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> SipAddress:
        """Creates a standalone SIP Address with a SIP URI, registration password, media and IP-authentication settings, and a resource that handles inbound calls.

        Use it when an external SIP device or system must register to or dial a
        dedicated URI. Use [Create SIP
        credential](https://signalwire.com/docs/apis/rest/sip-credentials/create-sip-credential)
        for a device credential managed as a Fabric resource, or [Create E911
        address](https://signalwire.com/docs/apis/rest/e-911-addresses/create-address)
        for a physical emergency-service location.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Calling_, _Fax_, _Messaging_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            name: URL-safe name for the SIP address — lowercase letters, numbers, and
                hyphens only (no spaces or other special characters). Must be unique
                within the project and is used to build the address's SIP URI.
            calling_handler_resource_id: ID of the resource that handles inbound calls
                to this address. Must reference a resource in the caller's project.
            user: SIP username used to reach this address (no spaces). Defaults to `*`,
                which accepts any username. Together with the address's Domain, must be
                unique across your SignalWire account.
            context_id: ID of the Domain this address should be grouped under. Must
                exist in your project. Defaults to your project's default Domain.
            ip_auth_enabled: Whether to enforce IP authentication for this address.
            ip_auth: Whitelisted IP/CIDR entries. Required (at least one) when
                `ip_auth_enabled` is `true`. Maximum 256 entries.
            codecs: Non-empty subset of enabled codecs.
            ciphers: Non-empty subset of enabled SRTP ciphers.
            encryption: SRTP encryption requirement for calls to this address.
            password: Write-only SIP registration password. Never returned in any
                response.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            The request has succeeded and a new resource has been created as a result.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "name": name,
                "user": user,
                "context_id": context_id,
                "calling_handler_resource_id": calling_handler_resource_id,
                "ip_auth_enabled": ip_auth_enabled,
                "ip_auth": ip_auth,
                "codecs": codecs,
                "ciphers": ciphers,
                "encryption": encryption,
                "password": password,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "SipAddress",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def update(
        self,
        id: str,
        /,
        *,
        name: str | None = None,
        user: str | None = None,
        context_id: uuid | None = None,
        ip_auth_enabled: bool | None = None,
        ip_auth: list[str] | None = None,
        codecs: list[
            Literal[
                "OPUS",
                "OPUS@48000H@20I",
                "OPUS@24000H@20I",
                "OPUS@16000H@20I",
                "OPUS@8000H@20I",
                "G722",
                "PCMU",
                "PCMA",
                "G729",
                "VP8",
                "H264",
            ]
        ]
        | None = None,
        ciphers: list[
            Literal[
                "AEAD_AES_256_GCM_8",
                "AES_256_CM_HMAC_SHA1_80",
                "AES_CM_128_HMAC_SHA1_80",
                "AES_256_CM_HMAC_SHA1_32",
                "AES_CM_128_HMAC_SHA1_32",
            ]
        ]
        | None = None,
        encryption: Literal["required", "optional", "forbidden"] | None = None,
        password: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> SipAddress:
        """Partially updates a standalone SIP Address by ID; omitted fields retain their current values.

        Use it to change the URI name, Domain, registration password, media, encryption,
        or IP-authentication settings. `calling_handler_resource_id` cannot be changed
        through this operation. SIP Credentials and generic resource addresses have
        separate management endpoints.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Calling_, _Fax_, _Messaging_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of a FabricAddress.
            name: URL-safe name for the SIP address — lowercase letters, numbers, and
                hyphens only (no spaces or other special characters). Must be unique
                within the project. Defaults to the current value when omitted.
            user: SIP username used to reach this address (no spaces). Together with the
                address's Domain, must be unique across your SignalWire account.
            context_id: ID of the Domain this address should be grouped under. Must
                exist in your project. Defaults to the address's current Domain when
                omitted.
            ip_auth_enabled: Whether to enforce IP authentication for this address.
            ip_auth: Whitelisted IP/CIDR entries. Required (at least one) when
                `ip_auth_enabled` is `true`. Maximum 256 entries.
            codecs: Non-empty subset of enabled codecs.
            ciphers: Non-empty subset of enabled SRTP ciphers.
            encryption: SRTP encryption requirement for calls to this address.
            password: Write-only SIP registration password. Never returned in any
                response.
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
                "user": user,
                "context_id": context_id,
                "ip_auth_enabled": ip_auth_enabled,
                "ip_auth": ip_auth,
                "codecs": codecs,
                "ciphers": ciphers,
                "encryption": encryption,
                "password": password,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "SipAddress",
            self._http.patch(
                self._path(id), body=body, request_options=request_options
            ),
        )


class PhoneNumberAddresses(
    CrudResource[
        "PhoneNumberAddressListResponse",
        "PhoneNumberAddress",
        "PhoneNumberAddressCreateRequest",
        "PhoneNumberAddressUpdateRequest",
    ]
):
    """Typed resource for ``/addresses/phone`` (generated).

    Bound to ``/api/fabric/addresses/phone``; construct it as
    ``PhoneNumberAddresses(http)`` with the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/fabric/addresses/phone")

    @_required_via_extras("resource_id", "handler_type")
    def create(  # type: ignore[override]
        self,
        *,
        resource_id: uuid,
        handler_type: Literal["calling", "messaging"],
        phone_number_id: uuid | None = None,
        number: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> PhoneNumberAddress:
        """Links a resource to an unassigned channel of a phone number you own, so inbound calls or messages to that number reach the resource.

        Reference the number by `phone_number_id` or by its E.164 `number`, and pick the
        channel with `handler_type`. The address for that channel already exists, so
        this operation sets its resource rather than creating a new address, and it
        never purchases a number. [Assign Resource to phone
        route](https://signalwire.com/docs/apis/rest/phone-routes/assign-resource-phone-route)
        does the same from the resource's side.

        A `422` response names the problem in its `code`:

        - `missing_required_parameter`: `resource_id` or `handler_type` is blank, or
          neither `phone_number_id` nor `number` was provided.
        - `invalid_parameter`: `handler_type` is not `calling` or `messaging`.
        - `provided_id_is_unrecognized`: the number is not owned by your project, or
          `resource_id` is not a resource in it.
        - `invalid_resource_type`: the resource can't handle the chosen channel.
        - `already_assigned`: the channel already has a resource. Use [Update the
          resource for a phone
          number](https://signalwire.com/docs/apis/rest/phone-number-addresses/update-phone-number-address)
          to re-point it instead.

        **Warning:** This API is in beta and may change.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Calling_, _Fax_, _Messaging_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            resource_id: ID of the resource that should handle the channel. Must be a
                resource in your project of a type that can handle the chosen channel —
                for example, only messaging-capable resources can handle `messaging`.
            handler_type: The channel to link the resource to: `calling` for inbound
                calls or `messaging` for inbound messages. The channel must not already
                have a resource assigned.
            phone_number_id: ID of a phone number your project owns. Provide this or
                `number`.
            number: A phone number your project owns, in E.164 format. Other common
                formats are accepted and normalized to E.164. Provide this or
                `phone_number_id`.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            The request has succeeded and a new resource has been created as a result.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "phone_number_id": phone_number_id,
                "number": number,
                "resource_id": resource_id,
                "handler_type": handler_type,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "PhoneNumberAddress",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def update(
        self,
        id: str,
        /,
        *,
        name: str | None = None,
        resource_id: uuid | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> PhoneNumberAddress:
        """Renames a phone number address, re-points its channel to a different resource, or both; omitted fields keep their current values.

        The channel itself is fixed: `handler_type` can't be changed, so to hand a
        number's other channel to a resource, update that channel's own address.
        Renaming the address also renames the phone number.

        A `422` response names the problem in its `code`:

        - `invalid_parameter`: `name` is not URL-safe or is longer than 256 characters.
        - `provided_id_is_unrecognized`: `resource_id` is not a resource in your
          project.
        - `invalid_resource_type`: the resource can't handle this address's channel.

        **Warning:** This API is in beta and may change.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Calling_, _Fax_, _Messaging_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of a FabricAddress.
            name: New name for the phone number address — lowercase letters, numbers,
                underscores, and hyphens only (no spaces or other special characters),
                up to 256 characters. Also renames the phone number. Defaults to the
                current value when omitted.
            resource_id: ID of the resource that should handle the channel from now on.
                Must be a resource in your project of a type that can handle the
                address's channel. Defaults to the current value when omitted.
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
            for k, v in {"name": name, "resource_id": resource_id}.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "PhoneNumberAddress",
            self._http.patch(
                self._path(id), body=body, request_options=request_options
            ),
        )


class FabricAddresses(ReadResource["FabricAddressListResponse", "FabricAddressItem"]):
    """Typed resource for ``/addresses`` (generated).

    Bound to ``/api/fabric/addresses``; construct it as ``FabricAddresses(http)`` with
    the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/fabric/addresses")

    def delete(
        self, id: str, *, request_options: RequestOptions | None = None
    ) -> dict[str, Any]:
        """Deletes addresses.

        Args:
            id: Unique ID of a FabricAddress.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The decoded JSON response (an empty dict when the server sends no body).
        """
        return cast(
            "dict[str, Any]",
            self._http.delete(self._path(id), request_options=request_options),
        )


class GenericResources(BaseResource):
    """Typed resource for ``/resources`` (generated).

    Bound to ``/api/fabric/resources``; construct it as ``GenericResources(http)`` with
    the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/fabric/resources")

    def list(
        self, *, request_options: RequestOptions | None = None, **params: Any
    ) -> ResourceListResponse:
        """Lists every supported Fabric resource in your SignalWire project, regardless of type.

        Use it for project-wide inventory or when you do not yet know whether an ID
        belongs to an AI Agent, script, SIP resource, or another resource type. Use a
        type-specific collection such as [SWML
        Scripts](https://signalwire.com/docs/apis/rest/swml-scripts/list-swml-scripts)
        or [SIP
        Credentials](https://signalwire.com/docs/apis/rest/sip-credentials/list-sip-credentials)
        to create resources or work with their full configuration.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``page_number``: The page number to retrieve (0-indexed).
                - ``page_size``: The number of items per page (1-1000).
                - ``page_token``: Token for cursor-based pagination. Required when
                  page_number > 0.
                - ``type``: Filter resources by type.

        Returns:
            The request has succeeded.
        """
        return cast(
            "ResourceListResponse",
            self._http.get(
                self._base_path, params=params or None, request_options=request_options
            ),
        )

    def get(
        self, id: str, *, request_options: RequestOptions | None = None, **params: Any
    ) -> ResourceResponse:
        """Retrieves a Fabric resource from your SignalWire project without requiring its type in advance.

        The response identifies what the resource is; use that resource type's own get
        operation when you need its full configuration.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of a Resource.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            The request has succeeded.
        """
        return cast(
            "ResourceResponse",
            self._http.get(
                self._path(id), params=params or None, request_options=request_options
            ),
        )

    def delete(
        self, id: str, *, request_options: RequestOptions | None = None
    ) -> dict[str, Any]:
        """Deletes a Fabric resource from your SignalWire project without requiring its type in advance.

        Use the type-specific delete operation instead when your application already
        knows the resource family and should make that intent explicit.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of a Resource.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The decoded JSON response (an empty dict when the server sends no body).
        """
        return cast(
            "dict[str, Any]",
            self._http.delete(self._path(id), request_options=request_options),
        )

    def list_addresses(
        self, id: str, *, request_options: RequestOptions | None = None, **params: Any
    ) -> ResourceAddressListResponse:
        """Returns the project-scoped resource addresses assigned to any resource identified by ID.

        Use it from project administration code when the resource type is not known in
        advance; typed resource groups expose equivalent address lists alongside their
        type-specific fields. Subscriber clients must use the SAT-authenticated [List
        Resource Addresses from a
        Client](https://signalwire.com/docs/apis/rest/addresses/list-resource-addresses-client)
        operation instead.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: The unique identifier of the Resource.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``page_number``: The page number to retrieve (0-indexed).
                - ``page_size``: The number of items per page (1-1000).
                - ``page_token``: Token for cursor-based pagination. Required when
                  page_number > 0.

        Returns:
            The request has succeeded.
        """
        return cast(
            "ResourceAddressListResponse",
            self._http.get(
                self._path(id, "addresses"),
                params=params or None,
                request_options=request_options,
            ),
        )

    @_required_via_extras("phone_route_id", "handler")
    def assign_phone_route(
        self,
        id: str,
        *,
        phone_route_id: uuid,
        handler: UsedForType,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> PhoneRouteResponse:
        """Assigns an existing Fabric resource as a phone number's calling or messaging handler.

        Use it when inbound traffic to an owned number should run an AI Agent, script,
        Call Flow, Relay Application, or another resource. This operation does not
        purchase or import the number; use [Purchase phone
        number](https://signalwire.com/docs/apis/rest/phone-numbers/purchase-phone-number)
        or [Import phone
        number](https://signalwire.com/docs/apis/rest/phone-numbers/create-imported-phone-number)
        first when needed.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: The unique identifier of the Resource.
            phone_route_id: The id of the phone route.
            handler: Indicates if the resource should be assigned to a `calling` or
                `messaging` handler.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            The request has succeeded and a new resource has been created as a result.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {"phone_route_id": phone_route_id, "handler": handler}.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "PhoneRouteResponse",
            self._http.post(
                self._path(id, "phone_routes"),
                body=body,
                request_options=request_options,
            ),
        )

    @_required_via_extras("domain_application_id")
    def assign_domain_application(
        self,
        id: str,
        *,
        domain_application_id: uuid,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> DomainApplicationResponse:
        """Assigns an existing resource as the calling handler for a SIP Domain Application, so inbound SIP calls to that Domain Application run the resource.

        Use it when the Domain Application already exists and its handler should be a
        Fabric resource such as an AI Agent, Call Flow, or SIP Gateway. Use [Create
        domain
        application](https://signalwire.com/docs/apis/rest/domain-applications/create-domain-application)
        to create and configure the SIP-facing Domain Application itself.

        **Note:** Currently only supports `calling` as a handler and automatically
        defaults to it.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: The unique identifier of the Resource.
            domain_application_id: The id of the domain application you wish to assign a
                resource to.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            Response containing a single domain application.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {"domain_application_id": domain_application_id}.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "DomainApplicationResponse",
            self._http.post(
                self._path(id, "domain_applications"),
                body=body,
                request_options=request_options,
            ),
        )

    @_required_via_extras("sip_endpoint_id")
    def assign_sip_endpoint(
        self,
        id: str,
        *,
        sip_endpoint_id: uuid,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> ResourceResponseSipEndpoint:
        """Assigns an existing resource as the calling handler for a SIP Credential.

        Use it when calls placed by the registered SIP device should run that resource's
        instructions. This operation does not create a credential; use [Create SIP
        credential](https://signalwire.com/docs/apis/rest/sip-credentials/create-sip-credential)
        first when the device does not yet have one.

        **Note:** Currently only supports `calling` as a handler and automatically
        defaults to it.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: The unique identifier of the Resource.
            sip_endpoint_id: The unique identifier of the SIP endpoint.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            The request has succeeded and a new resource has been created as a result.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {"sip_endpoint_id": sip_endpoint_id}.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "ResourceResponseSipEndpoint",
            self._http.post(
                self._path(id, "sip_endpoints"),
                body=body,
                request_options=request_options,
            ),
        )

    @_required_via_extras("whatsapp_number_id", "handler")
    def assign_whatsapp_number(
        self,
        id: str,
        *,
        whatsapp_number_id: uuid,
        handler: UsedForType,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> WhatsappNumberAddressResponse:
        """Assigns an existing Resource as a WhatsApp number's calling or messaging handler, so every inbound call or message to the number runs that Resource.

        Find the number's ID with [List WhatsApp
        numbers](https://signalwire.com/docs/apis/rest/whatsapp/list-whatsapp-numbers).
        A number that already has an Address for the chosen channel is re-pointed at the
        new Resource; an Address it holds for the other channel is removed, because a
        WhatsApp number holds one Address at a time. Calling also requires voice to be
        enabled on the number, as described in [Enable voice on a WhatsApp
        number](https://signalwire.com/docs/platform/voice/whatsapp/enable-voice).

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: The unique identifier of the Resource.
            whatsapp_number_id: The SignalWire ID of the WhatsApp number, as returned by
                [List WhatsApp
                numbers](https://signalwire.com/docs/apis/rest/whatsapp/list-whatsapp-numbers).
            handler: Whether the Resource handles the number's `calling` or `messaging`
                traffic.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            The Address created for the WhatsApp number on the Resource.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "whatsapp_number_id": whatsapp_number_id,
                "handler": handler,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "WhatsappNumberAddressResponse",
            self._http.post(
                self._path(id, "whatsapp_numbers"),
                body=body,
                request_options=request_options,
            ),
        )


class AiAgents(
    FabricResource[
        "AIAgentListResponse",
        "AIAgentResponse",
        "AIAgentCreateRequest",
        "AIAgentUpdateRequest",
    ]
):
    """Typed resource for ``/resources/ai_agents`` (generated).

    Bound to ``/api/fabric/resources/ai_agents``; construct it as ``AiAgents(http)``
    with the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/fabric/resources/ai_agents")

    @_required_via_extras("name")
    def create(  # type: ignore[override]
        self,
        *,
        name: str,
        global_data: dict[str, Any] | None = None,
        hints: list[str] | None = None,
        languages: list[AIAgentLanguage] | None = None,
        params: AIParams | None = None,
        post_prompt: AIAgentPostPrompt | None = None,
        post_prompt_url: str | None = None,
        pronounce: list[AIAgentPronounce] | None = None,
        prompt: AIAgentPrompt | None = None,
        SWAIG: AIAgentSWAIG | None = None,
        post_prompt_auth_user: str | None = None,
        post_prompt_auth_password: str | None = None,
        multilingual: dict[str, Any] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> AIAgentResponse:
        """Creates a custom AI Agent in your SignalWire project.

        The new agent becomes a reusable Fabric resource for conversational calls and
        can be reached through resource addresses or assigned as a call handler. Use a
        [Dialogflow
        Agent](https://signalwire.com/docs/apis/rest/ai-agents/ai-agents-dialogflow/list-dialogflow-agents)
        for an existing Dialogflow integration, or [Create call
        flow](https://signalwire.com/docs/apis/rest/call-flows/create-call-flow) for
        visual, deterministic call logic.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            name: Name of the AI Agent.
            global_data: A key-value object for storing data that persists throughout
                the AI session. Can be set initially in the SWML script or modified
                during the conversation using the set_global_data action. The
                global_data object is accessible everywhere in the AI session: prompts,
                AI parameters, and SWML returned from SWAIG functions. Access properties
                using template strings (e.g. ${global_data.property_name}).
            hints: Hints help the AI agent understand certain words or phrases better.
                Words that can commonly be misinterpreted can be added to the hints to
                help the AI speak more accurately.

                See [`ai.hints` in the SWML
                reference](https://signalwire.com/docs/swml/reference/calling/ai#aihints).
            languages: An array of JSON objects defining supported languages in the
                conversation. Mutually exclusive with `multilingual`: if both are set,
                `multilingual` is used and this array is ignored.

                See [`ai.languages` in the SWML
                reference](https://signalwire.com/docs/swml/reference/calling/ai#ailanguages).
            params: A JSON object containing parameters as key-value pairs.

                See [`ai.params` in the SWML
                reference](https://signalwire.com/docs/swml/reference/calling/ai#aiparams).
            post_prompt: The final set of instructions and configuration settings to
                send to the agent.

                See [`ai.post_prompt` in the SWML
                reference](https://signalwire.com/docs/swml/reference/calling/ai#aipost_prompt).
            post_prompt_url: The URL to which to send status callbacks and reports.
                Authentication can also be set in the url in the format of
                `username:password@url`.
            pronounce: An array of JSON objects to clarify the AI's pronunciation of
                words or expressions.

                See [`ai.pronounce` in the SWML
                reference](https://signalwire.com/docs/swml/reference/calling/ai#aipronounce).
            prompt: Defines the AI agent's personality, goals, behaviors, and
                instructions for handling conversations. The prompt establishes how the
                agent should interact with callers, what information it should gather,
                and how it should respond to various scenarios. It is recommended to
                write prompts using markdown formatting.

                See [`ai.prompt` in the SWML
                reference](https://signalwire.com/docs/swml/reference/calling/ai#aiprompt).
            SWAIG: An array of JSON objects to create user-defined functions/endpoints
                that can be executed during the dialogue.

                See [`ai.SWAIG` in the SWML
                reference](https://signalwire.com/docs/swml/reference/calling/ai#aiswaig).
            post_prompt_auth_user: The username for authenticating to the post-prompt
                URL.
            post_prompt_auth_password: The password for authenticating to the
                post-prompt URL.
            multilingual: Multilingual configuration for the agent.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            The request has succeeded and a new resource has been created as a result.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "global_data": global_data,
                "hints": hints,
                "languages": languages,
                "params": params,
                "post_prompt": post_prompt,
                "post_prompt_url": post_prompt_url,
                "pronounce": pronounce,
                "prompt": prompt,
                "SWAIG": SWAIG,
                "name": name,
                "post_prompt_auth_user": post_prompt_auth_user,
                "post_prompt_auth_password": post_prompt_auth_password,
                "multilingual": multilingual,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "AIAgentResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def update(
        self,
        id: str,
        /,
        *,
        global_data: dict[str, Any] | None = None,
        hints: list[str] | None = None,
        languages: list[AIAgentLanguage] | None = None,
        params: AIParams | None = None,
        post_prompt: AIAgentPostPrompt | None = None,
        post_prompt_url: str | None = None,
        pronounce: list[AIAgentPronounce] | None = None,
        prompt: AIAgentPrompt | None = None,
        SWAIG: AIAgentSWAIG | None = None,
        name: str | None = None,
        post_prompt_auth_user: str | None = None,
        post_prompt_auth_password: str | None = None,
        multilingual: dict[str, Any] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> AIAgentResponse:
        """Updates how an existing custom AI Agent behaves in conversations.

        Use it for an agent configured directly in your SignalWire project; update a
        linked Dialogflow resource with [Update Dialogflow
        agent](https://signalwire.com/docs/apis/rest/ai-agents/ai-agents-dialogflow/update-dialogflow-agent).

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of an AI Agent.
            global_data: A key-value object for storing data that persists throughout
                the AI session. Can be set initially in the SWML script or modified
                during the conversation using the set_global_data action. The
                global_data object is accessible everywhere in the AI session: prompts,
                AI parameters, and SWML returned from SWAIG functions. Access properties
                using template strings (e.g. ${global_data.property_name}).
            hints: Hints help the AI agent understand certain words or phrases better.
                Words that can commonly be misinterpreted can be added to the hints to
                help the AI speak more accurately.

                See [`ai.hints` in the SWML
                reference](https://signalwire.com/docs/swml/reference/calling/ai#aihints).
            languages: An array of JSON objects defining supported languages in the
                conversation. Mutually exclusive with `multilingual`: if both are set,
                `multilingual` is used and this array is ignored.

                See [`ai.languages` in the SWML
                reference](https://signalwire.com/docs/swml/reference/calling/ai#ailanguages).
            params: A JSON object containing parameters as key-value pairs.

                See [`ai.params` in the SWML
                reference](https://signalwire.com/docs/swml/reference/calling/ai#aiparams).
            post_prompt: The final set of instructions and configuration settings to
                send to the agent.

                See [`ai.post_prompt` in the SWML
                reference](https://signalwire.com/docs/swml/reference/calling/ai#aipost_prompt).
            post_prompt_url: The URL to which to send status callbacks and reports.
                Authentication can also be set in the url in the format of
                `username:password@url`.
            pronounce: An array of JSON objects to clarify the AI's pronunciation of
                words or expressions.

                See [`ai.pronounce` in the SWML
                reference](https://signalwire.com/docs/swml/reference/calling/ai#aipronounce).
            prompt: Defines the AI agent's personality, goals, behaviors, and
                instructions for handling conversations. The prompt establishes how the
                agent should interact with callers, what information it should gather,
                and how it should respond to various scenarios. It is recommended to
                write prompts using markdown formatting.

                See [`ai.prompt` in the SWML
                reference](https://signalwire.com/docs/swml/reference/calling/ai#aiprompt).
            SWAIG: An array of JSON objects to create user-defined functions/endpoints
                that can be executed during the dialogue.

                See [`ai.SWAIG` in the SWML
                reference](https://signalwire.com/docs/swml/reference/calling/ai#aiswaig).
            name: Name of the AI Agent.
            post_prompt_auth_user: The username for authenticating to the post-prompt
                URL.
            post_prompt_auth_password: The password for authenticating to the
                post-prompt URL.
            multilingual: Multilingual configuration for the agent.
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
                "global_data": global_data,
                "hints": hints,
                "languages": languages,
                "params": params,
                "post_prompt": post_prompt,
                "post_prompt_url": post_prompt_url,
                "pronounce": pronounce,
                "prompt": prompt,
                "SWAIG": SWAIG,
                "name": name,
                "post_prompt_auth_user": post_prompt_auth_user,
                "post_prompt_auth_password": post_prompt_auth_password,
                "multilingual": multilingual,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "AIAgentResponse",
            self._http.patch(
                self._path(id), body=body, request_options=request_options
            ),
        )

    def list_voices(
        self, *, request_options: RequestOptions | None = None, **params: Any
    ) -> list[AIAgentVoice]:
        """Lists the text-to-speech voices available to AI Agents.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            The request has succeeded.
        """
        return cast(
            "list[AIAgentVoice]",
            self._http.get(
                self._path("voices"),
                params=params or None,
                request_options=request_options,
            ),
        )

    def list_conversation_logs(
        self,
        ai_agent_id: str,
        *,
        request_options: RequestOptions | None = None,
        **params: Any,
    ) -> AIAgentConversationLogListResponse:
        """Lists the conversations an AI Agent has had, newest first.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            ai_agent_id: Unique ID of a AI Agent.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``page_number``: The page number to retrieve (0-indexed).
                - ``page_size``: The number of items per page (1-1000).
                - ``page_token``: Token for cursor-based pagination. Required when
                  page_number > 0.

        Returns:
            The request has succeeded.
        """
        return cast(
            "AIAgentConversationLogListResponse",
            self._http.get(
                self._path(ai_agent_id, "conversation_logs"),
                params=params or None,
                request_options=request_options,
            ),
        )


class CallFlows(
    FabricResource[
        "CallFlowListResponse",
        "CallFlowResponse",
        "CallFlowCreateRequest",
        "CallFlowUpdateRequest",
    ]
):
    """Typed resource for ``/resources/call_flows`` (generated).

    Bound to ``/api/fabric/resources/call_flows``; construct it as ``CallFlows(http)``
    with the client's HTTP transport.
    """

    _update_method = "PUT"

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/fabric/resources/call_flows")

    @_required_via_extras("title")
    def create(  # type: ignore[override]
        self,
        *,
        title: str,
        flow_data: dict[str, Any] | str | None = None,
        relayml: dict[str, Any] | str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> CallFlowResponse:
        """Creates a visual Call Flow in your SignalWire project.

        The new flow becomes a reusable call handler that can be edited in Call Flow
        Builder and assigned to phone numbers or other routing resources. Use [Create
        SWML
        Script](https://signalwire.com/docs/apis/rest/swml-scripts/create-swml-script)
        for directly authored SWML, or [Create Relay
        application](https://signalwire.com/docs/apis/rest/relay-application/create-relay-application)
        for a Server SDK handler.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            title: The name of the Call Flow
            flow_data: The call flow's flow data, as a JSON object or a JSON string.
            relayml: The call flow's SWML document, as a JSON object or a JSON string.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            The request has succeeded and a new resource has been created as a result.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "title": title,
                "flow_data": flow_data,
                "relayml": relayml,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "CallFlowResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def update(
        self,
        id: str,
        /,
        *,
        title: str | None = None,
        document_version: int | None = None,
        flow_data: dict[str, Any] | str | None = None,
        relayml: dict[str, Any] | str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> CallFlowResponse:
        """Saves a new editable revision of a Call Flow in your SignalWire project.

        Supply the next required `document_version`, then make the saved revision live
        with [Deploy call flow
        version](https://signalwire.com/docs/apis/rest/call-flows/deploy-call-flow-version).
        Directly authored SWML belongs in [Update SWML
        Script](https://signalwire.com/docs/apis/rest/swml-scripts/update-swml-script).

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of a Call Flow.
            title: The name of the Call Flow
            document_version: The current revision of the call flow. Every update must
                increase this number.
            flow_data: The call flow's flow data, as a JSON object or a JSON string.
            relayml: The call flow's SWML document, as a JSON object or a JSON string.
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
                "title": title,
                "document_version": document_version,
                "flow_data": flow_data,
                "relayml": relayml,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "CallFlowResponse",
            self._http.put(self._path(id), body=body, request_options=request_options),
        )

    def list_addresses(  # type: ignore[override]
        self, id: str, *, request_options: RequestOptions | None = None, **params: Any
    ) -> CallFlowAddressListResponse:
        """Returns the project-scoped resource addresses assigned to one Call Flow.

        Use these callable handles to see how calls can reach the deployed visual flow;
        use [List call
        flows](https://signalwire.com/docs/apis/rest/call-flows/list-call-flows) for the
        resources themselves, or the SWML Script address operation for directly authored
        stored SWML.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: The unique identifier of the Call Flow.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``page_number``: The page number to retrieve (0-indexed).
                - ``page_size``: The number of items per page (1-1000).
                - ``page_token``: Token for cursor-based pagination. Required when
                  page_number > 0.

        Returns:
            The request has succeeded.
        """
        return cast(
            "CallFlowAddressListResponse",
            self._http.get(
                self._path(id, "addresses"),
                params=params or None,
                request_options=request_options,
            ),
        )

    def list_versions(
        self, id: str, *, request_options: RequestOptions | None = None, **params: Any
    ) -> CallFlowVersionListResponse:
        """Lists the saved revisions of one Call Flow.

        Use it to review the visual resource's history or select a version for
        deployment; use [Get call
        flow](https://signalwire.com/docs/apis/rest/call-flows/get-call-flow) for the
        current editable resource, or SWML Scripts when you do not need the Call Flow
        Builder deployment lifecycle.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: The unique identifier of the Call Flow.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``page_number``: The page number to retrieve (0-indexed).
                - ``page_size``: The number of items per page (1-1000).
                - ``page_token``: Token for cursor-based pagination. Required when
                  page_number > 0.

        Returns:
            The request has succeeded.
        """
        return cast(
            "CallFlowVersionListResponse",
            self._http.get(
                self._path(id, "versions"),
                params=params or None,
                request_options=request_options,
            ),
        )

    def deploy_version(
        self,
        id: str,
        body: CallFlowVersionDeployRequest,
        *,
        request_options: RequestOptions | None = None,
    ) -> CallFlowVersionDeployResponse:
        """Makes one saved Call Flow version active, selected by document version or version ID.

        Use it after updating a visual flow when that revision is ready to handle calls;
        updating the Call Flow saves a revision but does not replace this deployment
        step. Directly authored [SWML
        Scripts](https://signalwire.com/docs/apis/rest/swml-scripts/create-swml-script)
        do not use Call Flow versions.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: The unique identifier of the Call Flow.
            body: The request body (a ``CallFlowVersionDeployRequest``).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The request has succeeded and a new resource has been created as a result.
        """
        return cast(
            "CallFlowVersionDeployResponse",
            self._http.post(
                self._path(id, "versions"), body=body, request_options=request_options
            ),
        )


class ConferenceRooms(
    FabricResource[
        "ConferenceRoomListResponse",
        "ConferenceRoomResponse",
        "ConferenceRoomCreateRequest",
        "ConferenceRoomUpdateRequest",
    ]
):
    """Typed resource for ``/resources/conference_rooms`` (generated).

    Bound to ``/api/fabric/resources/conference_rooms``; construct it as
    ``ConferenceRooms(http)`` with the client's HTTP transport.
    """

    _update_method = "PUT"

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/fabric/resources/conference_rooms")

    @_required_via_extras("name")
    def create(  # type: ignore[override]
        self,
        *,
        name: str,
        display_name: str | None = None,
        description: str | None = None,
        join_from: str | None = None,
        join_until: str | None = None,
        max_members: int | None = None,
        quality: Literal["1080p", "720p"] | None = None,
        remove_at: str | None = None,
        remove_after_seconds_elapsed: int | None = None,
        layout: Layout | None = None,
        record_on_start: bool | None = None,
        enable_room_previews: bool | None = None,
        meta: dict[str, Any] | None = None,
        sync_audio_video: bool | None = None,
        tone_on_entry_and_exit: bool | None = None,
        room_join_video_off: bool | None = None,
        user_join_video_off: bool | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> ConferenceRoomResponse:
        """Creates a Fabric Conference Room resource that can be reached through resource addresses and used in call routing.

        Use it for a programmable, addressable video room; use [Create video
        conference](https://signalwire.com/docs/apis/rest/video/video-conferences/create-video-conference)
        for a managed hosted conference, or [Create
        room](https://signalwire.com/docs/apis/rest/video/rooms/create-room) for an
        SDK-based Video Room configuration.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            name: The name of the Conference Room
            display_name: Display name of the Conference Room
            description: The descrption of the Conference Room
            join_from: The time users are allowed to start joining the conference.
                Joining before this time will result in failure to join the conference.
            join_until: The time users are allowed to until the conference is locked.
                Attempting to join the conference after the set time will result in
                failure to join the conference.
            max_members: Maximum number of members allowed in the conference room
            quality: The viudeo quality of the Conference Room.
            remove_at: The time to remove all participants from the conference.
            remove_after_seconds_elapsed: The amount of time in seconds to remove a
                particpant from a conference after they join.
            layout: The video layout of the conference.
            record_on_start: Starts recording when the conference starts.
            enable_room_previews: Enables live video room previews for the conference.
            meta: Metadata of the conference.
            sync_audio_video: Syncs the participants audio and video.
            tone_on_entry_and_exit: Plays a tone when a participant joins or leaves the
                conference.
            room_join_video_off: Turns the conference video off when the participant
                joins the room if `true`.
            user_join_video_off: Turns the participants video off when the participant
                joins the room if `true`.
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
                "display_name": display_name,
                "description": description,
                "join_from": join_from,
                "join_until": join_until,
                "max_members": max_members,
                "quality": quality,
                "remove_at": remove_at,
                "remove_after_seconds_elapsed": remove_after_seconds_elapsed,
                "layout": layout,
                "record_on_start": record_on_start,
                "enable_room_previews": enable_room_previews,
                "meta": meta,
                "sync_audio_video": sync_audio_video,
                "tone_on_entry_and_exit": tone_on_entry_and_exit,
                "room_join_video_off": room_join_video_off,
                "user_join_video_off": user_join_video_off,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "ConferenceRoomResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def update(
        self,
        id: str,
        /,
        *,
        display_name: str | None = None,
        join_from: str | None = None,
        join_until: str | None = None,
        max_members: int | None = None,
        quality: Literal["1080p", "720p"] | None = None,
        remove_at: str | None = None,
        remove_after_seconds_elapsed: int | None = None,
        layout: Layout | None = None,
        record_on_start: bool | None = None,
        enable_room_previews: bool | None = None,
        meta: dict[str, Any] | None = None,
        sync_audio_video: bool | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> ConferenceRoomResponse:
        """Changes how a Fabric Conference Room schedules and runs sessions while preserving the same addressable project resource.

        Managed Video Conferences and SDK-based Video Rooms have separate update
        operations.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of a Conference Room.
            display_name: Display name of the Conference Room
            join_from: The time users are allowed to start joining the conference.
                Joining before this time will result in failure to join the conference.
            join_until: The time users are allowed to until the conference is locked.
                Attempting to join the conference after the set time will result in
                failure to join the conference.
            max_members: Maximum number of members allowed in the conference room
            quality: The viudeo quality of the Conference Room.
            remove_at: The time to remove all participants from the conference.
            remove_after_seconds_elapsed: The amount of time in seconds to remove a
                particpant from a conference after they join.
            layout: The video layout of the conference.
            record_on_start: Starts recording when the conference starts.
            enable_room_previews: Enables live video room previews for the conference.
            meta: Metadata of the conference.
            sync_audio_video: Syncs the participants audio and video.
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
                "display_name": display_name,
                "join_from": join_from,
                "join_until": join_until,
                "max_members": max_members,
                "quality": quality,
                "remove_at": remove_at,
                "remove_after_seconds_elapsed": remove_after_seconds_elapsed,
                "layout": layout,
                "record_on_start": record_on_start,
                "enable_room_previews": enable_room_previews,
                "meta": meta,
                "sync_audio_video": sync_audio_video,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "ConferenceRoomResponse",
            self._http.put(self._path(id), body=body, request_options=request_options),
        )

    def list_addresses(  # type: ignore[override]
        self, id: str, *, request_options: RequestOptions | None = None, **params: Any
    ) -> ConferenceRoomAddressListResponse:
        """Returns the project-scoped resource addresses assigned to one Fabric Conference Room.

        Use these callable handles to see how calls can reach the programmable room; use
        [Get conference
        room](https://signalwire.com/docs/apis/rest/conference-rooms/get-conference-room)
        for its video configuration. Managed Video Conferences and SDK-based Video Rooms
        are not addressed through this endpoint.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: The unique identifier of the Conference Room.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``page_number``: The page number to retrieve (0-indexed).
                - ``page_size``: The number of items per page (1-1000).
                - ``page_token``: Token for cursor-based pagination. Required when
                  page_number > 0.

        Returns:
            The request has succeeded.
        """
        return cast(
            "ConferenceRoomAddressListResponse",
            self._http.get(
                self._path(id, "addresses"),
                params=params or None,
                request_options=request_options,
            ),
        )


class CxmlApplications(BaseResource):
    """Typed resource for ``/resources/cxml_applications`` (generated).

    Bound to ``/api/fabric/resources/cxml_applications``; construct it as
    ``CxmlApplications(http)`` with the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/fabric/resources/cxml_applications")

    def list(
        self, *, request_options: RequestOptions | None = None, **params: Any
    ) -> CxmlApplicationListResponse:
        """Lists the project's addressable cXML Applications, which provide reusable voice and messaging routing.

        Use [cXML
        Webhooks](https://signalwire.com/docs/apis/rest/cxml-webhook/list-cxml-webhooks)
        when your server supplies cXML for each request.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``page_number``: The page number to retrieve (0-indexed).
                - ``page_size``: The number of items per page (1-1000).
                - ``page_token``: Token for cursor-based pagination. Required when
                  page_number > 0.

        Returns:
            The request has succeeded.
        """
        return cast(
            "CxmlApplicationListResponse",
            self._http.get(
                self._base_path, params=params or None, request_options=request_options
            ),
        )

    def get(
        self, id: str, *, request_options: RequestOptions | None = None, **params: Any
    ) -> CxmlApplicationResponse:
        """Retrieves one cXML Application resource by ID so you can inspect its voice and messaging routing.

        Use [List cXML
        applications](https://signalwire.com/docs/apis/rest/cxml-applications/list-cxml-applications)
        to discover IDs.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of a cXML Application.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            The request has succeeded.
        """
        return cast(
            "CxmlApplicationResponse",
            self._http.get(
                self._path(id), params=params or None, request_options=request_options
            ),
        )

    def update(
        self,
        id: str,
        *,
        name: str | None = None,
        call_request_url: str | None = None,
        call_request_method: Literal["GET", "POST"] | None = None,
        call_fallback_url: str | None = None,
        call_fallback_method: Literal["GET", "POST"] | None = None,
        call_status_url: str | None = None,
        call_status_method: Literal["GET", "POST"] | None = None,
        message_request_url: str | None = None,
        message_request_method: Literal["GET", "POST"] | None = None,
        message_fallback_url: str | None = None,
        message_fallback_method: Literal["GET", "POST"] | None = None,
        message_status_url: str | None = None,
        message_status_method: Literal["GET", "POST"] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> CxmlApplicationResponse:
        """Changes where a cXML Application sends voice and messaging requests and callbacks.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of a cXML Application.
            name: The name of the cXML application.
            call_request_url: The request URL for calls.
            call_request_method: The HTTP method for the call request URL.
            call_fallback_url: The fallback URL for calls.
            call_fallback_method: The HTTP method for the call fallback URL.
            call_status_url: The status callback URL for calls.
            call_status_method: The HTTP method for the call status callback URL.
            message_request_url: The request URL for messages.
            message_request_method: The HTTP method for the message request URL.
            message_fallback_url: The fallback URL for messages.
            message_fallback_method: The HTTP method for the message fallback URL.
            message_status_url: The status callback URL for messages.
            message_status_method: The HTTP method for the message status callback URL.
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
                "call_request_url": call_request_url,
                "call_request_method": call_request_method,
                "call_fallback_url": call_fallback_url,
                "call_fallback_method": call_fallback_method,
                "call_status_url": call_status_url,
                "call_status_method": call_status_method,
                "message_request_url": message_request_url,
                "message_request_method": message_request_method,
                "message_fallback_url": message_fallback_url,
                "message_fallback_method": message_fallback_method,
                "message_status_url": message_status_url,
                "message_status_method": message_status_method,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "CxmlApplicationResponse",
            self._http.put(self._path(id), body=body, request_options=request_options),
        )

    def delete(
        self, id: str, *, request_options: RequestOptions | None = None
    ) -> dict[str, Any]:
        """Deletes a cXML Application by resource ID, removing its addresses as well.

        An individual cXML Webhook is a separate resource with its own delete operation.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of a cXML Application.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The decoded JSON response (an empty dict when the server sends no body).
        """
        return cast(
            "dict[str, Any]",
            self._http.delete(self._path(id), request_options=request_options),
        )

    def list_addresses(
        self, id: str, *, request_options: RequestOptions | None = None, **params: Any
    ) -> CxmlApplicationAddressListResponse:
        """Returns the project-scoped resource addresses assigned to one cXML Application.

        Use these callable handles to see how calls or messages can reach its configured
        cXML handlers; use [List cXML
        applications](https://signalwire.com/docs/apis/rest/cxml-applications/list-cxml-applications)
        for the resources themselves, or the cXML Webhook address operation for an
        individual server-backed handler.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: The unique identifier of the cXML Application.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``page_number``: The page number to retrieve (0-indexed).
                - ``page_size``: The number of items per page (1-1000).
                - ``page_token``: Token for cursor-based pagination. Required when
                  page_number > 0.

        Returns:
            The request has succeeded.
        """
        return cast(
            "CxmlApplicationAddressListResponse",
            self._http.get(
                self._path(id, "addresses"),
                params=params or None,
                request_options=request_options,
            ),
        )


class CxmlScripts(
    FabricResource[
        "CXMLScriptListResponse",
        "CXMLScriptResponse",
        "CXMLScriptCreateRequest",
        "CXMLScriptUpdateRequest",
    ]
):
    """Typed resource for ``/resources/cxml_scripts`` (generated).

    Bound to ``/api/fabric/resources/cxml_scripts``; construct it as
    ``CxmlScripts(http)`` with the client's HTTP transport.
    """

    _update_method = "PUT"

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/fabric/resources/cxml_scripts")

    @_required_via_extras("contents", "name")
    def create(  # type: ignore[override]
        self,
        *,
        contents: str,
        name: str,
        status_callback_url: str | None = None,
        status_callback_method: Literal["GET"] | Literal["POST"] | None = None,
        script_type: Literal["calling", "faxing", "messaging"] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> CXMLScriptResponse:
        """Creates a resource that stores cXML instructions in SignalWire for a calling or messaging handler.

        Use it when the cXML can be managed as a Fabric resource; use [Create cXML
        webhook](https://signalwire.com/docs/apis/rest/cxml-webhook/create-cxml-webhook)
        when your server returns cXML per request.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            contents: The cXML script contents
            name: The name of the cXML script.
            status_callback_url: URL to send status callbacks to
            status_callback_method: HTTP method to use for status callbacks
            script_type: What the cXML script is used for.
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
                "contents": contents,
                "status_callback_url": status_callback_url,
                "status_callback_method": status_callback_method,
                "name": name,
                "script_type": script_type,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "CXMLScriptResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def update(
        self,
        id: str,
        /,
        *,
        contents: str | None = None,
        status_callback_url: str | None = None,
        status_callback_method: Literal["GET"] | Literal["POST"] | None = None,
        name: str | None = None,
        script_type: Literal["calling", "faxing", "messaging"] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> CXMLScriptResponse:
        """Changes a stored cXML Script while preserving its Fabric resource and addresses.

        Use [Update cXML
        webhook](https://signalwire.com/docs/apis/rest/cxml-webhook/update-cxml-webhook)
        for a server-backed handler.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of a cXML Script.
            contents: The cXML script contents
            status_callback_url: URL to send status callbacks to
            status_callback_method: HTTP method to use for status callbacks
            name: The name of the cXML script.
            script_type: What the cXML script is used for.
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
                "contents": contents,
                "status_callback_url": status_callback_url,
                "status_callback_method": status_callback_method,
                "name": name,
                "script_type": script_type,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "CXMLScriptResponse",
            self._http.put(self._path(id), body=body, request_options=request_options),
        )


class CxmlWebhooks(
    FabricResource[
        "CXMLWebhookListResponse",
        "CXMLWebhookResponse",
        "CXMLWebhookCreateRequest",
        "CXMLWebhookUpdateRequest",
    ]
):
    """Typed resource for ``/resources/cxml_webhooks`` (generated).

    Bound to ``/api/fabric/resources/cxml_webhooks``; construct it as
    ``CxmlWebhooks(http)`` with the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/fabric/resources/cxml_webhooks")

    @_required_via_extras("primary_request_url")
    def create(  # type: ignore[override]
        self,
        *,
        primary_request_url: str,
        name: str | None = None,
        used_for: CxmlWebhookUsedForType | None = None,
        primary_request_method: Literal["GET"] | Literal["POST"] | None = None,
        fallback_request_url: str | None = None,
        fallback_request_method: Literal["GET"] | Literal["POST"] | None = None,
        status_callback_url: str | None = None,
        status_callback_method: Literal["GET"] | Literal["POST"] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> CXMLWebhookResponse:
        """Creates a resource that requests cXML from your server when the handler runs.

        Use it when call or message instructions depend on current application state;
        use [Create cXML
        Script](https://signalwire.com/docs/apis/rest/cxml-scripts/create-cxml-script)
        when the cXML can be stored in SignalWire, or [Create SWML
        webhook](https://signalwire.com/docs/apis/rest/swml-webhook/create-swml-webhook)
        when the server returns SWML.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            primary_request_url: Primary request url of the CXML Webhook.
            name: Name of the CXML Webhook.
            used_for: Used for of the CXML Webhook.
            primary_request_method: Primary request method of the CXML Webhook.
            fallback_request_url: Fallback request url of the CXML Webhook.
            fallback_request_method: Fallback request method of the CXML Webhook.
            status_callback_url: Status callback url of the CXML Webhook.
            status_callback_method: Status callback method of the CXML Webhook.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            The request has succeeded and a new resource has been created as a result.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "name": name,
                "used_for": used_for,
                "primary_request_url": primary_request_url,
                "primary_request_method": primary_request_method,
                "fallback_request_url": fallback_request_url,
                "fallback_request_method": fallback_request_method,
                "status_callback_url": status_callback_url,
                "status_callback_method": status_callback_method,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "CXMLWebhookResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def update(
        self,
        id: str,
        /,
        *,
        name: str | None = None,
        used_for: CxmlWebhookUsedForType | None = None,
        primary_request_url: str | None = None,
        primary_request_method: Literal["GET"] | Literal["POST"] | None = None,
        fallback_request_url: str | None = None,
        fallback_request_method: Literal["GET"] | Literal["POST"] | None = None,
        status_callback_url: str | None = None,
        status_callback_method: Literal["GET"] | Literal["POST"] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> CXMLWebhookResponse:
        """Changes where and how a cXML Webhook requests instructions from your server.

        Use it when the server-backed handler's routing changes; use [Update cXML
        Script](https://signalwire.com/docs/apis/rest/cxml-scripts/update-cxml-script)
        for cXML stored in SignalWire.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of a CXML Webhook.
            name: Name of the CXML Webhook.
            used_for: Used for of the CXML Webhook.
            primary_request_url: Primary request url of the CXML Webhook.
            primary_request_method: Primary request method of the CXML Webhook.
            fallback_request_url: Fallback request url of the CXML Webhook.
            fallback_request_method: Fallback request method of the CXML Webhook.
            status_callback_url: Status callback url of the CXML Webhook.
            status_callback_method: Status callback method of the CXML Webhook.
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
                "used_for": used_for,
                "primary_request_url": primary_request_url,
                "primary_request_method": primary_request_method,
                "fallback_request_url": fallback_request_url,
                "fallback_request_method": fallback_request_method,
                "status_callback_url": status_callback_url,
                "status_callback_method": status_callback_method,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "CXMLWebhookResponse",
            self._http.patch(
                self._path(id), body=body, request_options=request_options
            ),
        )


class FreeswitchConnectors(
    FabricResource[
        "FreeswitchConnectorListResponse",
        "FreeswitchConnectorResponse",
        "FreeswitchConnectorCreateRequest",
        "FreeswitchConnectorUpdateRequest",
    ]
):
    """Typed resource for ``/resources/freeswitch_connectors`` (generated).

    Bound to ``/api/fabric/resources/freeswitch_connectors``; construct it as
    ``FreeswitchConnectors(http)`` with the client's HTTP transport.
    """

    _update_method = "PUT"

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/fabric/resources/freeswitch_connectors")

    @_required_via_extras("name", "token")
    def create(  # type: ignore[override]
        self,
        *,
        name: str,
        token: uuid,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> FreeswitchConnectorResponse:
        """Creates a resource for a FreeSWITCH deployment that has been connected with the supplied token.

        Use it when calls or messages should route to your own FreeSWITCH; use [Create
        Relay
        application](https://signalwire.com/docs/apis/rest/relay-application/create-relay-application)
        for a Relay Server SDK process, or [Create SIP
        gateway](https://signalwire.com/docs/apis/rest/sip-gateway/create-sip-gateway)
        for an external SIP destination.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            name: Name of the FreeSWITCH Connector
            token: FreeSWITCH token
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
            k: v for k, v in {"name": name, "token": token}.items() if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "FreeswitchConnectorResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def update(
        self,
        id: str,
        /,
        *,
        name: str | None = None,
        caller_id: str | None = None,
        send_as: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> FreeswitchConnectorResponse:
        """Changes how a connected FreeSWITCH deployment is identified when SignalWire routes communications through it.

        Relay Applications and SIP Gateways have separate update operations.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of a FreeSWITCH Connector.
            name: Name of the FreeSWITCH Connector
            caller_id: Caller ID for the connector
            send_as: Send as identifier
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
                "caller_id": caller_id,
                "send_as": send_as,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "FreeswitchConnectorResponse",
            self._http.put(self._path(id), body=body, request_options=request_options),
        )


class RelayApplications(
    FabricResource[
        "RelayApplicationListResponse",
        "RelayApplicationResponse",
        "RelayApplicationCreateRequest",
        "RelayApplicationUpdateRequest",
    ]
):
    """Typed resource for ``/resources/relay_applications`` (generated).

    Bound to ``/api/fabric/resources/relay_applications``; construct it as
    ``RelayApplications(http)`` with the client's HTTP transport.
    """

    _update_method = "PUT"

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/fabric/resources/relay_applications")

    @_required_via_extras("name", "topic")
    def create(  # type: ignore[override]
        self,
        *,
        name: str,
        topic: str,
        call_status_callback_url: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> RelayApplicationResponse:
        """Creates a resource that routes calls or messages to a Relay Server SDK application listening on the configured topic.

        Use it when your long-running server application will handle events through the
        Relay SDK; use [Create SWML
        webhook](https://signalwire.com/docs/apis/rest/swml-webhook/create-swml-webhook)
        for request-and-response HTTP handling, or [Create call
        flow](https://signalwire.com/docs/apis/rest/call-flows/create-call-flow) for
        visual call logic.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            name: Name of the Relay Application
            topic: Topic of the Relay Application
            call_status_callback_url: Call status callback URL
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
                "topic": topic,
                "call_status_callback_url": call_status_callback_url,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "RelayApplicationResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def update(
        self,
        id: str,
        /,
        *,
        name: str | None = None,
        topic: str | None = None,
        call_status_callback_url: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> RelayApplicationResponse:
        """Changes where a Relay Application sends events or call-status updates while preserving the same Fabric resource.

        Update a SWML Webhook or Call Flow through its own resource endpoint instead.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of a Relay Application.
            name: Name of the Relay Application
            topic: Topic of the Relay Application
            call_status_callback_url: Call status callback URL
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
                "topic": topic,
                "call_status_callback_url": call_status_callback_url,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "RelayApplicationResponse",
            self._http.put(self._path(id), body=body, request_options=request_options),
        )


class SipEndpoints(
    FabricResource[
        "SipEndpointListResponse",
        "SipEndpointResponse",
        "SipEndpointCreateRequest",
        "SipEndpointUpdateRequest",
    ]
):
    """Typed resource for ``/resources/sip_endpoints`` (generated).

    Bound to ``/api/fabric/resources/sip_endpoints``; construct it as
    ``SipEndpoints(http)`` with the client's HTTP transport.
    """

    _update_method = "PUT"

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/fabric/resources/sip_endpoints")

    @_required_via_extras("username", "password")
    def create(  # type: ignore[override]
        self,
        *,
        username: str,
        password: str,
        caller_id: str | None = None,
        send_as: str | None = None,
        ciphers: list[Ciphers] | None = None,
        codecs: list[Codecs] | None = None,
        encryption: Encryption | None = None,
        call_handler: CallHandlerType | None = None,
        calling_handler_resource_id: uuid | None | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> SipEndpointResponse:
        """Creates a project-scoped SIP Credential for a SIP device to register with SignalWire.

        Use it for a shared or independently managed device; use [Create Subscriber SIP
        credential](https://signalwire.com/docs/apis/rest/subscribers/sip-credentials/create-subscriber-sip-credential)
        when the credential belongs to a specific Subscriber. To attach an
        already-existing resource as the credential's outbound call handler, use [Assign
        Resource to SIP
        credential](https://signalwire.com/docs/apis/rest/sip-credentials/assign-resource-to-sip-credential)
        instead.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            username: The username of the Sip Endpoint
            password: The SIP endpoint's password.
            caller_id: The caller ID that will showup when dialing from this Sip
                Endpoint
            send_as: The Sip username that will show up on the calle's side. Overrides
                the username.
            ciphers: Ciphers that can be enabled for calls on this Sip Endpoint.
            codecs: Codecs that can be enabled for calls on this Sip Endpoint.
            encryption: The set encryption type on the Sip Endpoint.
            call_handler: Specify how the SIP endpoint will handle outbound calls.
                - **default**: The SIP endpoint will pull the outbound policy setting
                  from the [SIP Profile
                  Settings](https://my.signalwire.com?page=sip_profile/edit). This
                  allows centralized management of outbound call behavior across
                  multiple endpoints from a single configuration.
                - **passthrough**: The SIP endpoint will be allowed to dial PSTN
                  numbers. This permits outbound calling to traditional phone numbers
                  without restrictions.
                - **block-pstn**: The SIP endpoint will be blocked from dialing PSTN
                  numbers. Use this to restrict the endpoint from initiating calls to
                  the public telephone network.
                - **resource**: Outbound calls from this SIP endpoint will dial the
                  specified resource and execute its instructions. Requires setting
                  `calling_handler_resource_id` to a valid resource. This enables custom
                  call handling workflows for outbound calls. See the [Fabric REST
                  API](https://signalwire.com/docs/rest/signalwire-rest/endpoints/fabric)
                  for valid resource types.
            calling_handler_resource_id: If `call_handler` is set to `resource`, this
                field expects the id of the set resouce. Will be `null` otherwise.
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
                "username": username,
                "caller_id": caller_id,
                "send_as": send_as,
                "ciphers": ciphers,
                "codecs": codecs,
                "encryption": encryption,
                "call_handler": call_handler,
                "calling_handler_resource_id": calling_handler_resource_id,
                "password": password,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "SipEndpointResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def update(
        self,
        id: str,
        /,
        *,
        username: str | None = None,
        caller_id: str | None = None,
        send_as: str | None = None,
        ciphers: list[Ciphers] | None = None,
        codecs: list[Codecs] | None = None,
        encryption: Encryption | None = None,
        call_handler: CallHandlerType | None = None,
        calling_handler_resource_id: uuid | None | None = None,
        password: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> SipEndpointResponse:
        """Changes how a project-scoped SIP device registers with SignalWire or handles outbound calls.

        Update a Subscriber-owned credential through [Update Subscriber SIP
        credential](https://signalwire.com/docs/apis/rest/subscribers/sip-credentials/update-subscriber-sip-credential).

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of the SIP endpoint.
            username: The username of the Sip Endpoint
            caller_id: The caller ID that will showup when dialing from this Sip
                Endpoint
            send_as: The Sip username that will show up on the calle's side. Overrides
                the username.
            ciphers: Ciphers that can be enabled for calls on this Sip Endpoint.
            codecs: Codecs that can be enabled for calls on this Sip Endpoint.
            encryption: The set encryption type on the Sip Endpoint.
            call_handler: Specify how the SIP endpoint will handle outbound calls.
                - **default**: The SIP endpoint will pull the outbound policy setting
                  from the [SIP Profile
                  Settings](https://my.signalwire.com?page=sip_profile/edit). This
                  allows centralized management of outbound call behavior across
                  multiple endpoints from a single configuration.
                - **passthrough**: The SIP endpoint will be allowed to dial PSTN
                  numbers. This permits outbound calling to traditional phone numbers
                  without restrictions.
                - **block-pstn**: The SIP endpoint will be blocked from dialing PSTN
                  numbers. Use this to restrict the endpoint from initiating calls to
                  the public telephone network.
                - **resource**: Outbound calls from this SIP endpoint will dial the
                  specified resource and execute its instructions. Requires setting
                  `calling_handler_resource_id` to a valid resource. This enables custom
                  call handling workflows for outbound calls. See the [Fabric REST
                  API](https://signalwire.com/docs/rest/signalwire-rest/endpoints/fabric)
                  for valid resource types.
            calling_handler_resource_id: If `call_handler` is set to `resource`, this
                field will contain the id of the set resouce. Will be `null` otherwise.
            password: The SIP endpoint's password.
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
                "username": username,
                "caller_id": caller_id,
                "send_as": send_as,
                "ciphers": ciphers,
                "codecs": codecs,
                "encryption": encryption,
                "call_handler": call_handler,
                "calling_handler_resource_id": calling_handler_resource_id,
                "password": password,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "SipEndpointResponse",
            self._http.put(self._path(id), body=body, request_options=request_options),
        )


class SipGateways(
    FabricResource[
        "SipGatewayListResponse",
        "SipGatewayResponse",
        "SipGatewayRequest",
        "SipGatewayRequestUpdate",
    ]
):
    """Typed resource for ``/resources/sip_gateways`` (generated).

    Bound to ``/api/fabric/resources/sip_gateways``; construct it as
    ``SipGateways(http)`` with the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/fabric/resources/sip_gateways")

    @_required_via_extras("name", "uri", "encryption", "ciphers", "codecs")
    def create(  # type: ignore[override]
        self,
        *,
        name: str,
        uri: str,
        encryption: SipGatewayEncryption,
        ciphers: list[Ciphers],
        codecs: list[Codecs],
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> SipGatewayResponse:
        """Creates a SIP Gateway resource that forwards calls to an external SIP destination.

        Use it for outbound routing to a provider, PBX, or other SIP system that
        SignalWire dials. Use [Create SIP
        credential](https://signalwire.com/docs/apis/rest/sip-credentials/create-sip-credential)
        when the external device registers with SignalWire instead.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            name: Display name for the SIP Gateway.
            uri: External SIP URI.
            encryption: Specifies the encryption requirement for the SIP connection.
            ciphers: List of supported SIP ciphers.
            codecs: List of supported codecs for media transmission.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            The request has succeeded and a new resource has been created as a result.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "name": name,
                "uri": uri,
                "encryption": encryption,
                "ciphers": ciphers,
                "codecs": codecs,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "SipGatewayResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def update(
        self,
        id: str,
        /,
        *,
        name: str | None = None,
        uri: str | None = None,
        encryption: SipGatewayEncryption | None = None,
        ciphers: list[Ciphers] | None = None,
        codecs: list[Codecs] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> SipGatewayResponse:
        """Changes the destination or supported media settings of a SIP Gateway identified by resource ID.

        Use it when outbound SIP routing changes; update a registering device through
        [Update SIP
        credential](https://signalwire.com/docs/apis/rest/sip-credentials/update-sip-credential)
        instead.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of a SIP Gateway.
            name: Display name for the SIP Gateway.
            uri: External SIP URI.
            encryption: Specifies the encryption requirement for the SIP connection.
            ciphers: List of supported SIP ciphers.
            codecs: List of supported codecs for media transmission.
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
                "uri": uri,
                "encryption": encryption,
                "ciphers": ciphers,
                "codecs": codecs,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "SipGatewayResponse",
            self._http.patch(
                self._path(id), body=body, request_options=request_options
            ),
        )


class Subscribers(
    FabricResource[
        "SubscriberListResponse",
        "SubscriberResponse",
        "SubscriberRequest",
        "SubscriberUpdateRequest",
    ]
):
    """Typed resource for ``/resources/subscribers`` (generated).

    Bound to ``/api/fabric/resources/subscribers``; construct it as
    ``Subscribers(http)`` with the client's HTTP transport.
    """

    _update_method = "PUT"

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/fabric/resources/subscribers")

    @_required_via_extras("email")
    def create(  # type: ignore[override]
        self,
        *,
        email: str,
        password: str | None = None,
        first_name: str | None = None,
        last_name: str | None = None,
        display_name: str | None = None,
        job_title: str | None = None,
        country: str | None = None,
        company_name: str | None = None,
        time_zone: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> SubscriberResponse:
        """Creates a [Subscriber](https://signalwire.com/docs/platform/subscribers) resource for a known user, with sign-in credentials and optional profile fields.

        Use it when the user needs a persistent identity for Browser SDK or resource
        access; use [Create Subscriber guest
        token](https://signalwire.com/docs/apis/rest/subscribers/tokens/create-subscriber-guest-token)
        for temporary scoped access without a full account. Issue the new subscriber a
        client credential through [Create Subscriber
        token](https://signalwire.com/docs/apis/rest/subscribers/tokens/create-subscriber-token).

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            email: Email of the Subscriber.
            password: Password of the Subscriber. Defaults to a secure random password
                if not provided.
            first_name: First name of the Subscriber.
            last_name: Last name of the Subscriber.
            display_name: Display name of the Subscriber.
            job_title: Job title of the Subscriber.
            country: Country of the Subscriber.
            company_name: Company name of the Subscriber.
            time_zone: The subscriber's time zone. Defaults to GMT on create.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            The request has succeeded and a new resource has been created as a result.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "password": password,
                "email": email,
                "first_name": first_name,
                "last_name": last_name,
                "display_name": display_name,
                "job_title": job_title,
                "country": country,
                "company_name": company_name,
                "time_zone": time_zone,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "SubscriberResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def update(
        self,
        id: str,
        /,
        *,
        password: str | None = None,
        email: str | None = None,
        first_name: str | None = None,
        last_name: str | None = None,
        display_name: str | None = None,
        job_title: str | None = None,
        country: str | None = None,
        company_name: str | None = None,
        time_zone: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> SubscriberResponse:
        """Changes the profile or sign-in information for a persistent [Subscriber](https://signalwire.com/docs/platform/subscribers) identity in the project.

        Use [Create Subscriber
        token](https://signalwire.com/docs/apis/rest/subscribers/tokens/create-subscriber-token)
        or the refresh operation to manage a client's time-limited access.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of a Subscriber.
            password: Password of the Subscriber. Defaults to a secure random password
                if not provided.
            email: Email of the Subscriber.
            first_name: First name of the Subscriber.
            last_name: Last name of the Subscriber.
            display_name: Display name of the Subscriber.
            job_title: Job title of the Subscriber.
            country: Country of the Subscriber.
            company_name: Company name of the Subscriber.
            time_zone: The subscriber's time zone. Defaults to GMT on create.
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
                "password": password,
                "email": email,
                "first_name": first_name,
                "last_name": last_name,
                "display_name": display_name,
                "job_title": job_title,
                "country": country,
                "company_name": company_name,
                "time_zone": time_zone,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "SubscriberResponse",
            self._http.put(self._path(id), body=body, request_options=request_options),
        )

    def list_sip_endpoints(
        self,
        fabric_subscriber_id: str,
        *,
        request_options: RequestOptions | None = None,
        **params: Any,
    ) -> SubscriberSipEndpointListResponse:
        """Returns the SIP Credentials owned by one [Subscriber](https://signalwire.com/docs/platform/subscribers).

        Use this subscriber-scoped collection when each subscriber manages one or more
        registering SIP devices. Use the project-scoped [List SIP
        credentials](https://signalwire.com/docs/apis/rest/sip-credentials/list-sip-credentials)
        for shared or independently managed devices.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            fabric_subscriber_id: Unique ID of a Fabric Subscriber.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string. Recognized by
                this operation:
                - ``page_number``: The page number to retrieve (0-indexed).
                - ``page_size``: The number of items per page (1-1000).
                - ``page_token``: Token for cursor-based pagination. Required when
                  page_number > 0.
                - ``username``: Filter subscriber SIP endpoints by username.

        Returns:
            The request has succeeded.
        """
        return cast(
            "SubscriberSipEndpointListResponse",
            self._http.get(
                self._path(fabric_subscriber_id, "sip_endpoints"),
                params=params or None,
                request_options=request_options,
            ),
        )

    @_required_via_extras("username", "password")
    def create_sip_endpoint(
        self,
        fabric_subscriber_id: str,
        *,
        username: str,
        password: str,
        caller_id: str | None = None,
        send_as: str | None = None,
        ciphers: list[Ciphers] | None = None,
        codecs: list[Codecs] | None = None,
        encryption: Encryption | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> SubscriberSIPEndpoint:
        """Creates a SIP Credential owned by a specified [Subscriber](https://signalwire.com/docs/platform/subscribers), allowing that subscriber's SIP device to register with SignalWire.

        Use it for per-subscriber devices; use [Create SIP
        credential](https://signalwire.com/docs/apis/rest/sip-credentials/create-sip-credential)
        for a project-scoped credential not tied to a subscriber.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            fabric_subscriber_id: Unique ID of a Fabric Subscriber.
            username: Username of the Sip Endpoint.
            password: Password of the Sip Endpoint.
            caller_id: Caller ID of the Sip Endpoint.
            send_as: The Number to send as.
            ciphers: Ciphers of the Sip Endpoint.
            codecs: Codecs of the Sip Endpoint.
            encryption: Encryption requirement of the Sip Endpoint.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            The request has succeeded and a new resource has been created as a result.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "username": username,
                "password": password,
                "caller_id": caller_id,
                "send_as": send_as,
                "ciphers": ciphers,
                "codecs": codecs,
                "encryption": encryption,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "SubscriberSIPEndpoint",
            self._http.post(
                self._path(fabric_subscriber_id, "sip_endpoints"),
                body=body,
                request_options=request_options,
            ),
        )

    def get_sip_endpoint(
        self,
        fabric_subscriber_id: str,
        id: str,
        *,
        request_options: RequestOptions | None = None,
        **params: Any,
    ) -> SubscriberSIPEndpoint:
        """Retrieves one SIP Credential belonging to a specified [Subscriber](https://signalwire.com/docs/platform/subscribers) by credential ID.

        Use it when both subscriber and credential IDs are known; use [List Subscriber
        SIP
        credentials](https://signalwire.com/docs/apis/rest/subscribers/sip-credentials/list-subscriber-sip-credentials)
        to discover the subscriber's credentials, or the project-scoped get operation
        for a shared device.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            fabric_subscriber_id: Unique ID of a Fabric Subscriber.
            id: Unique ID of a Sip Endpoint.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            The request has succeeded.
        """
        return cast(
            "SubscriberSIPEndpoint",
            self._http.get(
                self._path(fabric_subscriber_id, "sip_endpoints", id),
                params=params or None,
                request_options=request_options,
            ),
        )

    def update_sip_endpoint(
        self,
        fabric_subscriber_id: str,
        id: str,
        *,
        username: str | None = None,
        password: str | None = None,
        caller_id: str | None = None,
        send_as: str | None = None,
        ciphers: list[Ciphers] | None = None,
        codecs: list[Codecs] | None = None,
        encryption: Encryption | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> SubscriberSIPEndpoint:
        """Changes the configurable settings of one SIP Credential owned by a specified [Subscriber](https://signalwire.com/docs/platform/subscribers).

        Use it for per-subscriber device registration; use [Update SIP
        credential](https://signalwire.com/docs/apis/rest/sip-credentials/update-sip-credential)
        for a project-scoped credential.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            fabric_subscriber_id: Unique ID of a Fabric Subscriber.
            id: Unique ID of a Sip Endpoint.
            username: Username of the Sip Endpoint.
            password: Password of the Sip Endpoint.
            caller_id: Caller ID of the Sip Endpoint.
            send_as: The Number to send as.
            ciphers: Ciphers of the Sip Endpoint.
            codecs: Codecs of the Sip Endpoint.
            encryption: Encryption requirement of the Sip Endpoint.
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
                "username": username,
                "password": password,
                "caller_id": caller_id,
                "send_as": send_as,
                "ciphers": ciphers,
                "codecs": codecs,
                "encryption": encryption,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "SubscriberSIPEndpoint",
            self._http.patch(
                self._path(fabric_subscriber_id, "sip_endpoints", id),
                body=body,
                request_options=request_options,
            ),
        )

    def delete_sip_endpoint(
        self,
        fabric_subscriber_id: str,
        id: str,
        *,
        request_options: RequestOptions | None = None,
    ) -> dict[str, Any]:
        """Deletes one SIP Credential owned by a specified [Subscriber](https://signalwire.com/docs/platform/subscribers), preventing that device from registering with those credentials.

        Use [Delete SIP
        credential](https://signalwire.com/docs/apis/rest/sip-credentials/delete-sip-credential)
        for a project-scoped credential instead.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            fabric_subscriber_id: Unique ID of a Fabric Subscriber.
            id: Unique ID of a Sip Endpoint.
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The decoded JSON response (an empty dict when the server sends no body).
        """
        return cast(
            "dict[str, Any]",
            self._http.delete(
                self._path(fabric_subscriber_id, "sip_endpoints", id),
                request_options=request_options,
            ),
        )


class SwmlScripts(
    FabricResource[
        "SwmlScriptListResponse",
        "SwmlScriptResponse",
        "SwmlScriptCreateRequest",
        "SwmlScriptUpdateRequest",
    ]
):
    """Typed resource for ``/resources/swml_scripts`` (generated).

    Bound to ``/api/fabric/resources/swml_scripts``; construct it as
    ``SwmlScripts(http)`` with the client's HTTP transport.
    """

    _update_method = "PUT"

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/fabric/resources/swml_scripts")

    @_required_via_extras("name", "contents")
    def create(  # type: ignore[override]
        self,
        *,
        name: str,
        contents: str | dict[str, Any],
        status_callback_url: str | None = None,
        script_type: Literal["calling", "messaging"] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> SwmlScriptResponse:
        """Creates a resource that stores a calling or messaging SWML document in SignalWire.

        Use it for versioned instructions that can run without fetching content from
        your server; choose [Create SWML
        webhook](https://signalwire.com/docs/apis/rest/swml-webhook/create-swml-webhook)
        when your server must generate different SWML for each request, or [Create cXML
        Script](https://signalwire.com/docs/apis/rest/cxml-scripts/create-cxml-script)
        for cXML applications.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            name: Display name of the SWML Script
            contents: The contents of the SWML script.
            status_callback_url: URL to send status callbacks to
            script_type: What the SWML script is used for.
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
                "contents": contents,
                "status_callback_url": status_callback_url,
                "script_type": script_type,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "SwmlScriptResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def update(
        self,
        id: str,
        /,
        *,
        contents: str | dict[str, Any] | None = None,
        status_callback_url: str | None = None,
        name: str | None = None,
        script_type: Literal["calling", "messaging"] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> SwmlScriptResponse:
        """Changes a stored SWML Script while preserving the same Fabric resource and addresses.

        Use [Update SWML
        webhook](https://signalwire.com/docs/apis/rest/swml-webhook/update-swml-webhook)
        when the resource points to server-generated SWML instead.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of a SWML Script.
            contents: The contents of the SWML script.
            status_callback_url: URL to send status callbacks to
            name: The name of the SWML script.
            script_type: What the SWML script is used for.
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
                "contents": contents,
                "status_callback_url": status_callback_url,
                "name": name,
                "script_type": script_type,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "SwmlScriptResponse",
            self._http.put(self._path(id), body=body, request_options=request_options),
        )


class SwmlWebhooks(
    FabricResource[
        "SWMLWebhookListResponse",
        "SWMLWebhookResponse",
        "SWMLWebhookCreateRequest",
        "SWMLWebhookUpdateRequest",
    ]
):
    """Typed resource for ``/resources/swml_webhooks`` (generated).

    Bound to ``/api/fabric/resources/swml_webhooks``; construct it as
    ``SwmlWebhooks(http)`` with the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/fabric/resources/swml_webhooks")

    @_required_via_extras("primary_request_url")
    def create(  # type: ignore[override]
        self,
        *,
        primary_request_url: str,
        name: str | None = None,
        used_for: Literal["calling", "messaging"] | None = None,
        primary_request_method: Literal["GET"] | Literal["POST"] | None = None,
        fallback_request_url: str | None = None,
        fallback_request_method: Literal["GET"] | Literal["POST"] | None = None,
        status_callback_url: str | None = None,
        status_callback_method: Literal["GET"] | Literal["POST"] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> SWMLWebhookResponse:
        """Creates a resource that requests calling or messaging SWML from your server when the handler runs.

        Use it when instructions must be generated from current application state; use
        [Create SWML
        Script](https://signalwire.com/docs/apis/rest/swml-scripts/create-swml-script)
        when the SWML can be stored in SignalWire, or [Create cXML
        webhook](https://signalwire.com/docs/apis/rest/cxml-webhook/create-cxml-webhook)
        when the server returns cXML.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            primary_request_url: Primary URL SignalWire fetches the SWML document from
                when the webhook fires. The webhook payload depends on `used_for`: for
                `calling`, see the [SWML inbound call
                webhook](https://signalwire.com/docs/apis/rest/webhooks/inbound-call-webhook);
                for `messaging`, see the [SWML inbound message
                webhook](https://signalwire.com/docs/apis/rest/webhooks/inbound-message-webhook).
            name: Name of the SWML Webhook.
            used_for: Indicates whether this SWML Webhook handles inbound calls or
                inbound messages. Determines the payload SignalWire POSTs to
                `primary_request_url`.
            primary_request_method: Primary request method of the SWML Webhook.
            fallback_request_url: Fallback URL SignalWire fetches the SWML document from
                if the primary URL fails. Receives the same payload as
                `primary_request_url` — see the [SWML inbound call
                webhook](https://signalwire.com/docs/apis/rest/webhooks/inbound-call-webhook)
                or [SWML inbound message
                webhook](https://signalwire.com/docs/apis/rest/webhooks/inbound-message-webhook)
                depending on `used_for`.
            fallback_request_method: Fallback request method of the SWML Webhook.
            status_callback_url: Status callback url of the SWML Webhook.
            status_callback_method: Status callback method of the SWML Webhook.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            The request has succeeded and a new resource has been created as a result.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "name": name,
                "used_for": used_for,
                "primary_request_url": primary_request_url,
                "primary_request_method": primary_request_method,
                "fallback_request_url": fallback_request_url,
                "fallback_request_method": fallback_request_method,
                "status_callback_url": status_callback_url,
                "status_callback_method": status_callback_method,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "SWMLWebhookResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def update(
        self,
        id: str,
        /,
        *,
        name: str | None = None,
        used_for: Literal["calling", "messaging"] | None = None,
        primary_request_url: str | None = None,
        primary_request_method: Literal["GET"] | Literal["POST"] | None = None,
        fallback_request_url: str | None = None,
        fallback_request_method: Literal["GET"] | Literal["POST"] | None = None,
        status_callback_url: str | None = None,
        status_callback_method: Literal["GET"] | Literal["POST"] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> SWMLWebhookResponse:
        """Changes where and how a SWML Webhook requests instructions from your server.

        Use it when the server-backed handler's routing changes; use [Update SWML
        Script](https://signalwire.com/docs/apis/rest/swml-scripts/update-swml-script)
        for SWML stored in SignalWire.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: Unique ID of a SWML Webhook.
            name: Name of the SWML Webhook.
            used_for: Indicates whether this SWML Webhook handles inbound calls or
                inbound messages. Determines the payload SignalWire POSTs to
                `primary_request_url`.
            primary_request_url: Primary URL SignalWire fetches the SWML document from
                when the webhook fires. The webhook payload depends on `used_for`: for
                `calling`, see the [SWML inbound call
                webhook](https://signalwire.com/docs/apis/rest/webhooks/inbound-call-webhook);
                for `messaging`, see the [SWML inbound message
                webhook](https://signalwire.com/docs/apis/rest/webhooks/inbound-message-webhook).
            primary_request_method: Primary request method of the SWML Webhook.
            fallback_request_url: Fallback URL SignalWire fetches the SWML document from
                if the primary URL fails. Receives the same payload as
                `primary_request_url` — see the [SWML inbound call
                webhook](https://signalwire.com/docs/apis/rest/webhooks/inbound-call-webhook)
                or [SWML inbound message
                webhook](https://signalwire.com/docs/apis/rest/webhooks/inbound-message-webhook)
                depending on `used_for`.
            fallback_request_method: Fallback request method of the SWML Webhook.
            status_callback_url: Status callback url of the SWML Webhook.
            status_callback_method: Status callback method of the SWML Webhook.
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
                "used_for": used_for,
                "primary_request_url": primary_request_url,
                "primary_request_method": primary_request_method,
                "fallback_request_url": fallback_request_url,
                "fallback_request_method": fallback_request_method,
                "status_callback_url": status_callback_url,
                "status_callback_method": status_callback_method,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "SWMLWebhookResponse",
            self._http.patch(
                self._path(id), body=body, request_options=request_options
            ),
        )


class FabricTokens(BaseResource):
    """Typed resource for ```` (generated).

    Bound to ``/api/fabric``; construct it as ``FabricTokens(http)`` with the client's
    HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/fabric")

    @_required_via_extras("reference")
    def create_subscriber_token(
        self,
        *,
        reference: str,
        ch: str | None = None,
        expire_at: int | None = None,
        application_id: uuid | None = None,
        password: str | None = None,
        first_name: str | None = None,
        last_name: str | None = None,
        display_name: str | None = None,
        job_title: str | None = None,
        time_zone: str | None = None,
        country: str | None = None,
        region: str | None = None,
        company_name: str | None = None,
        scope: Literal["sat:refresh"] | None = None,
        fingerprint: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> SubscriberTokenResponse:
        """Creates a Subscriber Access Token (SAT) for a known [Subscriber](https://signalwire.com/docs/platform/subscribers), identified by `reference`, and optionally updates that subscriber's profile.

        Call it from your server when a Browser SDK or other subscriber client needs to
        sign in. Tokens expire after two hours by default; bind one to a client with
        `fingerprint` and `sat:refresh` when that client should refresh its own access,
        or use [Refresh Subscriber
        token](https://signalwire.com/docs/apis/rest/subscribers/tokens/refresh-subscriber-token)
        from your backend.

        Use [Create Subscriber guest
        token](https://signalwire.com/docs/apis/rest/subscribers/tokens/create-subscriber-guest-token)
        for temporary access limited to selected resource addresses, or [Create API
        token](https://signalwire.com/docs/apis/rest/project-tokens/create-token) for
        server-side REST authentication.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            reference: A string that uniquely identifies the subscriber. Often it's an
                email, but can be any other string.
            ch: Connection host written into the token's `ch` header. Defaults to the
                project's regional host.
            expire_at: A unixtime (the number of seconds since 1970-01-01 00:00:00) at
                which the token should no longer be valid. Defaults to 'two hours from
                now'
            application_id: The ID of the application that the token is associated with.
            password: Set or update the subscriber's password. Omit this field or pass
                an empty string if you don't want to update the password.
            first_name: Set or update the first name of the subscriber.
            last_name: Set or update the last name of the subscriber.
            display_name: Set or update the display name of the subscriber.
            job_title: Set or update the job title of the subscriber.
            time_zone: Set or update the time zone of the subscriber.
            country: Set or update the country of the subscriber.
            region: Set or update the region of the subscriber.
            company_name: Set or update the company name of the subscriber.
            scope: Space-separated token scopes. The only accepted scope is
                `sat:refresh`, which lets the client refresh its own token; without a
                `fingerprint` such a token is capped at 60 seconds.
            fingerprint: A 43-character base64url key thumbprint that binds the token to
                one client (the token's `cnf.jkt` claim).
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
                "ch": ch,
                "reference": reference,
                "expire_at": expire_at,
                "application_id": application_id,
                "password": password,
                "first_name": first_name,
                "last_name": last_name,
                "display_name": display_name,
                "job_title": job_title,
                "time_zone": time_zone,
                "country": country,
                "region": region,
                "company_name": company_name,
                "scope": scope,
                "fingerprint": fingerprint,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "SubscriberTokenResponse",
            self._http.post(
                self._path("subscribers", "tokens"),
                body=body,
                request_options=request_options,
            ),
        )

    @_required_via_extras("refresh_token")
    def refresh_subscriber_token(
        self,
        *,
        refresh_token: jwt,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> SubscriberRefreshTokenResponse:
        """Exchanges a valid refresh token for a new [Subscriber](https://signalwire.com/docs/platform/subscribers) Access Token (SAT) and a new refresh token.

        Call it from your server to continue a known subscriber's session without
        issuing a token from profile data again. The new access token is valid for 2
        hours, and the new refresh token is valid for 2 hours and 5 minutes.

        This operation consumes the `refresh_token` returned by [Create Subscriber
        token](https://signalwire.com/docs/apis/rest/subscribers/tokens/create-subscriber-token).
        A Browser SDK client with a fingerprint-bound `sat:refresh` token can refresh
        through the client flow instead.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            refresh_token: The refresh token previously issued alongside a subscriber
                access token. This token is used to request a new access token.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            The request has succeeded and a new resource has been created as a result.
        """
        body: dict[str, Any] = {
            k: v for k, v in {"refresh_token": refresh_token}.items() if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "SubscriberRefreshTokenResponse",
            self._http.post(
                self._path("subscribers", "tokens", "refresh"),
                body=body,
                request_options=request_options,
            ),
        )

    def create_guest_token(
        self,
        *,
        allowed_addresses: list[uuid] | None = None,
        expire_at: int | None = None,
        ch: str | None = None,
        region: str | None = None,
        email: str | None = None,
        first_name: str | None = None,
        last_name: str | None = None,
        display_name: str | None = None,
        job_title: str | None = None,
        time_zone: str | None = None,
        country: str | None = None,
        company_name: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> SubscriberGuestTokenCreateResponse:
        """Creates a temporary guest [Subscriber](https://signalwire.com/docs/platform/subscribers) token limited to the resource addresses in `allowed_addresses`.

        Call it from your server when a user without a full subscriber account needs
        scoped calling access. The token expires after two hours by default;
        authenticate this request with a project API token and give only the returned
        guest token to the client.

        Use [Create Subscriber
        token](https://signalwire.com/docs/apis/rest/subscribers/tokens/create-subscriber-token)
        for a known subscriber, or [Create guest embed
        token](https://signalwire.com/docs/apis/rest/subscribers/tokens/create-guest-embed-token)
        when exchanging a public Click-to-Call token.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            allowed_addresses: List of up to 10 UUIDs representing the allowed Fabric
                addresses.
            expire_at: A unixtime (the number of seconds since 1970-01-01 00:00:00) at
                which the token should no longer be valid. Defaults to 'two hours from
                now'
            ch: The channel for the guest token.
            region: The region for the guest token.
            email: The guest's email address.
            first_name: The guest's first name.
            last_name: The guest's last name.
            display_name: The guest's display name.
            job_title: The guest's job title.
            time_zone: The guest's time zone. Defaults to GMT.
            country: The guest's country.
            company_name: The guest's company name.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            The request has succeeded and a new resource has been created as a result.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "allowed_addresses": allowed_addresses,
                "expire_at": expire_at,
                "ch": ch,
                "region": region,
                "email": email,
                "first_name": first_name,
                "last_name": last_name,
                "display_name": display_name,
                "job_title": job_title,
                "time_zone": time_zone,
                "country": country,
                "company_name": company_name,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "SubscriberGuestTokenCreateResponse",
            self._http.post(
                self._path("guests", "tokens"),
                body=body,
                request_options=request_options,
            ),
        )

    @_required_via_extras("token")
    def create_embed_token(
        self,
        *,
        token: str,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> EmbedsTokensResponse:
        """Exchanges a public Click-to-Call token for a short-lived guest [Subscriber](https://signalwire.com/docs/platform/subscribers) token consumed by the Click-to-Call embed client.

        Use it only for a public embed flow that must place a call without exposing
        project credentials or requiring a full subscriber account.

        Use [Create Subscriber guest
        token](https://signalwire.com/docs/apis/rest/subscribers/tokens/create-subscriber-guest-token)
        when your server chooses the guest's allowed resource addresses, or [Create
        Subscriber
        token](https://signalwire.com/docs/apis/rest/subscribers/tokens/create-subscriber-token)
        for a known subscriber.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Voice_, _Messaging_, _Fax_, or _Video_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            token: Click to Call Token
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            The request has succeeded and a new resource has been created as a result.
        """
        body: dict[str, Any] = {
            k: v for k, v in {"token": token}.items() if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "EmbedsTokensResponse",
            self._http.post(
                self._path("embeds", "tokens"),
                body=body,
                request_options=request_options,
            ),
        )
