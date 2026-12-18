# AUTO-GENERATED from porting-sdk/rest-apis/message/openapi.yaml — DO NOT EDIT.
# Regenerate: python3 porting-sdk/scripts/generate_python_rest_types.py
"""Typed ``message`` REST API shapes, generated from the OpenAPI spec.

One ``TypedDict`` per spec schema plus per-operation ``*Request`` / ``*Response``
aliases. Every shape is static-only: at runtime each is a plain ``dict``, so a
differently-shaped server response is returned unchanged and never raises.
"""

from __future__ import annotations
from typing import Any, Literal, TypeAlias, TypedDict


class ChargeDetail(TypedDict, total=False):
    """Details on charges associated with this log.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        description: Description for this charge.
        charge: Charged amount.
    """

    description: str
    charge: float


class LogListResponse(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime.

    Attributes:
        links: Object containing pagination links
        data: Array of message log entries
    """

    links: LogPaginationResponse
    data: list[MessageLog]


class LogPaginationResponse(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime.

    Attributes:
        self: URL to current page
        first: URL to first page
        next: URL to next page (if available)
        prev: URL to previous page (if available)
    """

    self: str
    first: str
    next: str
    prev: str


LogRetrieveResponse = TypedDict(
    "LogRetrieveResponse",
    {
        "id": "uuid",
        "from": "str",
        "to": "str",
        "status": "Literal['queued', 'initiated', 'delivered', 'sent', 'received', 'undelivered', 'failed', 'read']",
        "direction": "Literal['inbound', 'outbound', 'outbound-api', 'outbound-call', 'outbound-reply']",
        "kind": "Literal['sms', 'mms', 'whatsapp']",
        "source": "Literal['realtime_api', 'laml', 'swml']",
        "type": "Literal['relay_message', 'laml_message']",
        "url": "str | None",
        "number_of_segments": "int",
        "charge": "float",
        "charge_details": "list[ChargeDetail]",
        "created_at": "str",
        "error_code": "str | None",
        "error_message": "str | None",
    },
    total=False,
)
LogRetrieveResponse.__doc__ = """Response model for message log retrieve endpoint.

Open shape: extra server keys are permitted and partial payloads are valid; not
validated at runtime (a TypedDict is a plain ``dict``).

Wire-only keys (not valid Python identifiers, so they are listed here rather than as
attributes; read them with item access):
- ``from`` (``str``): The origin phone number.

Attributes:
    id: A unique identifier for the log.
    to: The destination phone number.
    status: The status of the message.
    direction: The direction of the message.
    kind: The kind of message.
    source: Source of this log entry.
    type: Type of this log entry.
    url: URL for the resource associated with this log entry. Null for Relay
        messages.
    number_of_segments: The number of segments.
    charge: The charge in dollars.
    charge_details: Details on charges associated with this log.
    created_at: Date and time when the message entry was created.
    error_code: The error code, if the message failed.
    error_message: The error message, if the message failed.
"""

MessageLog = TypedDict(
    "MessageLog",
    {
        "id": "uuid",
        "from": "str",
        "to": "str",
        "status": "Literal['queued', 'initiated', 'delivered', 'sent', 'received', 'undelivered', 'failed', 'read']",
        "direction": "Literal['inbound', 'outbound', 'outbound-api', 'outbound-call', 'outbound-reply']",
        "kind": "Literal['sms', 'mms', 'whatsapp']",
        "source": "Literal['realtime_api', 'laml', 'swml']",
        "type": "Literal['relay_message', 'laml_message']",
        "url": "str | None",
        "number_of_segments": "int",
        "charge": "float",
        "charge_details": "list[ChargeDetail]",
        "created_at": "str",
        "error_code": "str | None",
        "error_message": "str | None",
    },
    total=False,
)
MessageLog.__doc__ = """Message log entry with all activity details.

Open shape: extra server keys are permitted and partial payloads are valid; not
validated at runtime (a TypedDict is a plain ``dict``).

Wire-only keys (not valid Python identifiers, so they are listed here rather than as
attributes; read them with item access):
- ``from`` (``str``): The origin phone number.

Attributes:
    id: A unique identifier for the log.
    to: The destination phone number.
    status: The status of the message.
    direction: The direction of the message.
    kind: The kind of message.
    source: Source of this log entry.
    type: Type of this log entry.
    url: URL for the resource associated with this log entry. Null for Relay
        messages.
    number_of_segments: The number of segments.
    charge: The charge in dollars.
    charge_details: Details on charges associated with this log.
    created_at: Date and time when the message entry was created.
    error_code: The error code, if the message failed.
    error_message: The error message, if the message failed.
"""


class MessageLogShowStatusCode422(TypedDict, total=False):
    """The request contains invalid parameters.

    See errors for details.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        errors: List of validation errors.
    """

    errors: list[Types_StatusCodes_RestApiErrorItem]


class MessageLogsListStatusCode422(TypedDict, total=False):
    """The request contains invalid parameters.

    See errors for details.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        errors: List of validation errors.
    """

    errors: list[Types_StatusCodes_RestApiErrorItem]


class Types_StatusCodes_RestApiErrorItem(TypedDict, total=False):
    """Details about a specific error.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        type: The category of error.
        code: A specific error code.
        message: A description of what caused the error.
        attribute: The request parameter that caused the error, if applicable.
        url: A link to documentation about this error.
    """

    type: str
    code: str
    message: str
    attribute: str | None
    url: str


class Types_StatusCodes_StatusCode400(TypedDict, total=False):
    """The request is invalid.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    error: Literal["Bad Request"]


class Types_StatusCodes_StatusCode401(TypedDict, total=False):
    """Access is unauthorized.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    error: Literal["Unauthorized"]


class Types_StatusCodes_StatusCode404(TypedDict, total=False):
    """The server cannot find the requested resource.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    error: Literal["Not Found"]


class Types_StatusCodes_StatusCode500(TypedDict, total=False):
    """An internal server error occurred.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    error: Literal["Internal Server Error"]


class WhatsappBusiness(TypedDict, total=False):
    """A WhatsApp Business Account (WABA) connected to your SignalWire Space.

    Each business account can have its own set of phone numbers and message templates.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        whatsapp_business_id: The SignalWire identifier for the WhatsApp Business
            Account. Use this value as `whatsapp_business_id` when creating or listing
            templates.
        business_name: The business name as registered with Meta.
        business_portfolio_id: The Meta business portfolio ID associated with the
            account.
        waba_id: The WhatsApp Business Account ID (WABA ID) assigned by Meta.
        created_at: The date and time when the record was created.
        updated_at: The date and time when the record was last updated.
    """

    whatsapp_business_id: uuid
    business_name: str | None
    business_portfolio_id: str | None
    waba_id: str
    created_at: str
    updated_at: str


class WhatsappBusinessListResponse(TypedDict, total=False):
    """Response containing a list of WhatsApp Business Accounts.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        data: List of WhatsApp Business Accounts connected to the Space.
    """

    data: list[WhatsappBusiness]


class WhatsappNumber(TypedDict, total=False):
    """A WhatsApp phone number connected to your Space.

    Numbers are linked during the Meta embedded signup flow and used as the `from`
    address when sending messages.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        id: The SignalWire identifier of the WhatsApp number.
        business_phone_number_id: The Meta phone number ID for this WhatsApp number.
        phone_number: The WhatsApp number, prefixed with `whatsapp:`. Use this value as
            the `from` address when sending messages.
        calling_handler_resource_id: The ID of the resource (Call Flow, AI Agent, SWML
            script, etc.) that handles inbound calls to this number. Null if no calling
            handler is configured.
        messaging_handler_resource_id: The ID of the resource that handles inbound
            messages to this number. Null if no messaging handler is configured.
        business_name: The business name as registered with Meta.
        waba_id: The WhatsApp Business Account ID (WABA ID) assigned by Meta.
        whatsapp_business_id: The SignalWire identifier of the WhatsApp Business Account
            this number belongs to.
        voice_enabled: Whether calling is enabled for this number. Turn it on from the
            **SIP Calling** column of the WhatsApp Numbers tab in your Dashboard, as
            described in [Enable voice on a WhatsApp
            number](https://signalwire.com/docs/platform/voice/whatsapp/enable-voice).
        voice_capable: Whether this number can receive calls — true when `voice_enabled`
            is true and a calling handler is attached. See [Receive WhatsApp
            calls](https://signalwire.com/docs/platform/voice/whatsapp/receive-calls).
        created_at: The date and time when the record was created.
        updated_at: The date and time when the record was last updated.
    """

    id: uuid
    business_phone_number_id: str | None
    phone_number: str | None
    calling_handler_resource_id: uuid | None
    messaging_handler_resource_id: uuid | None
    business_name: str | None
    waba_id: str
    whatsapp_business_id: uuid
    voice_enabled: bool
    voice_capable: bool
    created_at: str
    updated_at: str


class WhatsappNumberListResponse(TypedDict, total=False):
    """Response containing a list of WhatsApp numbers.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        data: List of WhatsApp numbers available to the Space.
    """

    data: list[WhatsappNumber]


WhatsappTemplateCategory: TypeAlias = (
    "Literal['utility', 'marketing', 'authentication']"
)

WhatsappTemplateParameterFormat: TypeAlias = "Literal['named', 'positional']"

WhatsappTemplateStatus: TypeAlias = "Literal['approved', 'archived', 'deleted', 'disabled', 'flagged', 'in_appeal', 'limit_exceeded', 'locked', 'paused', 'pending', 'reinstated', 'pending_deletion', 'rejected']"


class WhatsappTemplate(TypedDict, total=False):
    """A WhatsApp message template.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        id: The SignalWire identifier of the template.
        name: The template name. Lowercase letters, numbers, and underscores only.
        category: The template category.
        components: The template's components (header, body, footer, buttons).
        language: The template language code.
        parameter_format: How the template's variable placeholders are referenced.
        template_id: Meta's identifier for the template.
        template_status: The Meta approval status of the template.
        whatsapp_business_id: The SignalWire identifier of the WhatsApp Business Account
            the template belongs to.
        created_at: The date and time when the template was created.
        updated_at: The date and time when the template was last updated.
        discarded_at: The date and time when the template was discarded, if applicable.
    """

    id: uuid
    name: str
    category: WhatsappTemplateCategory
    components: list[WhatsappTemplateComponent]
    language: str
    parameter_format: WhatsappTemplateParameterFormat
    template_id: str | None
    template_status: WhatsappTemplateStatus | None
    whatsapp_business_id: uuid
    created_at: str
    updated_at: str
    discarded_at: str


class WhatsappTemplateListResponse(TypedDict, total=False):
    """Response containing a list of message templates.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        data: List of message templates.
    """

    data: list[WhatsappTemplate]


class CreateWhatsappTemplateRequest(TypedDict, total=False):
    """Request body for creating a message template.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        whatsapp_business_id: The WhatsApp Business Account the template belongs to.
            List your accounts at `GET /api/messaging/whatsapp/businesses`.
        name: The template name. Maximum 512 characters; lowercase letters, numbers, and
            underscores only.
        language: The template language code.
        category: The template category.
        parameter_format: How the template's variable placeholders are referenced.
        components: The template's components. Must include a `BODY` component. Each
            component is an object whose fields depend on its `type` — see the request
            example.
    """

    whatsapp_business_id: uuid
    name: str
    language: str
    category: WhatsappTemplateCategory
    parameter_format: WhatsappTemplateParameterFormat
    components: list[WhatsappTemplateComponent]


class UpdateWhatsappTemplateRequest(TypedDict, total=False):
    """Request body for updating a template.

    Provide `category`, `components`, or both. A template can only be updated while it
    is not yet approved.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        category: The updated template category. Required if `components` is omitted.
        components: The updated components. Required if `category` is omitted.
    """

    category: WhatsappTemplateCategory
    components: list[WhatsappTemplateComponent]


class WhatsappTemplateDeleteResponse(TypedDict, total=False):
    """Response returned when a template has been deleted.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        success: Whether the template was deleted successfully at Meta.
        errors: Empty array when the deletion succeeds; otherwise the error details
            returned by Meta.
    """

    success: bool
    errors: dict[str, Any]


class WhatsappStatusCode422(TypedDict, total=False):
    """The request contains invalid parameters.

    See errors for details.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        errors: List of validation errors.
    """

    errors: list[Types_StatusCodes_RestApiErrorItem]


class WhatsappTemplateErrorItem(TypedDict, total=False):
    """Details about a specific error.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        code: A specific error code.
    """

    detail: str
    status: Literal["422"]
    title: str
    code: str
    subcode: str


class WhatsappTemplateStatusCode422(TypedDict, total=False):
    """The request contains invalid parameters.

    See errors for details.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        errors: List of validation errors.
    """

    errors: list[WhatsappTemplateErrorItem]


uuid: TypeAlias = "str"

ListMessageLogsResponse: TypeAlias = "LogListResponse"
GetMessageLogResponse: TypeAlias = "LogRetrieveResponse"
ListWhatsappNumbersResponse: TypeAlias = "WhatsappNumberListResponse"
RetrieveWhatsappNumberResponse: TypeAlias = "WhatsappNumber"
ListWhatsappBusinessesResponse: TypeAlias = "WhatsappBusinessListResponse"
ListWhatsappTemplatesResponse: TypeAlias = "WhatsappTemplateListResponse"
CreateWhatsappTemplateResponse: TypeAlias = "WhatsappTemplate"
RetrieveWhatsappTemplateResponse: TypeAlias = "WhatsappTemplate"
UpdateWhatsappTemplateResponse: TypeAlias = "WhatsappTemplate"
DeleteWhatsappTemplateResponse: TypeAlias = "WhatsappTemplateDeleteResponse"


# Aliases of one concrete ``dict`` type, emitted unquoted and last so the name stays
# callable at runtime (``ConnectDeviceSingle(to=...)`` builds a dict, as it did when the
# name was a TypedDict).
WhatsappTemplateComponent: TypeAlias = dict[str, Any]
