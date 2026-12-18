# AUTO-GENERATED from porting-sdk/rest-apis/message/openapi.yaml — DO NOT EDIT.
# Regenerate: python3 porting-sdk/scripts/generate_python_rest_types.py
"""Typed ``message`` REST resources, generated from the OpenAPI spec.

One resource class per spec collection: closed, typed ``create`` / ``update``
parameters (the explicit spec fields) and typed sub-operation methods, plus an
``extras`` escape hatch and a ``**_reserved_kw`` tail for unknown or reserved-word
wire fields.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any, cast
from collections.abc import Mapping

from .._base import BaseResource, CrudResource, ReadResource, _required_via_extras

if TYPE_CHECKING:
    from .._request_options import RequestOptions

    from .message_types_generated import (
        CreateWhatsappTemplateRequest,
        LogListResponse,
        LogRetrieveResponse,
        UpdateWhatsappTemplateRequest,
        WhatsappBusinessListResponse,
        WhatsappNumber,
        WhatsappNumberListResponse,
        WhatsappTemplate,
        WhatsappTemplateCategory,
        WhatsappTemplateComponent,
        WhatsappTemplateListResponse,
        WhatsappTemplateParameterFormat,
        uuid,
    )


class MessageLogs(ReadResource["LogListResponse", "LogRetrieveResponse"]):
    """Typed resource for ``/logs`` (generated).

    Bound to ``/api/messaging/logs``; construct it as ``MessageLogs(http)`` with the
    client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/messaging/logs")


class WhatsappNumbers(ReadResource["WhatsappNumberListResponse", "WhatsappNumber"]):
    """Typed resource for ``/whatsapp/numbers`` (generated).

    Bound to ``/api/messaging/whatsapp/numbers``; construct it as
    ``WhatsappNumbers(http)`` with the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/messaging/whatsapp/numbers")


class WhatsappBusinesses(BaseResource):
    """Typed resource for ``/whatsapp/businesses`` (generated).

    Bound to ``/api/messaging/whatsapp/businesses``; construct it as
    ``WhatsappBusinesses(http)`` with the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/messaging/whatsapp/businesses")

    def list(
        self, *, request_options: RequestOptions | None = None, **params: Any
    ) -> WhatsappBusinessListResponse:
        """Returns the WhatsApp Business Accounts connected to the project.

        Each account owns WhatsApp numbers and message templates. Use a
        `whatsapp_business_id` from this list when creating or filtering [message
        templates](https://signalwire.com/docs/platform/messaging/whatsapp/message-templates);
        use [List WhatsApp
        numbers](https://signalwire.com/docs/apis/rest/whatsapp/list-whatsapp-numbers)
        when you need a `whatsapp:`-prefixed sender address instead.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **params: Optional query parameters, sent as the query string.

        Returns:
            Response containing a list of WhatsApp Business Accounts.
        """
        return cast(
            "WhatsappBusinessListResponse",
            self._http.get(
                self._base_path, params=params or None, request_options=request_options
            ),
        )


class WhatsappTemplates(
    CrudResource[
        "WhatsappTemplateListResponse",
        "WhatsappTemplate",
        "CreateWhatsappTemplateRequest",
        "UpdateWhatsappTemplateRequest",
    ]
):
    """Typed resource for ``/whatsapp/templates`` (generated).

    Bound to ``/api/messaging/whatsapp/templates``; construct it as
    ``WhatsappTemplates(http)`` with the client's HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/messaging/whatsapp/templates")

    @_required_via_extras(
        "whatsapp_business_id",
        "name",
        "language",
        "category",
        "parameter_format",
        "components",
    )
    def create(  # type: ignore[override]
        self,
        *,
        whatsapp_business_id: uuid,
        name: str,
        language: str,
        category: WhatsappTemplateCategory,
        parameter_format: WhatsappTemplateParameterFormat,
        components: list[WhatsappTemplateComponent],
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> WhatsappTemplate:
        """Creates a WhatsApp message template under a connected Business Account and submits it to Meta for review.

        Use it when outbound content must be sent outside the 24-hour customer service
        window. Approval typically takes from a few minutes to a few hours; poll the
        template until `template_status` becomes `approved`, then send it through [Send
        a message](https://signalwire.com/docs/apis/rest/messages/create-message).

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            whatsapp_business_id: The WhatsApp Business Account the template belongs to.
                List your accounts at `GET /api/messaging/whatsapp/businesses`.
            name: The template name. Maximum 512 characters; lowercase letters, numbers,
                and underscores only.
            language: The template language code.
            category: The template category.
            parameter_format: How the template's variable placeholders are referenced.
            components: The template's components. Must include a `BODY` component. Each
                component is an object whose fields depend on its `type` — see the
                request example.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            A WhatsApp message template.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {
                "whatsapp_business_id": whatsapp_business_id,
                "name": name,
                "language": language,
                "category": category,
                "parameter_format": parameter_format,
                "components": components,
            }.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "WhatsappTemplate",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def update(
        self,
        id: str,
        /,
        *,
        category: WhatsappTemplateCategory | None = None,
        components: list[WhatsappTemplateComponent] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
        **_reserved_kw: Any,
    ) -> WhatsappTemplate:
        """Changes a WhatsApp template's category, components, or both.

        Use it while the template is still awaiting approval; an approved template
        cannot be updated and must be deleted and recreated. This operation edits
        reusable template content and does not send a message.

        **Permissions**

        The API token used to authenticate must have the following scope(s) enabled to
        make a successful request: _Numbers_.

        [Learn more about API
        scopes](https://signalwire.com/docs/platform/your-signalwire-api-space).

        Args:
            id: The template ID — either the SignalWire ID (a UUID) or the Meta template
                ID (a numeric string). Both are accepted.
            category: The updated template category. Required if `components` is
                omitted.
            components: The updated components. Required if `category` is omitted.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.
            **_reserved_kw: Further wire fields passed as bare keywords, including
                reserved-word keys such as ``from`` (``**{'from': ...}``).

        Returns:
            A WhatsApp message template.
        """
        body: dict[str, Any] = {
            k: v
            for k, v in {"category": category, "components": components}.items()
            if v is not None
        }
        if extras:
            body.update(extras)
        body.update(_reserved_kw)
        return cast(
            "WhatsappTemplate",
            self._http.patch(
                self._path(id), body=body, request_options=request_options
            ),
        )
