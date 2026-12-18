# AUTO-GENERATED from porting-sdk/schema.json — DO NOT EDIT.
# Regenerate: python3 porting-sdk/scripts/generate_python_rest_types.py
# (mirrors the TS SwmlVerbMethods.generated.ts augmentation)
"""Typed SWML verb surface, generated from the SWML document schema.

One ``<Verb>Config`` ``TypedDict`` per verb plus ``_SwmlVerbs``, which declares each
verb method (``config -> Self``) so type checkers can see the verbs ``SwmlBuilder``
installs dynamically at runtime. Static-only: configs are plain ``dict``s at runtime,
never validated.
"""

from __future__ import annotations
from collections.abc import Mapping
from typing import Any, Literal, TypeAlias, TypedDict
from typing import overload
from signalwire.core.swaig_actions_generated import SwaigResponse
from typing import TypeVar

_Self = TypeVar("_Self", bound="_SwmlVerbs")


class AI(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    ai: AiConfig | list[str | SWMLVar] | float | str | SWMLVar


class AiSidecar(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    ai_sidecar: AiSidecarConfig | list[Any] | float | str


class AmazonBedrock(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    amazon_bedrock: AmazonBedrockConfig | list[Any] | float | str


class Answer(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    answer: AnswerConfig | list[float | SWMLVar] | float | SWMLVar


class BindDigit(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime.

    Attributes:
        bind_digit: Bind DTMF digit actions.
    """

    bind_digit: BindDigitConfig


class CallDeviceStream(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    authorization_bearer_token: str | SWMLVar
    codec: str | SWMLVar
    custom_parameters: Any
    name: str | SWMLVar
    realtime: bool | SWMLVar
    status_url: str | SWMLVar
    status_url_method: Literal["GET", "POST"] | SWMLVar
    url: str | SWMLVar


class CallPayParameters(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    name: str | SWMLVar
    value: str | SWMLVar


CallPayPrompts = TypedDict(
    "CallPayPrompts",
    {
        "actions": "list[CallPayPromptsActions | SWMLVar] | SWMLVar",
        "attempt": "str | SWMLVar",
        "card_type": "str | SWMLVar",
        "error_type": "str | SWMLVar",
        "for": "Literal['payment-card-number', 'expiration-date', 'security-code', 'postal-code', 'bank-routing-number', 'bank-account-number', 'payment-processing', 'payment-completed', 'payment-failed', 'payment-canceled'] | SWMLVar",
        "play": "list[RingbackConfig | SWMLVar] | SWMLVar",
        "require_matching_inputs": "str | SWMLVar",
    },
    total=False,
)
CallPayPrompts.__doc__ = """Open shape: extra server keys permitted; not validated at runtime.

Wire-only keys (not valid Python identifiers, so they are listed here rather than as
attributes; read them with item access):
- ``for`` (``Literal['payment-card-number', 'expiration-date', 'security-code',
  'postal-code', 'bank-routing-number', 'bank-account-number', 'payment-processing',
  'payment-completed', 'payment-failed', 'payment-canceled'] | SWMLVar``)
"""


class CallPayPromptsActions(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    type: Literal["Say", "Play"] | SWMLVar
    phrase: str | SWMLVar


class ClearDigitBindings(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime.

    Attributes:
        clear_digit_bindings: Clear all digit bindings.
    """

    clear_digit_bindings: ClearDigitBindingsConfig


class Cond(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    cond: list[CondItem]


class Connect(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime.

    Attributes:
        connect: Dial a SIP URI or phone number.
    """

    connect: ConnectConfig


ConnectDevice = TypedDict(
    "ConnectDevice",
    {
        "authorization_bearer_token": "str | SWMLVar",
        "call_state_events": "list[str] | SWMLVar",
        "call_state_url": "str | SWMLVar",
        "codec": "str | SWMLVar",
        "codecs": "str | list[Any]",
        "confirm": "str | list[SWMLMethod] | ConnectDeviceConfirm | SWMLVar",
        "confirm_timeout": "int | SWMLVar",
        "custom_parameters": "dict[str, str] | SWMLVar",
        "encryption": "Literal['mandatory', 'optional', 'forbidden'] | SWMLVar",
        "from": "str | SWMLVar",
        "from_name": "str | SWMLVar",
        "headers": "list[ConnectSipHeader]",
        "name": "str | SWMLVar",
        "password": "str | SWMLVar",
        "realtime": "bool | SWMLVar",
        "session_timeout": "int | SWMLVar",
        "status_url": "str | SWMLVar",
        "status_url_method": "Literal['GET', 'POST'] | SWMLVar",
        "timeout": "int | SWMLVar",
        "to": "str | SWMLVar",
        "username": "str | SWMLVar",
        "webrtc_media": "bool | SWMLVar",
    },
    total=False,
)
ConnectDevice.__doc__ = """The ``ConnectDevice`` payload.

Open shape: extra server keys are permitted and partial payloads are valid; not
validated at runtime (a TypedDict is a plain ``dict``).

Wire-only keys (not valid Python identifiers, so they are listed here rather than as
attributes; read them with item access):
- ``from`` (``str | SWMLVar``)
"""


ConnectSerialParallel: TypeAlias = "list[ConnectDevice]"


class ConnectSipHeader(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    name: str
    value: str | SWMLVar


class Context(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    consolidate: bool | str
    enter_fillers: dict[str, Any]
    exit_fillers: dict[str, Any]
    full_reset: bool | str
    history: str
    initial_step: str
    isolated: bool | str
    pom: list[PromptPomSection]
    post_prompt: dict[str, Any]
    prompt: str
    reset: list[Any] | bool | float | dict[str, Any] | str | None
    steps: list[Step]
    system_prompt: str
    user_prompt: str
    valid_contexts: list[Any]
    valid_steps: list[Any]


class DataMap(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    contexts: list[Any] | bool | float | dict[str, Any] | str | None
    expressions: list[Expression] | Expression
    output: SwaigResponse
    webhooks: list[Webhook] | Webhook


class Denoise(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    denoise: dict[str, Any] | list[Any] | float | str


class DetectMachine(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    detect_machine: DetectMachineConfig | list[Any] | float | str


class Echo(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    echo: EchoConfig | list[int | SWMLVar] | int | SWMLVar


class EnterQueue(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    enter_queue: EnterQueueConfig | list[Any] | float | str


class Execute(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    execute: ExecuteConfig | list[str | SWMLVar] | float | str | SWMLVar


class ExecuteRpc(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    execute_rpc: ExecuteRpcConfig | list[Any] | float | str


Expression = TypedDict(
    "Expression",
    {
        "pattern": "str",
        "expr": "str",
        "nomatch-output": "SwaigResponse",
        "output": "SwaigResponse",
        "string": "str",
    },
    total=False,
)
Expression.__doc__ = """Without one of `expr` / `string` and `output`, a Expression has no effect: it is accepted and ignored, not rejected.

Open shape: extra server keys are permitted and partial payloads are valid; not
validated at runtime (a TypedDict is a plain ``dict``).

Wire-only keys (not valid Python identifiers, so they are listed here rather than as
attributes; read them with item access):
- ``nomatch-output`` (``SwaigResponse``)
"""


class Foreach(TypedDict, total=False):
    """Without `append`, `input_key` and `output_key`, a Foreach has no effect: it is accepted and ignored, not rejected.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    append: str
    input_key: str
    max: float | str
    output_key: str


class Goto(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    goto: GotoConfig | list[str | SWMLVar] | float | str | SWMLVar


class Hangup(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    hangup: (
        HangupConfig
        | list[
            Literal["hangup", "cancel", "busy", "noAnswer", "decline", "error"]
            | SWMLVar
        ]
        | float
        | Literal["hangup", "cancel", "busy", "noAnswer", "decline", "error"]
        | SWMLVar
    )


class JoinConference(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    join_conference: JoinConferenceConfig | list[str | SWMLVar] | float | str | SWMLVar


class JoinRoom(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    join_room: JoinRoomConfig | list[str | SWMLVar] | float | str | SWMLVar


JsonSchema = TypedDict(
    "JsonSchema",
    {
        "title": "str",
        "description": "str",
        "type": "Literal['array', 'boolean', 'integer', 'null', 'number', 'object', 'string'] | list[Literal['array', 'boolean', 'integer', 'null', 'number', 'object', 'string']]",
        "const": "Any",
        "enum": "list[Any]",
        "format": "str",
        "pattern": "str",
        "minimum": "float",
        "maximum": "float",
        "exclusiveMinimum": "float",
        "exclusiveMaximum": "float",
        "minLength": "int",
        "maxLength": "int",
        "minItems": "int",
        "maxItems": "int",
        "minProperties": "int",
        "maxProperties": "int",
        "default": "Any",
        "examples": "list[Any]",
        "deprecated": "bool",
        "properties": "dict[str, JsonSchema | bool]",
        "required": "list[str]",
        "prefixItems": "list[JsonSchema | bool]",
        "items": "JsonSchema | bool",
        "propertyNames": "JsonSchema | bool",
        "additionalProperties": "JsonSchema | bool",
        "unevaluatedProperties": "JsonSchema | bool",
        "oneOf": "list[JsonSchema | bool]",
        "anyOf": "list[JsonSchema | bool]",
        "allOf": "list[JsonSchema | bool]",
        "not": "JsonSchema | bool",
        "contains": "JsonSchema | bool",
        "dependentRequired": "dict[str, list[str]]",
        "dependentSchemas": "dict[str, JsonSchema | bool]",
        "else": "JsonSchema | bool",
        "if": "JsonSchema | bool",
        "maxContains": "int",
        "minContains": "int",
        "multipleOf": "float",
        "patternProperties": "dict[str, JsonSchema | bool]",
        "readOnly": "bool",
        "then": "JsonSchema | bool",
        "unevaluatedItems": "JsonSchema | bool",
        "uniqueItems": "bool",
        "writeOnly": "bool",
    },
    total=False,
)
JsonSchema.__doc__ = """A JSON Schema (draft 2020-12).

The value is forwarded verbatim to the receiving model API, which owns this
contract; the engine does not inspect it.

Open shape: extra server keys are permitted and partial payloads are valid; not
validated at runtime (a TypedDict is a plain ``dict``).

Wire-only keys (not valid Python identifiers, so they are listed here rather than as
attributes; read them with item access):
- ``not`` (``JsonSchema | bool``)
- ``else`` (``JsonSchema | bool``)
- ``if`` (``JsonSchema | bool``)
"""


JsonSchemaUnion = TypedDict(
    "JsonSchemaUnion",
    {
        "title": "str",
        "description": "str",
        "type": "Literal['array', 'boolean', 'integer', 'null', 'number', 'object', 'string'] | list[Literal['array', 'boolean', 'integer', 'null', 'number', 'object', 'string']]",
        "const": "Any",
        "enum": "list[Any]",
        "format": "str",
        "pattern": "str",
        "minimum": "float",
        "maximum": "float",
        "exclusiveMinimum": "float",
        "exclusiveMaximum": "float",
        "minLength": "int",
        "maxLength": "int",
        "minItems": "int",
        "maxItems": "int",
        "minProperties": "int",
        "maxProperties": "int",
        "default": "Any",
        "examples": "list[Any]",
        "deprecated": "bool",
        "nullable": "bool",
        "properties": "dict[str, JsonSchemaUnion | bool]",
        "required": "list[str]",
        "prefixItems": "list[JsonSchemaUnion | bool]",
        "items": "JsonSchemaUnion | bool",
        "propertyNames": "JsonSchemaUnion | bool",
        "additionalProperties": "JsonSchemaUnion | bool",
        "unevaluatedProperties": "JsonSchemaUnion | bool",
        "oneOf": "list[JsonSchemaUnion | bool]",
        "anyOf": "list[JsonSchemaUnion | bool]",
        "allOf": "list[JsonSchemaUnion | bool]",
        "not": "JsonSchemaUnion | bool",
        "contains": "JsonSchemaUnion | bool",
        "dependentRequired": "dict[str, list[str]]",
        "dependentSchemas": "dict[str, JsonSchemaUnion | bool]",
        "else": "JsonSchemaUnion | bool",
        "example": "Any",
        "if": "JsonSchemaUnion | bool",
        "maxContains": "int",
        "minContains": "int",
        "multipleOf": "float",
        "patternProperties": "dict[str, JsonSchemaUnion | bool]",
        "propertyOrdering": "list[str]",
        "readOnly": "bool",
        "then": "JsonSchemaUnion | bool",
        "unevaluatedItems": "JsonSchemaUnion | bool",
        "uniqueItems": "bool",
        "writeOnly": "bool",
    },
    total=False,
)
JsonSchemaUnion.__doc__ = """A JSON Schema (draft 2020-12) that may also carry `example`, `nullable`, `propertyOrdering`: the value is forwarded verbatim to whichever model API the session resolves to, and those receivers do not accept one vocabulary, so a schema here must be able to express their UNION (vocabulary_union).

The engine does not inspect it.

Open shape: extra server keys are permitted and partial payloads are valid; not
validated at runtime (a TypedDict is a plain ``dict``).

Wire-only keys (not valid Python identifiers, so they are listed here rather than as
attributes; read them with item access):
- ``not`` (``JsonSchemaUnion | bool``)
- ``else`` (``JsonSchemaUnion | bool``)
- ``if`` (``JsonSchemaUnion | bool``)
"""


class Label(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    label: LabelConfig | list[str] | float | str


class LiveTranscribe(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    live_transcribe: LiveTranscribeConfig | list[Any] | float | str


class LiveTranslate(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    live_translate: LiveTranslateConfig | list[Any] | float | str


class Pay(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    pay: PayConfig | list[Any | Literal["dtmf", "voice"] | SWMLVar] | float | str


class Play(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    play: PlayConfig | list[str] | float | str


class Prompt(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    prompt: PromptConfig | list[str | int | SWMLVar | float] | float | str


class PromptPomSection(TypedDict, total=False):
    """Without one of `body` / `bullets` / `subsections`, the object has no effect: it is accepted and ignored, not rejected.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    title: str
    body: str
    bullets: list[str]
    numbered: bool
    numberedBullets: bool
    subsections: list[PromptPomSection]


class ReceiveFax(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    receive_fax: ReceiveFaxConfig | list[str | SWMLVar] | float | str | SWMLVar


class Record(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    record: RecordConfig | list[Any] | float | str


class RecordCall(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    record_call: RecordCallConfig | list[Any] | float | str


class Request(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    request: RequestConfig | list[Any] | float | str


Return = TypedDict(
    "Return",
    {
        "return": "dict[str, Any] | list[Any] | bool | float | str | None",
    },
    total=False,
)
Return.__doc__ = """Open shape: extra server keys permitted; not validated at runtime.

Wire-only keys (not valid Python identifiers, so they are listed here rather than as
attributes; read them with item access):
- ``return`` (``dict[str, Any] | list[Any] | bool | float | str | None``)
"""


class Ring(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    ring: dict[str, Any] | list[Any] | float | str


class RingbackConfig(TypedDict, total=False):
    """Declared as a named $defs entry so every generator emits a TYPED shape via $ref rather than collapsing an inline object to an untyped map.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        url: URL to play. Required if `urls` is not present. Allowed URLs are:
            - http:// or https:// - audio file to GET
            - ring:[duration:]`<country code>` - ring tone to play. For example: ring:us
              to play single ring or ring:20.0:us to play ring for 20 seconds.
            - say:`<text to speak>` - Sentence to say
            - silence: `<duration>` - seconds of silence to play
        urls: Array of URLs to play. Required if `url` is not present. Allowed URLs are:
            - http:// or https:// - audio file to GET
            - ring:[duration:]`<country code>` - ring tone to play. For example: ring:us
              to play single ring or ring:20.0:us to play ring for 20 seconds.
            - say:`<text to speak>` - Sentence to say
            - silence: `<duration>` - seconds of silence to play
        volume: Volume level for the audio file. Default is `0`. Valid range is -40 to
            40.
    """

    url: str
    urls: list[str]
    volume: float | SWMLVar


class SIPRefer(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    sip_refer: SipReferConfig | list[str | SWMLVar] | float | str | SWMLVar


SWMLMethod: TypeAlias = "AI | AiSidecar | AmazonBedrock | Answer | BindDigit | ClearDigitBindings | Cond | Connect | Denoise | DetectMachine | Echo | EnterQueue | Execute | ExecuteRpc | Goto | Hangup | JoinConference | JoinRoom | Label | LiveTranscribe | LiveTranslate | Pay | Play | Prompt | ReceiveFax | Record | RecordCall | Request | Return | Ring | SIPRefer | SendDigits | SendFax | SendSMS | Set | SetCapabilities | SetMeta | Sleep | StopDenoise | StopRecordCall | StopStream | StopTap | Stream | Switch | Tap | Transcribe | TranscribeStop | Transfer | Unset | UserEvent"


SWMLVar: TypeAlias = "str"


class Section(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    main: list[SWMLMethod]


class SendDigits(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    send_digits: SendDigitsConfig | list[str | SWMLVar] | float | str | SWMLVar


class SendFax(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    send_fax: SendFaxConfig | list[str | SWMLVar] | float | str | SWMLVar


class SendSMS(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime.

    Attributes:
        send_sms: Send an outbound SMS or MMS message to a PSTN phone number.
    """

    send_sms: SendSmsConfig


class Set(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime.

    Attributes:
        set: Set script variables to the specified values. Accepts an object mapping
            variable names to values. Variables set using set can be removed using
            unset.
    """

    set: dict[str, Any]


class SetCapabilities(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    set_capabilities: SetCapabilitiesConfig | list[Any] | float | str


class SetMeta(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    set_meta: SetMetaConfig | list[Any] | float | str


class Sleep(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    sleep: SleepConfig | list[int | SWMLVar] | int | SWMLVar


class Step(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    end: bool | str
    functions: list[Any]
    gather_info: dict[str, Any]
    history: str
    name: str
    pom: list[PromptPomSection]
    reset: dict[str, Any]
    skip_to_next_step: bool | str
    skip_user_turn: bool | str
    step_criteria: str
    text: str
    valid_contexts: list[str]
    valid_steps: list[str]


class StopDenoise(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    stop_denoise: dict[str, Any] | list[Any] | float | str


class StopRecordCall(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    stop_record_call: StopRecordCallConfig | list[str | SWMLVar] | float | str | SWMLVar


class StopStream(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    stop_stream: StopStreamConfig | list[Any | SWMLVar] | float | str | SWMLVar


class StopTap(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    stop_tap: StopTapConfig | list[Any | SWMLVar] | float | str | SWMLVar


class Stream(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    stream: StreamConfig | list[str | SWMLVar] | float | str | SWMLVar


class Switch(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    switch: SwitchConfig | list[Any] | float | str


class Tap(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    tap: (
        TapConfig
        | list[str | SWMLVar | Literal["listen", "speak", "both"]]
        | float
        | str
        | SWMLVar
    )


class Transcribe(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    transcribe: TranscribeConfig | list[Any] | float | str


class TranscribeStop(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    transcribe_stop: dict[str, Any] | list[Any] | float | str


class Transfer(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    transfer: TransferConfig | list[str | SWMLVar] | float | str | SWMLVar


class Unset(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    unset: list[str] | str


class UserEvent(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    user_event: UserEventConfig | list[Any] | float | str


class Webhook(TypedDict, total=False):
    """Without one of `expressions` / `output` and `url`, a Webhook has no effect: it is accepted and ignored, not rejected.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    error_keys: list[Any] | str
    expressions: list[Expression] | Expression
    foreach: Foreach
    form_param: str
    headers: dict[str, Any]
    input_args_as_params: bool
    method: str
    output: SwaigResponse
    params: list[Any] | bool | float | dict[str, Any] | str | None
    require_args: list[Any] | str
    url: str


class AiConfig(TypedDict, total=False):
    r"""Creates an AI agent that conducts voice conversations using automatic speech recognition (ASR), large language models (LLMs), and text-to-speech (TTS) synthesis.

    The agent processes caller speech in real-time, generates contextually appropriate
    responses, and can execute custom functions to interact with external systems
    through SignalWire AI Gateway (SWAIG).

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        SWAIG: An array of JSON objects to create user-defined functions/endpoints that
            can be executed during the dialogue.
        engine: The engine to use for the language. For example, 'elevenlabs'.
        global_data: A key-value object for storing data that persists throughout the AI
            session. Can be set initially in the SWML script or modified during the
            conversation using the set_global_data action. The global_data object is
            accessible everywhere in the AI session: prompts, AI parameters, and SWML
            returned from SWAIG functions. Access properties using template strings
            (e.g. \${global_data.property_name}).
        hints: Hints help the AI agent understand certain words or phrases better. Words
            that can commonly be misinterpreted can be added to the hints to help the AI
            speak more accurately.
        languages: An array of JSON objects defining supported languages in the
            conversation.
        params: An object of any necessary parameters for the API call. The key is the
            parameter name and the value is the parameter value.
        post_prompt: The final set of instructions and configuration settings to send to
            the agent.
        post_prompt_url: The URL to which to send status callbacks and reports.
            Authentication can also be set in the url in the format of
            `username:password@url`.
        prompt: Defines the AI agent's personality, goals, behaviors, and instructions
            for handling conversations. The prompt establishes how the agent should
            interact with callers, what information it should gather, and how it should
            respond to various scenarios. It is recommended to write prompts using
            markdown formatting.
        pronounce: An array of JSON objects to clarify the AI's pronunciation of words
            or expressions.
        voice: Voice to use for the language. String format: `<engine id>.<voice id>`.
            Select engine from `gcloud`, `polly`, `amazon`, `azure`, `openai`,
            `elevenlabs`, `cartesia`, `deepgram`, `rime`, `inworld`, `minimax`,
            `groq-tts`, `mistral`, `grok`, `smallest`, `fish`, or `speechify`. For
            example, `gcloud.fr-FR-Neural2-B`.
    """

    SWAIG: list[AiSWAIGItem] | AiSWAIG
    agent: str | SWMLVar
    engine: str | SWMLVar
    global_data: dict[str, Any]
    hints: list[AiHintsItem | str]
    languages: list[AiLanguagesItem]
    multilingual: AiMultilingual
    params: AiParams
    post_prompt: AiPostPrompt
    post_prompt_auth_password: str | SWMLVar
    post_prompt_auth_user: str | SWMLVar
    post_prompt_url: str | SWMLVar
    prompt: AiPrompt
    pronounce: list[AiPronounceItem]
    voice: str | SWMLVar


class AiSWAIGItem(TypedDict, total=False):
    """Without one of `data_map` / `web_hook_url`, one of `description` / `purpose` and `function`, the element has no effect: it is accepted and ignored, not rejected.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    description: str
    active: bool | float | str
    argument: JsonSchemaUnion
    data_map: DataMap
    fillers: AiSWAIGItemFillers
    function: str
    meta_data: dict[str, Any]
    meta_data_token: str
    parameters: JsonSchemaUnion
    purpose: str
    skip_fillers: bool | str
    wait_file: str
    wait_file_loops: float | str
    wait_for_fillers: bool | str
    web_hook_auth_pass: str
    web_hook_auth_password: str
    web_hook_auth_user: str
    web_hook_url: str


class AiSWAIGItemFillers(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    default: Any
    auto: Any


class AiSWAIG(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    defaults: AiSWAIGDefaults
    functions: list[AiSWAIGFunctionsItem]
    hooks: list[AiSWAIGHooksItem]
    includes: list[AiSWAIGIncludesItem]
    internal_fillers: AiSWAIGInternalFillers
    mcp_servers: list[AiSWAIGMcpServersItem]
    native_functions: list[str]


class AiSWAIGDefaults(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    meta_data: Any
    meta_data_token: str
    web_hook_auth_pass: str
    web_hook_auth_password: str
    web_hook_auth_user: str
    web_hook_url: str


class AiSWAIGFunctionsItem(TypedDict, total=False):
    """Without one of `data_map` / `web_hook_url`, one of `description` / `purpose` and `function`, the element has no effect: it is accepted and ignored, not rejected.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    description: str
    active: bool | float | str
    argument: JsonSchemaUnion
    data_map: DataMap
    fillers: AiSWAIGFunctionsItemFillers
    function: str
    meta_data: dict[str, Any]
    meta_data_token: str
    parameters: JsonSchemaUnion
    purpose: str
    skip_fillers: bool | str
    wait_file: str
    wait_file_loops: float | str
    wait_for_fillers: bool | str
    web_hook_auth_pass: str
    web_hook_auth_password: str
    web_hook_auth_user: str
    web_hook_url: str


class AiSWAIGFunctionsItemFillers(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    default: Any
    auto: Any


class AiSWAIGHooksItem(TypedDict, total=False):
    """Without one of `data_map` / `web_hook_url`, one of `description` / `purpose` and `function`, the element has no effect: it is accepted and ignored, not rejected.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    description: str
    active: bool | float | str
    argument: JsonSchemaUnion
    data_map: DataMap
    fillers: AiSWAIGHooksItemFillers
    function: str
    meta_data: dict[str, Any]
    meta_data_token: str
    parameters: JsonSchemaUnion
    purpose: str
    skip_fillers: bool | str
    wait_file: str
    wait_file_loops: float | str
    wait_for_fillers: bool | str
    web_hook_auth_pass: str
    web_hook_auth_password: str
    web_hook_auth_user: str
    web_hook_url: str


class AiSWAIGHooksItemFillers(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    default: Any
    auto: Any


class AiSWAIGIncludesItem(TypedDict, total=False):
    """Without `functions` and `url`, the element has no effect: it is accepted and ignored, not rejected.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    auth_password: str
    auth_user: str
    functions: list[Any]
    meta_data: dict[str, Any]
    url: str


class AiSWAIGInternalFillers(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    adjust_response_latency: AiSWAIGInternalFillersAdjustResponseLatency
    change_context: AiSWAIGInternalFillersChangeContext
    check_time: AiSWAIGInternalFillersCheckTime
    get_ideal_strategy: AiSWAIGInternalFillersGetIdealStrategy
    get_visual_input: AiSWAIGInternalFillersGetVisualInput
    next_step: AiSWAIGInternalFillersNextStep
    pause_conversation: AiSWAIGInternalFillersPauseConversation
    wait_for_user: AiSWAIGInternalFillersWaitForUser
    wait_seconds: AiSWAIGInternalFillersWaitSeconds


class AiSWAIGInternalFillersAdjustResponseLatency(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    default: Any
    auto: Any


class AiSWAIGInternalFillersChangeContext(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    default: Any
    auto: Any


class AiSWAIGInternalFillersCheckTime(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    default: Any
    auto: Any


class AiSWAIGInternalFillersGetIdealStrategy(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    default: Any
    auto: Any


class AiSWAIGInternalFillersGetVisualInput(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    default: Any
    auto: Any


class AiSWAIGInternalFillersNextStep(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    default: Any
    auto: Any


class AiSWAIGInternalFillersPauseConversation(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    default: Any
    auto: Any


class AiSWAIGInternalFillersWaitForUser(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    default: Any
    auto: Any


class AiSWAIGInternalFillersWaitSeconds(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    default: Any
    auto: Any


class AiSWAIGMcpServersItem(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    headers: dict[str, Any]
    resource_vars: dict[str, Any]
    resources: bool | str
    url: str


class AiHintsItem(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    pattern: str
    hint: str
    ignore_case: bool | str
    replace: str


class AiLanguagesItem(TypedDict, total=False):
    """Without one of `code` / `listen_language`, `name` and `voice`, the element has no effect: it is accepted and ignored, not rejected.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    auto_emotion: bool | str
    auto_speed: bool | str
    code: list[Any] | str
    double_turn_fillers: list[Any]
    engine: str
    fillers: list[Any]
    function_fillers: list[Any]
    listen_language: list[Any] | str
    model: str
    name: str
    params: AiLanguagesItemParams
    pronounce: list[Any]
    speech_fillers: list[Any]
    turn_fillers: list[Any]
    voice: str


class AiLanguagesItemParams(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    emotion: str
    pitch: float | str
    similarity: float | str
    speakingRate: float | str
    speed: float | str
    stability: float | str
    streaming: bool | str
    temperature: float | str
    vol: float | str


class AiMultilingual(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    allowed: list[Any]
    engine: str
    fillers: list[Any] | AiMultilingualFillers
    function_fillers: list[Any] | AiMultilingualFunctionFillers
    languages: list[Any]
    min_switch_words: float
    model: str
    provider: str
    start_language: str
    turn_fillers: list[Any] | AiMultilingualTurnFillers


class AiMultilingualFillers(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    default: Any
    auto: Any


class AiMultilingualFunctionFillers(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    default: Any
    auto: Any


class AiMultilingualTurnFillers(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    default: Any


class AiParams(TypedDict, total=False):
    """An object of any necessary parameters for the API call.

    The key is the parameter name and the value is the parameter value.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        inner_dialog_prompt: The default applies only when `enable_inner_dialog` /
            `inner_dialog_scorecard` enables it; otherwise the value stays unset.
        languages_enabled: Deprecated.
    """

    acknowledge_interruptions: int | str | bool
    acoustic_eot_gate_prob: float | str
    acoustic_eot_trust_prob: float | str
    ai_model: str
    ai_name: str
    ai_volume: int | str
    app_name: str
    asr_diarize: bool | float | str
    asr_params: dict[str, Any]
    asr_smart_format: bool | float | str
    asr_speaker_affinity: bool | float | str
    attention_escalate_prompt: str
    attention_timeout: int | str
    attention_timeout_prompt: str
    auth_token: str
    auto_correct: bool | float | str
    azure_stream_first: bool | float | str
    azure_tts_key: str
    background_file: str
    background_file_loops: int | str
    background_file_volume: int | str
    barge_functions: bool | float | str
    barge_match_string: str
    barge_min_words: int | str
    bill_all_tts: bool | float | str
    cache: bool | float | str
    call_uuid: str
    cartesia_key: str
    cartesia_model: str
    cartesia_stream_first: bool | float | str
    confidence: float | str
    conscience: str
    conversation_id: str
    conversation_sliding_window: int | str
    convo: list[AiParamsConvoItem]
    debug_webhook_level: int | str
    debug_webhook_url: str
    deepgram_key_override: str
    deepgram_stream_first: bool | float | str
    deepgram_tts_key: str
    deepgram_url_override: str
    developer_prompt: str
    digit_terminators: str
    digit_timeout: int | str
    direction: str
    double_turn_filler_every_n: float | str
    double_turn_filler_min_ms: float | str
    double_turn_model: str
    double_turn_prompt: str
    double_turn_wait_ms: float | str
    double_turns: bool | str
    eleven_labs_key: str
    eleven_labs_model: str
    eleven_labs_similarity: float | str
    eleven_labs_stability: float | str
    eleven_labs_stream_first: bool | float | str
    enable_barge: str | bool
    enable_inner_dialog: bool | str
    enable_pause: bool | str
    enable_text_normalization: str
    enable_thinking: bool | str
    enable_turn_detection: bool | str
    enable_vision: bool | str
    end_of_speech_timeout: int | str
    energy_level: float | str
    escalate_after_ms: int | str
    escalate_after_turns: int | str
    event_webhook_url: str
    ext: str
    first_word_timeout: int | str
    fish_key: str
    fish_model: str
    function_filler_sequence_gap_ms: float | str
    function_wait_for_talking: bool | float | str
    functions_on_no_response: bool | float | str
    grok_key: str
    groq_tts_key: str
    hard_stop_prompt: str
    hard_stop_time: str
    hold_music: str
    hold_on_process: bool | float | str
    inactivity_timeout: int | str
    initial_sleep_ms: int | str
    inner_dialog: AiParamsInnerDialog
    inner_dialog_model: str
    inner_dialog_prompt: str
    inner_dialog_scorecard: bool | AiParamsInnerDialogScorecard
    input_poll_freq: int | str
    interrupt_on_noise: int | str | bool
    interrupt_prompt: str
    inworld_apikey: str
    inworld_key: str
    inworld_model: str
    language: str
    languages_enabled: bool | float | str
    lipsync_debug: bool | float | str
    llm_diarize_aware: bool | float | str
    local_tz: str
    max_emotion: int | str
    max_response_tokens: float | str
    min_utterance_ms: int | str
    minimax_key: str
    minimax_model: str
    mistral_key: str
    mistral_model: str
    model: str
    openai_asr_engine: str
    openai_azure: bool | float | str
    openai_gcloud_version: str
    openai_stream_first: bool | float | str
    openai_tts_key: str
    openai_tts_url: str
    outbound_attention_timeout: int | str
    pcm_channels: int | str
    pcm_rate: int | str
    persist_global_data: bool | str
    pom_format: str
    provider: str
    pvt_params: str
    realtime: AiParamsRealtime
    redact_prompt: str
    rime_apikey: str
    rime_key: str
    rime_model: str
    rime_stream_first: bool | float | str
    sample_rate: int | str
    save_conversation: bool | float | str
    send_single_llm_response: bool | float | str
    similarity: float | str
    smallest_key: str
    smallest_model: str
    speak_when_spoken_to: bool | str
    speaker: str
    speech_event_timeout: int | str
    speech_gen_quick_stops: int | str
    speech_timeout: int | str
    speechify_key: str
    speechify_loudness_normalization: bool | float | str
    speechify_model: str
    speechify_output_format: str
    speechify_stream_first: bool | float | str
    speechify_text_normalization: bool | float | str
    speed: float | str
    stability: float | str
    start_paused: bool | str
    static_greeting: str
    static_greeting_no_barge: bool | float | str
    stream_first: bool | float | str
    streaming: bool | float | str
    strict_mode: str
    summary_mode: str
    swaig_allow_settings: bool | float | str
    swaig_allow_swml: bool | float | str
    swaig_post_conversation: bool | float | str
    swaig_post_swml_vars: list[str] | bool | str
    swaig_set_global_data: bool | float | str
    target_first_segment_ms: int | str
    text_normalization_far_dir: str
    thinking_model: str
    tool_result_distill: bool | AiParamsToolResultDistill
    transfer_summary: bool | float | str
    transparent_barge: bool | float | str
    transparent_barge_max_time: int | str
    tts_number_format: str
    turn_detection: bool | str
    turn_detection_min_length: int | str
    turn_detection_timeout: int | str
    turn_filler_every_n: float | str
    turn_filler_min_ms: float | str
    turn_filler_sources: str
    url: str
    utility_model: str
    vad_config: str
    video_fps: int | str
    video_idle_file: str
    video_listening_file: str
    video_scale: str
    video_talking_file: str
    vision_model: str
    voice_name: str
    vol: int | str
    wait_for_user: bool | float | str
    wake_prefix: str


class AiParamsConvoItem(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    content: str
    lang: str
    role: str
    tool_call_id: str
    tool_calls: list[Any]


class AiParamsInnerDialog(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    SWAIG: AiParamsInnerDialogSWAIG


class AiParamsInnerDialogSWAIG(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    defaults: AiParamsInnerDialogSWAIGDefaults
    functions: list[Any]


class AiParamsInnerDialogSWAIGDefaults(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    web_hook_auth_pass: str
    web_hook_auth_password: str
    web_hook_auth_user: str
    web_hook_url: str


class AiParamsInnerDialogScorecard(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    dials: list[Any]
    replace: bool | str


class AiParamsRealtime(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    input_transcription: str
    local_vad: bool | str
    local_vad_frame_ms: float | str
    local_vad_threshold: float | str
    noise_reduction: str
    packets_per_send: float | str
    reasoning_effort: str
    speed: float | str
    temperature: float | str
    tool_model: str
    vad_eagerness: str
    vad_prefix_padding_ms: float | str
    vad_silence_duration_ms: float | str
    vad_threshold: float | str
    vad_type: str
    voice: str


class AiParamsToolResultDistill(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    enabled: bool | str
    min_chars: float
    model: str
    prompt: str


class AiPostPrompt(TypedDict, total=False):
    """The final set of instructions and configuration settings to send to the agent.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    frequency_penalty: Any
    max_completion_tokens: float
    max_tokens: float
    model: str
    pom: list[AiPostPromptPomItem]
    presence_penalty: Any
    reasoning_effort: str
    temperature: float
    text: str
    top_p: float
    verbosity: str


class AiPostPromptPomItem(TypedDict, total=False):
    """Without one of `body` / `bullets` / `subsections`, the element has no effect: it is accepted and ignored, not rejected.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    title: str
    body: str
    bullets: list[Any]
    numbered: bool
    numberedBullets: bool
    subsections: list[Any]


class AiPrompt(TypedDict, total=False):
    """Defines the AI agent's personality, goals, behaviors, and instructions for handling conversations.

    The prompt establishes how the agent should interact with callers, what information
    it should gather, and how it should respond to various scenarios. It is recommended
    to write prompts using markdown formatting.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    contexts: dict[str, Context]
    frequency_penalty: Any
    max_completion_tokens: float
    max_tokens: float
    model: str
    pom: list[AiPromptPomItem]
    presence_penalty: Any
    reasoning_effort: str
    steps: list[Step]
    temperature: float
    text: str
    top_p: float
    verbosity: str


class AiPromptPomItem(TypedDict, total=False):
    """Without one of `body` / `bullets` / `subsections`, the element has no effect: it is accepted and ignored, not rejected.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    title: str
    body: str
    bullets: list[Any]
    numbered: bool
    numberedBullets: bool
    subsections: list[Any]


AiPronounceItem = TypedDict(
    "AiPronounceItem",
    {
        "ignore_case": "bool | float | str",
        "replace": "str",
        "with": "str",
    },
    total=False,
)
AiPronounceItem.__doc__ = """Without `replace` and `with`, the element has no effect: it is accepted and ignored, not rejected.

Open shape: extra server keys are permitted and partial payloads are valid; not
validated at runtime (a TypedDict is a plain ``dict``).

Wire-only keys (not valid Python identifiers, so they are listed here rather than as
attributes; read them with item access):
- ``with`` (``str``)
"""


class AiSidecarConfig(TypedDict, total=False):
    """Start ai_sidecar mode — live_transcribe with an LLM/SWAIG/MCP loop on top.

    Without `lang`, the operation has no effect: it is accepted and ignored, not
    rejected.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        SWAIG: SWAIG functions and MCP servers available to the sidecar.
        action: Summarize the conversation instead of starting a sidecar. When you
            include `action.summarize`, the request generates a one-off summary and
            returns rather than attaching a sidecar.
        customer_role: Which leg is the customer, used as the turn-end trigger source.
            **Default:** `remote-caller`.
        direction: The call legs to observe. Both legs are required — a single-leg value
            is rejected. When omitted, both legs are observed. **Default:** both legs
            (`remote-caller` and `local-caller`).
        global_data: A key-value object of data that is available throughout the sidecar
            session. You can reference it in the prompt with variable expansion, and it
            is included in the requests sent to your tools. It also persists across
            sessions on the same call leg.
        hints: Hints that improve speech recognition of specific terms, such as product
            names, competitor names, jargon, or customer names. Strongly recommended.
        lang: The conversation language as a single BCP-47 tag. Sets the speech
            recognition language and is shared with the model as a hint.
        model: The model used for the sidecar's advice and its end-of-call summaries.
            Suggested values: `gpt-4o-mini`, `gpt-4.1-mini`, `gpt-4.1-nano`.
            **Default:** `gpt-4o-mini`.
        params: Tuning options for the sidecar.
        permissions: SWAIG permission overrides. Defaults to all permissions enabled.
        prompt: The prompt used to write the summary. May be given as a string, or as an
            object with a `file` key naming a file to read it from. Defaults to `Be
            helpful.`
        url: The webhook URL the sidecar POSTs its callbacks to. Receives both
            transcription events and sidecar callbacks. When unset, callbacks are
            published only on the relay topic and no webhook POST is made. Basic auth
            can be embedded in the URL in the format `username:password@url`.
    """

    SWAIG: AiSidecarSWAIG | SWMLVar
    action: dict[str, Any] | SWMLVar
    customer_role: str | SWMLVar
    direction: list[str | SWMLVar] | SWMLVar
    global_data: dict[str, Any] | SWMLVar
    hints: list[str | SWMLVar] | SWMLVar
    lang: str | SWMLVar
    model: str | SWMLVar
    params: AiSidecarParams | SWMLVar
    permissions: AiSidecarPermissions | SWMLVar
    prompt: AiSidecarPrompt | str | SWMLVar
    url: str | SWMLVar


class AiSidecarSWAIG(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    defaults: AiSidecarSWAIGDefaults | SWMLVar
    functions: list[AiSidecarSWAIGFunctionsItem | SWMLVar] | SWMLVar
    mcp_servers: list[Any] | SWMLVar


class AiSidecarSWAIGDefaults(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    web_hook_auth_pass: str | SWMLVar
    web_hook_auth_password: str | SWMLVar
    web_hook_auth_user: str | SWMLVar
    web_hook_url: str | SWMLVar


class AiSidecarSWAIGFunctionsItem(TypedDict, total=False):
    """Without `function`, the element has no effect: it is accepted and ignored, not rejected.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    description: str | SWMLVar
    function: str | SWMLVar
    parameters: JsonSchemaUnion | SWMLVar
    purpose: str | SWMLVar
    web_hook_auth_pass: str | SWMLVar
    web_hook_auth_password: str | SWMLVar
    web_hook_auth_user: str | SWMLVar
    web_hook_url: str | SWMLVar


class AiSidecarParams(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    act_on_channel: bool | SWMLVar
    ai_summary: bool | SWMLVar
    ai_summary_prompt: str | SWMLVar
    debug: bool | SWMLVar
    debug_level: int | SWMLVar
    deepgram_key_override: str | SWMLVar
    deepgram_url_override: str | SWMLVar
    final_summary: bool | SWMLVar
    idle_timeout_ms: int | SWMLVar
    live_events: bool | SWMLVar
    max_history_tokens: int | SWMLVar
    max_iters_per_tick: int | SWMLVar
    min_interval_ms: int | SWMLVar
    speech_engine: str | SWMLVar
    speech_timeout: int | SWMLVar
    summary_model: str | SWMLVar
    transcribe_prompt: str | SWMLVar
    vad_silence_ms: int | SWMLVar
    vad_thresh: int | SWMLVar
    verbose_utterances: bool | SWMLVar


class AiSidecarPermissions(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    swaig_allow_settings: bool | SWMLVar
    swaig_allow_swml: bool | SWMLVar
    swaig_set_global_data: bool | SWMLVar


class AiSidecarPrompt(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    file: str | SWMLVar


class AmazonBedrockConfig(TypedDict, total=False):
    """Creates a new Bedrock AI Agent.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        SWAIG: An object holding the user-defined functions/endpoints that can be
            executed during the dialogue. The engine reads two keys off it: `functions`,
            the array of function definitions, and `defaults`, an object of settings
            applied to each of them.
        global_data: A powerful and flexible environmental variable which can accept
            arbitrary data that is set initially in the SWML script or from the SWML
            `set_global_data` action. This data can be referenced `globally`. All
            contained information can be accessed and expanded within the prompt - for
            example, by using a template string.
        params: A JSON object containing parameters as key-value pairs.
        post_prompt: The final set of instructions and configuration settings to send to
            the agent.
        post_prompt_url: The URL to which to send status callbacks and reports.
            Authentication can also be set in the url in the format of
            `username:password@url`.
        prompt: Establishes the initial set of instructions and settings to configure
            the agent.
    """

    SWAIG: AmazonBedrockSWAIG
    app_name: str
    assistant_name: str
    assistant_prompt: str
    conversation_id: str
    global_data: dict[str, Any]
    greeting_prompt: AmazonBedrockGreetingPrompt
    params: AmazonBedrockParams
    post_prompt: AmazonBedrockPostPrompt
    post_prompt_url: str
    prompt: AmazonBedrockPrompt
    transcript_webhook_url: str


class AmazonBedrockSWAIG(TypedDict, total=False):
    """An object holding the user-defined functions/endpoints that can be executed during the dialogue.

    The engine reads two keys off it: `functions`, the array of function definitions,
    and `defaults`, an object of settings applied to each of them.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    defaults: AmazonBedrockSWAIGDefaults
    functions: list[AmazonBedrockSWAIGFunctionsItem]


class AmazonBedrockSWAIGDefaults(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    web_hook_url: str


class AmazonBedrockSWAIGFunctionsItem(TypedDict, total=False):
    """Without `description` and `function`, `SWAIG` (checked only where amazon_bedrock discards the result) has no effect: it is accepted and ignored, not rejected.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    description: str
    data_map: DataMap
    function: str
    meta_data: dict[str, Any]
    meta_data_token: str
    parameters: JsonSchema
    web_hook_url: str


class AmazonBedrockGreetingPrompt(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    role: str
    text: str


class AmazonBedrockParams(TypedDict, total=False):
    """A JSON object containing parameters as key-value pairs.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        attention_timeout: Effective range 1000..60000 (0 is also accepted). A value
            outside it is ignored by the engine rather than rejected.
        hard_stop_prompt: The default applies only when `hard_stop_time` enables it;
            otherwise the value stays unset.
        inactivity_timeout: Effective range 10000..3600000 (0 is also accepted). A value
            outside it is ignored by the engine rather than rejected.
    """

    attention_timeout: float | str
    compact_conversation_time: str
    compact_strategy: str
    hard_stop_prompt: str
    hard_stop_time: str
    inactivity_timeout: float | str
    video_idle_file: str
    video_listening_file: str
    video_talking_file: str


class AmazonBedrockPostPrompt(TypedDict, total=False):
    """The final set of instructions and configuration settings to send to the agent.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    pom: list[AmazonBedrockPostPromptPomItem]
    text: str


class AmazonBedrockPostPromptPomItem(TypedDict, total=False):
    """Without one of `body` / `bullets` / `subsections`, the element has no effect: it is accepted and ignored, not rejected.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    title: str
    body: str
    bullets: list[Any]
    numbered: bool
    numberedBullets: bool
    subsections: list[Any]


class AmazonBedrockPrompt(TypedDict, total=False):
    """Establishes the initial set of instructions and settings to configure the agent.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    pom: list[AmazonBedrockPromptPomItem]
    temperature: float | str
    text: str
    top_p: float | str
    voice_id: str


class AmazonBedrockPromptPomItem(TypedDict, total=False):
    """Without one of `body` / `bullets` / `subsections`, the element has no effect: it is accepted and ignored, not rejected.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    title: str
    body: str
    bullets: list[Any]
    numbered: bool
    numberedBullets: bool
    subsections: list[Any]


class AnswerConfig(TypedDict, total=False):
    """Answer incoming call and set an optional maximum duration.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        codecs: Comma-separated string of codecs to offer. Valid codecs are: PCMU, PCMA,
            G722, G729, AMR-WB, OPUS, VP8, H264.
        max_duration: Maximum duration in seconds for the call. Defaults to `14400`
            seconds (4 hours).
        password: Password to use for SIP authentication.
        username: Username to use for SIP authentication.
    """

    codecs: (
        str
        | list[Literal["PCMU", "PCMA", "OPUS", "G722", "G729", "AMR-WB", "VP8", "H264"]]
        | SWMLVar
    )
    max_duration: float | SWMLVar
    password: str | SWMLVar
    username: str | SWMLVar


class BindDigitConfig(TypedDict, total=False):
    """Bind DTMF digit actions.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    digits: str
    max_triggers: int | SWMLVar
    method: str
    params: dict[str, Any]
    realm: str


class ClearDigitBindingsConfig(TypedDict, total=False):
    """Clear all digit bindings.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    realm: str


CondItem = TypedDict(
    "CondItem",
    {
        "else": "list[SWMLMethod]",
        "then": "list[SWMLMethod]",
        "when": "str",
    },
    total=False,
)
CondItem.__doc__ = """Open shape: extra server keys permitted; not validated at runtime.

Wire-only keys (not valid Python identifiers, so they are listed here rather than as
attributes; read them with item access):
- ``else`` (``list[SWMLMethod]``)
"""


ConnectConfig = TypedDict(
    "ConnectConfig",
    {
        "answer_on_bridge": "bool | str | SWMLVar",
        "authorization_bearer_token": "str | SWMLVar",
        "call_state_events": "list[str] | SWMLVar",
        "call_state_url": "str | SWMLVar",
        "codec": "str | SWMLVar",
        "codecs": "str | list[Any] | SWMLVar",
        "confirm": "str | list[SWMLMethod] | ConnectConfirm | SWMLVar",
        "confirm_timeout": "int | SWMLVar",
        "custom_parameters": "dict[str, str] | SWMLVar",
        "encryption": "Literal['mandatory', 'optional', 'forbidden'] | SWMLVar",
        "execute_after_queue": "str | SWMLVar",
        "from": "str | SWMLVar",
        "from_name": "str | SWMLVar",
        "headers": "list[ConnectSipHeader]",
        "max_duration": "float | SWMLVar",
        "name": "str | SWMLVar",
        "parallel": "list[ConnectDevice]",
        "password": "str | SWMLVar",
        "realtime": "bool | SWMLVar",
        "result": "list[ConnectResultItem] | ConnectResult",
        "ringback": "bool | str | list[str] | RingbackConfig",
        "serial": "list[ConnectDevice]",
        "serial_parallel": "list[ConnectSerialParallel]",
        "session_timeout": "int | SWMLVar",
        "status_url": "str | SWMLVar",
        "status_url_method": "Literal['GET', 'POST'] | SWMLVar",
        "stop_all_on_reject": "list[Any] | bool | str | SWMLVar",
        "timeout": "int | SWMLVar",
        "to": "str | SWMLVar",
        "username": "str | SWMLVar",
        "webrtc_media": "bool | SWMLVar",
    },
    total=False,
)
ConnectConfig.__doc__ = """Dial a SIP URI or phone number.

Open shape: extra server keys are permitted and partial payloads are valid; not
validated at runtime (a TypedDict is a plain ``dict``).

Wire-only keys (not valid Python identifiers, so they are listed here rather than as
attributes; read them with item access):
- ``from`` (``str | SWMLVar``): The caller ID to use when dialing the number.

Attributes:
    answer_on_bridge: Delay answer until the B-leg answers. Default is `false`.
    call_state_events: An array of call state event names to be notified about.
        Allowed event names are:
        - `created`
        - `ringing`
        - `answered`
        - `ended`
    call_state_url: Webhook URL to send call status change notifications to.
        Authentication can also be set in the URL in the format of
        `username:password@url`.
    codecs: Comma-separated string of codecs to offer. It has no effect on calls to
        phone numbers. Based on SignalWire settings.
    confirm: Confirmation to execute when the call is connected. Can be either:
        - A URL (string) that returns a SWML document
        - An array of SWML methods to execute inline
    confirm_timeout: The amount of time, in seconds, to wait for the `confirm` URL
        to return a response
    encryption: Encryption setting to use. **Possible values:** `mandatory`,
        `optional`, `forbidden`
    from_name: The caller ID name shown to the person you're calling, displayed
        alongside the `from` number (sometimes called CNAM). Applies to SIP calls
        only — it has no effect on calls to phone numbers. When set at the top
        level, every destination in a `serial`, `parallel`, or `serial_parallel`
        group uses this name, unless that destination sets its own `from_name`.
    headers: Custom SIP headers to add to INVITE. It Has no effect on calls to phone
        numbers.
    max_duration: Maximum duration, in seconds, allowed for the call. Default is
        `14400` seconds.
    parallel: Array of destination objects to dial simultaneously. All destinations
        ring at the same time — the first to answer is bridged and the remaining
        calls are cancelled.
    password: SIP password to use for authentication when dialing a SIP URI. Has no
        effect on calls to phone numbers.
    result: Action to take based on the result of the call. This will run once the
        peer leg of the call has ended. Will use the switch method when the
        return_value is an object, and will use the cond method when the
        return_value is an array.
    ringback: Ringback to play while the call is connecting: a URL, a list of URLs,
        or a play object (`url` / `urls` / `volume`). `false` turns the generated
        ringback off and passes the far end's early media through. If not specified,
        plays audio from the provider.
    serial: Array of destination objects to dial in order. Each destination is tried
        sequentially — if the current destination does not answer, the next one in
        the array is attempted.
    serial_parallel: Two-dimensional array combining serial and parallel strategies.
        The outer array is the **serial** dimension — each element is a group tried
        in order. Each inner array is the **parallel** dimension — all destinations
        in that group are dialed simultaneously. If no destination in the current
        group answers, the next group is attempted.
    session_timeout: Time, in seconds, to set the SIP `Session-Expires` header in
        INVITE. Must be a positive, non-zero number. It has no effect on calls to
        phone numbers. Based on SignalWire settings.
    status_url: HTTP or HTTPS URL to deliver connect status events. These events
        report the overall status of the connect operation (connecting, connected,
        failed, disconnected) via a `calling.call.connect` event.
    timeout: Time, in seconds, to wait for the call to be answered. Default is 60
        seconds.
    to: Destination to dial. Can be:
        - Phone number in E.164 format (e.g., "+15552345678")
        - SIP URI (e.g., "sip:alice@example.com")
        - Resource Address (e.g., "/public/test_room")
        - Queue (e.g., "queue:support")
        - WebSocket stream (e.g., "stream:wss://example.com/audio")
    username: SIP username to use for authentication when dialing a SIP URI. Has no
        effect on calls to phone numbers.
    webrtc_media: If true, WebRTC media is offered to the SIP endpoint. It has no
        effect on calls to phone numbers. Default is `false`.
"""


class ConnectConfirm(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    code: dict[str, Any]
    meta: Any


ConnectResultItem = TypedDict(
    "ConnectResultItem",
    {
        "else": "list[SWMLMethod]",
        "then": "list[SWMLMethod]",
        "when": "str",
    },
    total=False,
)
ConnectResultItem.__doc__ = """Open shape: extra server keys permitted; not validated at runtime.

Wire-only keys (not valid Python identifiers, so they are listed here rather than as
attributes; read them with item access):
- ``else`` (``list[SWMLMethod]``)
"""


class ConnectResult(TypedDict, total=False):
    """Execute different instructions based on a variable's value.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        default: Array of SWML methods to execute if no `case` matches. If omitted and
            no case matches, execution stops with an error.
        case: Map of values to arrays of SWML methods to execute. The key is the value
            to compare against `variable` (after applying `transform`); the value is the
            array of methods to run on match.
        variable: Variable path to match. Specified without the `%{}` wrapper (e.g.
            `message.body`).
    """

    default: list[SWMLMethod] | ConnectResultDefault
    case: dict[str, list[SWMLMethod] | ConnectResultCaseValue]
    variable: str | SWMLVar


class ConnectResultDefault(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    code: dict[str, Any]
    meta: Any


class ConnectResultCaseValue(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    code: dict[str, Any]
    meta: Any


class ConnectDeviceConfirm(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    code: dict[str, Any]
    meta: Any


class DetectMachineConfig(TypedDict, total=False):
    """A detection method that combines AMD (Answering Machine Detection) and fax detection.

    Detect whether the user on the other end of the call is a machine (fax, voicemail,
    etc.) or a human. The detection result(s) will be sent to the specified status_url
    as a POST request and will also be saved in the detect_result variable.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        detect_message_end: If `true`, stops detection on beep / end of voicemail
            greeting. Default `false`.
        detectors: Comma-separated string of detectors to enable. Valid values: `amd`,
            `fax`.
        end_silence_timeout: How long to wait for voice to finish. Default `1.0`.
        initial_timeout: How long to wait for initial voice before giving up. Default
            `4.5`.
        machine_ready_timeout: How long to wait for voice to finish before firing READY
            event. Default is `end_silence_timeout`.
        machine_voice_threshold: The number of seconds of ongoing voice activity
            required to classify as MACHINE. Default `1.25`.
        machine_words_threshold: The minimum number of words that must be detected in a
            single utterance before classifying the call as MACHINE. Default `6`.
        status_url: The http(s) URL to deliver detector events to.
        timeout: The max time to run detector. Default `30.0` seconds.
        tone: The tone to detect, will only receive remote side tone. Default `CED`.
        wait: If false, the detector will run asynchronously and status_url must be set.
            If true, the detector will wait for detection to complete before moving to
            the next SWML instruction. Default is `true`.
    """

    detect_message_end: bool | SWMLVar
    detectors: str | SWMLVar
    end_silence_timeout: float | SWMLVar
    initial_timeout: float | SWMLVar
    machine_ready_timeout: float | SWMLVar
    machine_voice_threshold: float | SWMLVar
    machine_words_threshold: int | SWMLVar
    status_url: str | SWMLVar
    timeout: float | SWMLVar
    tone: Literal["CNG", "CED", "cng", "ced"] | SWMLVar
    wait: bool | SWMLVar


class EchoConfig(TypedDict, total=False):
    """Echo audio back to the caller.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    timeout: int | SWMLVar


class EnterQueueConfig(TypedDict, total=False):
    """Place the current call in a named queue where it will wait to be connected to an available agent or resource.

    While waiting, callers will hear music or custom audio. When an agent connects to
    the queue (using the connect method), the caller and agent are bridged together.
    After the bridge completes, execution continues with the SWML script specified in
    transfer_after_bridge.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        queue_name: Name of the queue to enter. If a queue with this name does not
            exist, it will be automatically created.
        status_url: HTTP or HTTPS URL to deliver queue status events. Default not set
        wait_time: Maximum time in seconds to wait in the queue before timeout. Default
            `180`
        wait_url: URL for media to play while waiting in the queue. Default hold music
            will be played if not set
    """

    execute_after_queue: str | SWMLVar
    queue_name: str | SWMLVar
    status_url: str | SWMLVar
    wait_time: int | SWMLVar
    wait_url: str | SWMLVar
    whisper_url: str | SWMLVar


class ExecuteConfig(TypedDict, total=False):
    """Execute a specified section or URL as a subroutine, and upon completion, return to the current document.

    Use the return statement to pass any return values or objects back to the current
    document.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        dest: Name of the section to execute. Must reference a section in the current
            document.
        meta: User-defined metadata, ignored by SignalWire
        on_return: The list of SWML instructions to be executed when the executed
            section or URL returns
        params: Parameters accessible as `params.*` in the called section. Replaces
            (does not merge with) any outer `params` from the caller.
        result: Action to take based on the result of the call. This will run once the
            peer leg of the call has ended. Will use the switch method when the
            return_value is an object, and will use the cond method when the
            return_value is an array.
    """

    dest: str | SWMLVar
    meta: dict[str, Any]
    on_return: list[SWMLMethod] | ExecuteOnReturn
    params: dict[str, Any] | SWMLVar
    result: list[ExecuteResultItem] | ExecuteResult


class ExecuteOnReturn(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    code: dict[str, Any]
    meta: Any


ExecuteResultItem = TypedDict(
    "ExecuteResultItem",
    {
        "else": "list[SWMLMethod]",
        "then": "list[SWMLMethod]",
        "when": "str",
    },
    total=False,
)
ExecuteResultItem.__doc__ = """Open shape: extra server keys permitted; not validated at runtime.

Wire-only keys (not valid Python identifiers, so they are listed here rather than as
attributes; read them with item access):
- ``else`` (``list[SWMLMethod]``)
"""


class ExecuteResult(TypedDict, total=False):
    """Execute different instructions based on a variable's value.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        default: Array of SWML methods to execute if no `case` matches. If omitted and
            no case matches, execution stops with an error.
        case: Map of values to arrays of SWML methods to execute. The key is the value
            to compare against `variable` (after applying `transform`); the value is the
            array of methods to run on match.
        variable: Variable path to match. Specified without the `%{}` wrapper (e.g.
            `message.body`).
    """

    default: list[SWMLMethod] | ExecuteResultDefault
    case: dict[str, list[SWMLMethod] | ExecuteResultCaseValue]
    variable: str | SWMLVar


class ExecuteResultDefault(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    code: dict[str, Any]
    meta: Any


class ExecuteResultCaseValue(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    code: dict[str, Any]
    meta: Any


class ExecuteRpcConfig(TypedDict, total=False):
    """Execute a remote procedure call.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    call_id: str | SWMLVar
    method: str | SWMLVar
    node_id: str | SWMLVar
    params: dict[str, Any] | SWMLVar


class GotoConfig(TypedDict, total=False):
    """Jump to a label, optionally based on a condition.

    The label is looked up in the current section first and then in each enclosing
    block, so a `goto` inside `switch`, `cond` or `execute.on_return` can target a label
    in the section that contains it. A section run with `execute` cannot jump back into
    its caller.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        label: Label to jump to. Must reference a `label` step in the current section or
            in a section that encloses it.
        max: Maximum number of times this `goto` can jump to its label. Once the limit
            is reached, the section ends without running any further steps.
        when: A JavaScript condition that determines whether to perform the jump. If the
            condition evaluates to true, the jump is executed. If omitted, the jump is
            unconditional.
    """

    label: str | SWMLVar
    max: int | SWMLVar
    when: str | SWMLVar


class HangupConfig(TypedDict, total=False):
    """End the call with an optional reason.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        reason: The reason for hanging up the call.
    """

    reason: (
        Literal["hangup", "cancel", "busy", "noAnswer", "decline", "error"] | SWMLVar
    )


class JoinConferenceConfig(TypedDict, total=False):
    r"""Join an ad-hoc audio conference.

    This method allows you to connect the current call to a named conference where
    multiple participants can communicate simultaneously.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        beep: Sets the behavior of the beep sound when joining or leaving the
            conference. Default `\"true\"`.
        coach: Coach accepts a call SID of a call that is currently connected to an
            in-progress conference. Specifying a call SID that does not exist or is no
            longer connected will result in a failure.
        end_on_exit: Ends the conference when the main participant leaves. This means
            the end action will not wait on more participants to leave before ending.
            Default `false`.
        max_participants: The maximum number of participants allowed in the conference.
            If the limit is reached, new participants will not be able to join. Default
            `100000`.
        muted: Whether to join the conference in a muted state. If set to `true`, the
            participant will be muted upon joining. Default `false`.
        name: A friendly name to identify the stream at the WebSocket endpoint. Default
            not set
        record: Enables or disables recording of the conference. Default
            `\"do-not-record\"`.
        recording_status_callback: The URL to which recording status events will be
            sent. This URL must be publicly accessible and able to handle HTTP requests.
            Default not set
        recording_status_callback_event: Space-separated list of one or more events to
            send to the recording status callback URL. Possible values: `in-progress`,
            `completed`, `absent`. Default not set
        recording_status_callback_event_type: The content type used when sending
            recording status events to the recording status callback URL. Defaults to
            `relay`. An unlisted value is rejected rather than falling back to the
            default.
        recording_status_callback_method: The HTTP method to use when sending recording
            status events to the recording status callback URL. Default `\"POST\"`.
        region: Specifies the geographical region where the conference will be hosted.
            Default not set
        start_on_enter: Starts the conference when the main participant joins. This
            means the start action will not wait on more participants to join before
            starting. Default `true`.
        status_callback: The URL to which status events will be sent. This URL must be
            publicly accessible and able to handle HTTP requests. Default not set
        status_callback_event: Space-separated list of one or more events to send to the
            status callback URL. Possible values: `start`, `end`, `join`, `leave`,
            `mute`, `hold`, `modify`, `speaker`, `announcement`. Default not set
        status_callback_event_type: The content type used when sending status events to
            the status callback URL. Default not set
        status_callback_method: The HTTP method to use when sending status events to the
            status callback URL. Default `\"POST\"`.
        stream: Attach a bidirectional WebSocket stream to the conference. Conference
            audio is streamed to the `url`, enabling real-time audio processing,
            transcription, or AI agents that listen to the conference. Uses the same
            stream schema as the `stream` device type in `connect`.
        trim: If set to `trim-silence`, it will remove silence from the start of the
            recording. If set to `do-not-trim`, it will keep the silence. Default
            `\"trim-silence\"`.
        wait_url: A URL that will play media when the conference is put on hold. Default
            hold music will be played if not set
    """

    beep: Literal["true", "false", "onEnter", "onExit"] | SWMLVar
    coach: str | SWMLVar
    emit_call_quality: bool | SWMLVar
    end_on_exit: bool | SWMLVar
    max_participants: int | SWMLVar
    meta: JoinConferenceMeta | SWMLVar
    min_participants: int | SWMLVar
    muted: bool | SWMLVar
    name: str | SWMLVar
    record: Literal["do-not-record", "record-from-start"] | SWMLVar
    recording_status_callback: str | SWMLVar
    recording_status_callback_event: str | SWMLVar
    recording_status_callback_event_type: Literal["cxml", "laml", "relay"] | SWMLVar
    recording_status_callback_method: Literal["GET", "POST"] | SWMLVar
    region: Literal["global", "us", "eu", "ch"] | SWMLVar
    start_on_enter: bool | SWMLVar
    status_callback: str | SWMLVar
    status_callback_event: str | SWMLVar
    status_callback_event_type: Literal["cxml", "laml", "relay"] | SWMLVar
    status_callback_method: Literal["GET", "POST"] | SWMLVar
    stream: CallDeviceStream | SWMLVar
    trim: Literal["trim-silence", "do-not-trim"] | SWMLVar
    video: bool | SWMLVar
    video_layout: str | SWMLVar
    video_preview: bool | SWMLVar
    video_quality: Literal["720p", "1080p"] | SWMLVar
    wait_url: str | SWMLVar


class JoinConferenceMeta(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    private: Any
    public: Any


class JoinRoomConfig(TypedDict, total=False):
    """Join a RELAY room.

    If the room doesn't exist, it creates a new room.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        name: Name of the room to join. Allowed characters: A-Z, a-z, 0-9, underscore,
            and hyphen.
    """

    name: str | SWMLVar


class LabelConfig(TypedDict, total=False):
    """Mark any point of the SWML section with a label so that goto can jump to it.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        label: Mark any point of the SWML section with a label so that `goto` can jump
            to it. Must be unique within the section.
    """

    label: str


class LiveTranscribeConfig(TypedDict, total=False):
    """Start live transcription of the call.

    The transcription will be sent to the specified webhook URL. Without `action`, the
    operation has no effect: it is accepted and ignored, not rejected.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        action: The action to perform during live transcription.
    """

    action: str | LiveTranscribeAction | SWMLVar
    hints: list[LiveTranscribeHintsItem | str | SWMLVar] | SWMLVar


class LiveTranscribeAction(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    start: LiveTranscribeActionStart | SWMLVar
    stop: Any
    summarize: LiveTranscribeActionSummarize | SWMLVar


class LiveTranscribeActionStart(TypedDict, total=False):
    """Without `direction` and `lang`, `action` (checked only where live_transcribe discards the result) has no effect: it is accepted and ignored, not rejected.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    ai_summary: bool | SWMLVar
    ai_summary_prompt: str | SWMLVar
    debug_level: int | SWMLVar
    deepgram_key_override: str | SWMLVar
    deepgram_url_override: str | SWMLVar
    direction: list[str | SWMLVar] | SWMLVar
    hints: list[str | SWMLVar] | SWMLVar
    lang: str | SWMLVar
    live_events: bool | SWMLVar
    speech_engine: str | SWMLVar
    speech_timeout: int | SWMLVar
    vad_silence_ms: int | SWMLVar
    vad_thresh: int | SWMLVar
    verbose_utterances: bool | SWMLVar
    webhook: str | SWMLVar


class LiveTranscribeActionSummarize(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    ai_model: str | SWMLVar
    prompt: str | SWMLVar
    summary_prompt: str | SWMLVar
    webhook: str | SWMLVar


class LiveTranscribeHintsItem(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    pattern: str | SWMLVar
    hint: str | SWMLVar
    ignore_case: bool | str | SWMLVar
    replace: str | SWMLVar


class LiveTranslateConfig(TypedDict, total=False):
    """Start live translation of the call.

    The translation will be sent to the specified webhook URL. Without `action`, the
    operation has no effect: it is accepted and ignored, not rejected.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        action: The action to perform during live translation.
    """

    action: str | LiveTranslateAction | SWMLVar


class LiveTranslateAction(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    inject: LiveTranslateActionInject | SWMLVar
    start: LiveTranslateActionStart | SWMLVar
    stop: Any
    summarize: LiveTranslateActionSummarize | SWMLVar


class LiveTranslateActionInject(TypedDict, total=False):
    """Without `direction` and `message`, `action` (checked only where live_translate discards the result) has no effect: it is accepted and ignored, not rejected.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    direction: str | SWMLVar
    message: str | SWMLVar


class LiveTranslateActionStart(TypedDict, total=False):
    """Without `direction`, `from_lang` and `to_lang`, `action` (checked only where live_translate discards the result) has no effect: it is accepted and ignored, not rejected.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    ai_summary: bool | SWMLVar
    ai_summary_prompt: str | SWMLVar
    debug_level: int | SWMLVar
    deepgram_key_override: str | SWMLVar
    deepgram_url_override: str | SWMLVar
    direction: list[str | SWMLVar] | SWMLVar
    filter_from: str | SWMLVar
    filter_to: str | SWMLVar
    from_lang: str | SWMLVar
    from_voice: str | SWMLVar
    from_voice_params: dict[str, Any] | SWMLVar
    live_events: bool | SWMLVar
    mode: str | SWMLVar
    speech_engine: str | SWMLVar
    speech_timeout: int | SWMLVar
    to_lang: str | SWMLVar
    to_voice: str | SWMLVar
    to_voice_params: dict[str, Any] | SWMLVar
    translation_model: str | SWMLVar
    translation_model_params: dict[str, Any] | SWMLVar
    vad_silence_ms: int | SWMLVar
    vad_thresh: int | SWMLVar
    webhook: str | SWMLVar


class LiveTranslateActionSummarize(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    prompt: str | SWMLVar
    summary_prompt: str | SWMLVar
    webhook: str | SWMLVar


class PayConfig(TypedDict, total=False):
    """Enables secure payment processing during voice calls.

    When implemented, it manages the entire payment flow including data collection,
    validation, and processing through your configured payment gateway.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        description: Custom description of the payment provided in the request.
        charge_amount: The amount to charge against payment method passed in the
            request. `Float` value with no currency prefix passed as string.
        currency: Uses the ISO 4217 currency code of the charge amount.
        input: The method of how to collect the payment details. Currently only `dtmf`
            mode is supported.
        language: Language to use for prompts being played to the caller by the `pay`
            method.
        max_attempts: Number of times the `pay` method will retry to collect payment
            details.
        min_postal_code_length: The minimum length of the postal code the user must
            enter.
        parameters: Array of parameter objects to pass to your payment processor. The
            parameters are user-defined key-value pairs.
        payment_connector_url: The URL to make POST requests with all the gathered
            payment details. This URL is used to process the final payment transaction
            and return the results through the response.

            Visit [pay
            documentation](https://signalwire.com/docs/swml/reference/pay#payment_connector_url)
            for more important information.
        payment_method: Indicates the payment method which is going to be used in this
            payment request, `credit-card` or `ach-debit`. Default is `credit-card`.
        postal_code: Takes `true`, `false` or real postalcode (if it's known beforehand)
            to let pay method know whether to prompt for postal code. Default is `true`.
        prompts: Array of prompt objects for customizing the audio prompts during
            different stages of the payment process.
        security_code: Takes true or false to let pay method know whether to prompt for
            security code.
        status_url: The URL to send requests for each status change during the payment
            process.

            Visit [pay
            documentation](https://signalwire.com/docs/swml/reference/pay#status_url-request-body)
            for more important information.
        timeout: Limit in seconds that pay method waits for the caller to press another
            digit before moving on to validate the digits captured.
        token_type: Whether the payment is a one off payment or re-occurring.

            Allowed values:
            - `one-time`
            - `reusable`
        valid_card_types: List of payment cards allowed to use in the requested payment
            process separated by space.

            Allowed values:
            - `visa`
            - `mastercard`
            - `amex`
            - `maestro`
            - `discover`
            - `jcb`
            - `diners-club`
        voice: Text-to-speech voice to use. Please refer to [TTS
            documentation](https://signalwire.com/docs/platform/voice/tts) for more
            information.
    """

    description: str | SWMLVar
    bank_account_type: (
        Literal["consumer-checking", "consumer-savings", "commercial-checking"]
        | SWMLVar
    )
    charge_amount: str | SWMLVar
    currency: str | SWMLVar
    input: Literal["dtmf", "voice"] | SWMLVar
    language: str | SWMLVar
    max_attempts: str | SWMLVar
    min_postal_code_length: str | SWMLVar
    parameters: list[CallPayParameters | SWMLVar] | SWMLVar
    payment_connector_url: str | SWMLVar
    payment_method: Literal["credit-card", "ach-debit"] | SWMLVar
    postal_code: str | SWMLVar
    prompts: list[CallPayPrompts | SWMLVar] | SWMLVar
    say_voice: str | SWMLVar
    security_code: str | SWMLVar
    status_url: str | SWMLVar
    timeout: str | SWMLVar
    token_type: Literal["one-time", "reusable"] | SWMLVar
    valid_card_types: str | SWMLVar
    voice: str | SWMLVar


class PlayConfig(TypedDict, total=False):
    """Play file(s), ringtones, speech or silence.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        auto_answer: If `true`, the call will automatically answer as the sound is
            playing. If `false`, you will start playing the audio during early media.
            Default `true`.
        say_gender: Gender to use for the text to speech.
        say_language: The language to use for the text to speech.
        say_voice: The voice to use for the text to speech.
        status_url: http or https URL to deliver play status events
        url: URL to play. Required if `urls` is not present. Allowed URLs are:
            - http:// or https:// - audio file to GET
            - ring:[duration:]`<country code>` - ring tone to play. For example: ring:us
              to play single ring or ring:20.0:us to play ring for 20 seconds.
            - say:`<text to speak>` - Sentence to say
            - silence: `<duration>` - seconds of silence to play
        urls: Array of URLs to play. Required if `url` is not present. Allowed URLs are:
            - http:// or https:// - audio file to GET
            - ring:[duration:]`<country code>` - ring tone to play. For example: ring:us
              to play single ring or ring:20.0:us to play ring for 20 seconds.
            - say:`<text to speak>` - Sentence to say
            - silence: `<duration>` - seconds of silence to play
        volume: Volume level for the audio file. Default is `0`. Valid range is -40 to
            40.
    """

    auto_answer: bool | str | SWMLVar
    loop: int | SWMLVar
    say_gender: Literal["male", "female"] | SWMLVar
    say_language: str | SWMLVar
    say_voice: str | SWMLVar
    status_url: str | SWMLVar
    url: str
    urls: list[str]
    volume: float | SWMLVar


class PromptConfig(TypedDict, total=False):
    """Play a prompt and wait for input.

    The input can be received either as digits from the keypad, or from speech, or both
    depending on what parameters are set. By default, only digit input is enabled. To
    enable speech input, set at least one speech parameter. To enable both digit and
    speech input, set at least one parameter for each.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        digit_timeout: Time in seconds to wait for next digit. Default is `5.0` seconds.
        initial_timeout: Time in seconds to wait for start of input. Default is `5.0`
            seconds.
        max_digits: Number of digits to collect. Default is `1`.
        play: URL or array of URLs to play. Allowed URLs are:
            http:// or https:// - audio file to GET
            ring:[duration:]`<country code>` - ring tone to play. For example: ring:us
              to play single ring or ring:20.0:us to play ring for 20 seconds.
            say:`<text to speak>` - Sentence to say
            silence: `<duration>` - seconds of silence to play
        say_gender: The gender to use for the text to speech.
        say_language: The language to use for the text to speech.
        say_voice: The voice to use for the text to speech.
        speech_end_timeout: Time in seconds to wait for end of speech utterance.
        speech_engine: The engine that is selected for speech recognition. The engine
            must support the specified language. [Deepgram|Google| etc...] Default is
            not set (SignalWire picks the engine).
        speech_hints: Expected words or phrases to help the speech recognition.
        speech_language: Language to detect speech in.
        speech_timeout: Max time in seconds to wait for speech result.
        status_url: http or https URL to deliver prompt status events
        terminators: Digits that terminate digit collection. Default is not set.
        volume: Volume level for the audio file. Default is `0`. Valid range is -40 to
            40.
    """

    digit_timeout: float | SWMLVar
    initial_timeout: float | SWMLVar
    max_digits: int | SWMLVar
    play: RingbackConfig | list[str] | str
    say_gender: Literal["male", "female"] | SWMLVar
    say_language: str | SWMLVar
    say_voice: str | SWMLVar
    speech_end_timeout: float | SWMLVar
    speech_engine: Literal["Google", "Google.V2", "Deepgram"] | SWMLVar
    speech_hints: list[str]
    speech_language: str | SWMLVar
    speech_timeout: float | SWMLVar
    status_url: str | SWMLVar
    terminators: str | SWMLVar
    url: str
    volume: float | SWMLVar


class ReceiveFaxConfig(TypedDict, total=False):
    """Receive a fax being delivered to this call.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        status_url: http or https URL to deliver receive_fax status events
    """

    status_url: str | SWMLVar


class RecordConfig(TypedDict, total=False):
    r"""Record the call audio in the foreground, pausing further SWML execution until recording ends.

    Use this, for example, to record voicemails. To record calls in the background in a
    non-blocking fashion, use the record_call method.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        format: The format to record in. Can be `wav`, `mp3`, or `mp4`. Default is
            `"wav"`.
        beep: Play a beep before recording. Default is `false`.
        direction: Direction of the audio to record: "speak" for what party says,
            "listen" for what party hears, "both" for what the party hears and says.
            Default is `"speak"`.
        end_silence_timeout: Time in seconds to wait in silence before ending the
            recording. Default is `5.0` seconds.
        initial_timeout: Time in seconds to wait for the start of speech. Default is
            `4.0` seconds.
        input_sensitivity: How sensitive the recording voice activity detector is to
            background noise. A larger value is more sensitive. Allowed values from 0.0
            to 100.0. Default is `44.0`.
        max_length: Maximum length of the recording in seconds.
        status_url: URL to send recording status events to.
        stereo: If true, record in stereo. Default is `false`.
        terminators: String of digits that will stop the recording when pressed. Default
            is `\"#\"`.
    """

    format: Literal["wav", "mp3", "mp4"] | SWMLVar
    beep: bool | SWMLVar
    direction: Literal["listen", "speak", "both"] | SWMLVar
    end_silence_timeout: float | SWMLVar
    initial_timeout: float | SWMLVar
    input_sensitivity: float | SWMLVar
    max_length: int | SWMLVar
    status_url: str | SWMLVar
    stereo: bool | SWMLVar
    terminators: str | SWMLVar


class RecordCallConfig(TypedDict, total=False):
    r"""Record call in the background.

    Unlike the record method, the record_call method will start the recording and
    continue executing the SWML script while allowing the recording to happen in the
    background. To stop call recordings started with record_call, use the
    stop_record_call method.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        format: The format to record in. It can be `wav`, `mp3`, or `mp4`. Default is
            `"wav"`.
        beep: Play a beep before recording. Default is `false`.
        control_id: Identifier for this recording, to use with `stop_record_call`.
        direction: Direction of the audio to record: "speak" for what party says,
            "listen" for what party hears, "both" for what the party hears and says.
            Default is `"both"`.
        end_silence_timeout: Time in seconds to wait in silence before ending the
            recording. Must be at least `1`; `0` and fractional values below `1` are
            rejected.
        initial_timeout: Time in seconds to wait for the start of speech. Must be at
            least `1`; `0` and fractional values below `1` are rejected.
        input_sensitivity: How sensitive the recording voice activity detector is to
            background noise. A larger value is more sensitive. Allowed values from 0.0
            to 100.0. Default is `44.0`.
        max_length: Maximum length of the recording in seconds.
        status_url: http or https URL to deliver record_call status events
        stereo: If `true`, record in stereo. Default is `false`.
        terminators: String of digits that will stop the recording when pressed. Default
            is `\"\"` (empty).
    """

    format: Literal["wav", "mp3", "mp4"] | SWMLVar
    beep: bool | SWMLVar
    control_id: str | SWMLVar
    direction: Literal["listen", "speak", "both"] | SWMLVar
    end_silence_timeout: float | SWMLVar
    initial_timeout: float | SWMLVar
    input_sensitivity: float | SWMLVar
    max_length: int | SWMLVar
    status_url: str | SWMLVar
    stereo: bool | SWMLVar
    terminators: str | SWMLVar


class RequestConfig(TypedDict, total=False):
    """Send a GET, POST, PUT, or DELETE request to a remote URL.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        body: Request body. Objects are JSON-encoded automatically.
        connect_timeout: Maximum time in seconds to wait for a connection. Defaults to
            `5` when the key is absent, and is clamped to a maximum of `30`. Fractional
            input is truncated to an integer.
        headers: HTTP headers to include with the request, as a map of header name to
            value. Each value must be a string.
        method: The HTTP method to be used for the request. Can be `GET`, `POST`, `PUT`,
            or `DELETE`.
        save_variables: If `true`, parse the JSON response into `request_response.*`
            variables.
        timeout: Timeout in seconds. Defaults to `5` when the key is absent, and is
            clamped to a maximum of `30`. Fractional input is truncated to an integer.
        url: Endpoint to call. Must be a publicly reachable URL.
    """

    body: dict[str, Any] | list[Any] | str | float | bool
    connect_timeout: int | SWMLVar
    headers: dict[str, Any]
    method: (
        Literal["get", "GET", "put", "PUT", "POST", "post", "DELETE", "delete"]
        | SWMLVar
    )
    save_variables: bool | SWMLVar
    timeout: int | SWMLVar
    url: str | SWMLVar


class SipReferConfig(TypedDict, total=False):
    """Send SIP REFER to a SIP call.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        password: Password to use for SIP authentication.
        status_url: The HTTP or HTTPS URL to send status callback events to.
        to_uri: The SIP URI to send the REFER to.
        username: Username to use for SIP authentication.
    """

    password: str | SWMLVar
    status_url: str | SWMLVar
    to: str | SWMLVar
    to_uri: str | SWMLVar
    username: str | SWMLVar


class SendDigitsConfig(TypedDict, total=False):
    """Send digit presses as DTMF tones.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        digits: The digits to send. Valid values are 0123456789*#ABCDWw. Character W is
            a 1 second delay, and w is a 500ms delay.
    """

    digits: str | SWMLVar


class SendFaxConfig(TypedDict, total=False):
    """Send a fax.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        document: URL to the PDF document to fax.
        header_info: Header text to include on the fax.
        identity: Station identity to report. Default is the calling party's caller ID
            number.
        status_url: http or https URL to deliver send_fax status events
    """

    document: str | SWMLVar
    header_info: str | SWMLVar
    identity: str | SWMLVar
    status_url: str | SWMLVar


class SendSmsConfig(TypedDict, total=False):
    """Send an outbound SMS or MMS message to a PSTN phone number.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        body: Optional if `media` is present. The body of the SMS message.
        from_number: Phone number the SMS message will be sent from in E.164 format.
        media: Required if `body` is not present. Array of media URLs to include in the
            message.
        region: Region of the world to originate the message from. Chosen based on
            account preferences or device location if not specified.
        status_callback: URL to receive delivery status callbacks for the outbound
            message (e.g., `queued`, `sent`, `delivered`, `failed`). Not set if not
            specified. The callback uses the [message status callback
            payload](https://signalwire.com/docs/apis/rest/messages/webhooks/message-status-callback).
        tags: Array of tags to associate with the message to facilitate log searches.
        to_number: Phone number to send SMS message to in E.164 format.
    """

    body: str | SWMLVar
    from_number: str | SWMLVar
    media: list[str]
    region: str | SWMLVar
    status_callback: str | SWMLVar
    tags: list[str]
    to_number: str | SWMLVar


class SetCapabilitiesConfig(TypedDict, total=False):
    """Override subscriber capabilities.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    capabilities: list[str | SWMLVar] | SWMLVar


class SetMetaConfig(TypedDict, total=False):
    """Add customer metadata to call and conference events.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    private: dict[str, Any] | SWMLVar
    public: dict[str, Any] | SWMLVar


class SleepConfig(TypedDict, total=False):
    """Pause execution for a specified duration.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        duration: The amount of time to sleep in milliseconds. Must be a positive
            integer. Can also be set to `-1` for the sleep to never end.
    """

    duration: int | SWMLVar


class StopRecordCallConfig(TypedDict, total=False):
    """Stop an active background recording.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        control_id: Identifier for the recording to stop. If not set, the last recording
            started will be stopped.
    """

    control_id: str | SWMLVar


class StopStreamConfig(TypedDict, total=False):
    """Stop streaming call audio.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        control_id: ID of the stream to stop. If not set, it will stop the most recent
            stream started.
    """

    control_id: Any | SWMLVar


class StopTapConfig(TypedDict, total=False):
    """Stop an active tap stream.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        control_id: ID of the tap to stop. If not set, it will shut off the most recent
            tap session.
    """

    control_id: Any | SWMLVar


class StreamConfig(TypedDict, total=False):
    """Stream call audio to a WebSocket endpoint.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        authorization_bearer_token: Bearer token sent as an `Authorization` header
            during the WebSocket handshake.
        codec: Codec to use for the streamed audio. Freeform and endpoint-specific.
            Common values include `PCMU`, `PCMA`, and `OPUS`.
        control_id: Identifier for this stream to use with `stop_stream`. If not set,
            one is generated and stored in the `stream_control_id` variable.
        custom_parameters: Custom key-value pairs sent to the WebSocket endpoint in the
            start message.
        name: Friendly name for the stream.
        status_url: HTTP or HTTPS URL to deliver stream status events.
        status_url_method: HTTP method used to deliver stream status events to
            `status_url`. Possible Values: [`GET`, `POST`]. Default is `"POST"`.
        track: Audio track to stream:
            `inbound_track` for what the caller says,
            `outbound_track` for what the caller hears,
            `both_tracks` for both.
            Default is `"inbound_track"`.
        url: Secure WebSocket URI (wss://) to stream the call audio to.
    """

    authorization_bearer_token: str | SWMLVar
    codec: str | SWMLVar
    control_id: Any | SWMLVar
    custom_parameters: dict[str, Any]
    name: str | SWMLVar
    status_url: str | SWMLVar
    status_url_method: Literal["GET", "POST"] | SWMLVar
    track: Literal["inbound_track", "outbound_track", "both_tracks"] | SWMLVar
    url: str | SWMLVar


class SwitchConfig(TypedDict, total=False):
    """Execute different instructions based on a variable's value.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        default: Array of SWML methods to execute if no `case` matches. If omitted and
            no case matches, execution stops with an error.
        case: Map of values to arrays of SWML methods to execute. The key is the value
            to compare against `variable` (after applying `transform`); the value is the
            array of methods to run on match.
        variable: Variable path to match. Specified without the `%{}` wrapper (e.g.
            `message.body`).
    """

    default: list[SWMLMethod] | SwitchDefault
    case: dict[str, list[SWMLMethod] | SwitchCaseValue]
    variable: str | SWMLVar


class SwitchDefault(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    code: dict[str, Any]
    meta: Any


class SwitchCaseValue(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    code: dict[str, Any]
    meta: Any


class TapConfig(TypedDict, total=False):
    """Start background call tap.

    Media is streamed over Websocket or RTP to customer controlled URI.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        codec: Codec to use for the tap media stream. Possible Values: [`PCMU`, `PCMA`]
            Default is `"PCMU"`.
        control_id: Identifier for this tap to use with `stop_tap`.
        direction: Direction of the audio to tap:
            `speak` for what party says,
            `listen` for what party hears,
            `both` for what party hears and says.
            Default is `"speak"`.
        rtp_ptime: If `uri` is a `rtp://` this will set the packetization time of the
            media in milliseconds. Default is `20` milliseconds.
        status_url: http or https URL to deliver tap status events
        uri: Destination of the tap media stream: rtp://IP:port, ws://example.com, or
            wss://example.com.
    """

    codec: Literal["PCMA", "PCMU", "pcma", "pcmu"] | SWMLVar
    control_id: Any | SWMLVar
    direction: Literal["listen", "speak", "both"] | SWMLVar
    rtp_ptime: int | SWMLVar
    status_url: str | SWMLVar
    uri: str | SWMLVar


class TranscribeConfig(TypedDict, total=False):
    """Start transcription on the call.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        status_url: An HTTP or HTTPS URL that receives the status callback when the
            transcription finishes
    """

    status_url: str | SWMLVar


class TransferConfig(TypedDict, total=False):
    """Transfer the execution of the script to a different SWML section, URL, or Relay application.

    Once the transfer is complete, the script will continue executing SWML from the new
    location.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).

    Attributes:
        dest: URL (`http` or `https`) to fetch the new SWML document from.
            Authentication can be embedded in the URL as `username:password@url`.
        meta: User data, ignored by SignalWire. Accepts an object mapping variable names
            to values. Default is not set.
        params: Parameters to include in the request body of the fetch. Available as
            `params.*` in the transferred document.
    """

    dest: str | SWMLVar
    meta: dict[str, Any]
    params: dict[str, Any] | SWMLVar


class UserEventConfig(TypedDict, total=False):
    """Allows the user to set and send events to the connected client on the call.

    This is useful for triggering actions on the client side. Commonly used with the
    [browser-sdk](https://signalwire.com/docs/sdks/reference/browser-sdk/SignalWire%20Client/).
    The event object can be any valid JSON object. Any key-value pair in the object is
    sent to the client as an event type called `user_event`. Without `event`, the
    operation has no effect: it is accepted and ignored, not rejected.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    event: dict[str, Any] | SWMLVar


class _AiConfigKwargs(TypedDict, total=False):
    """The ``AiConfig`` keys the hand-written ``ai`` verb method takes as
    ``**kwargs``: every key except the ones it names as parameters
    (post_prompt, post_prompt_url). Not validated at runtime.
    """

    SWAIG: list[AiSWAIGItem] | AiSWAIG
    agent: str | SWMLVar
    engine: str | SWMLVar
    global_data: dict[str, Any]
    hints: list[AiHintsItem | str]
    languages: list[AiLanguagesItem]
    multilingual: AiMultilingual
    params: AiParams
    post_prompt_auth_password: str | SWMLVar
    post_prompt_auth_user: str | SWMLVar
    prompt: AiPrompt
    pronounce: list[AiPronounceItem]
    voice: str | SWMLVar


class _SwmlVerbs:
    """The SWML verb methods SwmlBuilder installs at runtime (static view)."""

    def ai_sidecar(self: _Self, config: AiSidecarConfig | None = None) -> _Self:
        """Add the ``ai_sidecar`` verb.

        Args:
            config: The ``ai_sidecar`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def amazon_bedrock(self: _Self, config: AmazonBedrockConfig | None = None) -> _Self:
        """Add the ``amazon_bedrock`` verb.

        Args:
            config: The ``amazon_bedrock`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def bind_digit(self: _Self, config: BindDigitConfig | None = None) -> _Self:
        """Bind DTMF digit actions (api_state: experimental).

        Args:
            config: The ``bind_digit`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def clear_digit_bindings(
        self: _Self, config: ClearDigitBindingsConfig | None = None
    ) -> _Self:
        """Clear all digit bindings (api_state: experimental).

        Args:
            config: The ``clear_digit_bindings`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def cond(self: _Self, config: list[CondItem] | None = None) -> _Self:
        """Add the ``cond`` verb.

        Args:
            config: The ``cond`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def connect(self: _Self, config: ConnectConfig | None = None) -> _Self:
        """Dial a SIP URI or phone number.

        Args:
            config: The ``connect`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def denoise(
        self: _Self, config: dict[str, Any] | list[Any] | float | str | None = None
    ) -> _Self:
        """Add the ``denoise`` verb (api_state: experimental).

        Args:
            config: The ``denoise`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def detect_machine(self: _Self, config: DetectMachineConfig | None = None) -> _Self:
        """Add the ``detect_machine`` verb.

        Args:
            config: The ``detect_machine`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def echo(self: _Self, config: EchoConfig | None = None) -> _Self:
        """Add the ``echo`` verb.

        Args:
            config: The ``echo`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def enter_queue(self: _Self, config: EnterQueueConfig | None = None) -> _Self:
        """Add the ``enter_queue`` verb.

        Args:
            config: The ``enter_queue`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def execute(self: _Self, config: ExecuteConfig | None = None) -> _Self:
        """Add the ``execute`` verb.

        Args:
            config: The ``execute`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def execute_rpc(self: _Self, config: ExecuteRpcConfig | None = None) -> _Self:
        """Add the ``execute_rpc`` verb (api_state: experimental).

        Args:
            config: The ``execute_rpc`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def goto(self: _Self, config: GotoConfig | None = None) -> _Self:
        """Add the ``goto`` verb.

        Args:
            config: The ``goto`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def join_conference(
        self: _Self, config: JoinConferenceConfig | None = None
    ) -> _Self:
        """Add the ``join_conference`` verb.

        Args:
            config: The ``join_conference`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def join_room(self: _Self, config: JoinRoomConfig | None = None) -> _Self:
        """Add the ``join_room`` verb.

        Args:
            config: The ``join_room`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def label(self: _Self, config: LabelConfig | None = None) -> _Self:
        """Add the ``label`` verb.

        Args:
            config: The ``label`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def live_transcribe(
        self: _Self, config: LiveTranscribeConfig | None = None
    ) -> _Self:
        """Add the ``live_transcribe`` verb.

        Args:
            config: The ``live_transcribe`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def live_translate(self: _Self, config: LiveTranslateConfig | None = None) -> _Self:
        """Add the ``live_translate`` verb.

        Args:
            config: The ``live_translate`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def pay(self: _Self, config: PayConfig | None = None) -> _Self:
        """Add the ``pay`` verb.

        Args:
            config: The ``pay`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def prompt(self: _Self, config: PromptConfig | None = None) -> _Self:
        """Add the ``prompt`` verb.

        Args:
            config: The ``prompt`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def receive_fax(self: _Self, config: ReceiveFaxConfig | None = None) -> _Self:
        """Add the ``receive_fax`` verb.

        Args:
            config: The ``receive_fax`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def record(self: _Self, config: RecordConfig | None = None) -> _Self:
        """Add the ``record`` verb.

        Args:
            config: The ``record`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def record_call(self: _Self, config: RecordCallConfig | None = None) -> _Self:
        """Add the ``record_call`` verb.

        Args:
            config: The ``record_call`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def request(self: _Self, config: RequestConfig | None = None) -> _Self:
        """Add the ``request`` verb.

        Args:
            config: The ``request`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def return_(
        self: _Self,
        config: dict[str, Any] | list[Any] | bool | float | str | None = None,
    ) -> _Self:
        """Add the ``return`` verb.

        Args:
            config: The ``return`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def ring(
        self: _Self, config: dict[str, Any] | list[Any] | float | str | None = None
    ) -> _Self:
        """Add the ``ring`` verb.

        Args:
            config: The ``ring`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def sip_refer(self: _Self, config: SipReferConfig | None = None) -> _Self:
        """Add the ``sip_refer`` verb.

        Args:
            config: The ``sip_refer`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def send_digits(self: _Self, config: SendDigitsConfig | None = None) -> _Self:
        """Add the ``send_digits`` verb.

        Args:
            config: The ``send_digits`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def send_fax(self: _Self, config: SendFaxConfig | None = None) -> _Self:
        """Add the ``send_fax`` verb.

        Args:
            config: The ``send_fax`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def send_sms(self: _Self, config: SendSmsConfig | None = None) -> _Self:
        """Send an outbound SMS or MMS message to a PSTN phone number.

        Args:
            config: The ``send_sms`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def set(self: _Self, config: Mapping[str, Any] | None = None) -> _Self:
        """Set script variables to the specified values.

        Accepts an object mapping variable names to values. Variables set using set can
        be removed using unset.

        Args:
            config: The ``set`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def set_capabilities(
        self: _Self, config: SetCapabilitiesConfig | None = None
    ) -> _Self:
        """Add the ``set_capabilities`` verb (api_state: experimental).

        Args:
            config: The ``set_capabilities`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def set_meta(self: _Self, config: SetMetaConfig | None = None) -> _Self:
        """Add the ``set_meta`` verb (api_state: experimental).

        Args:
            config: The ``set_meta`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def sleep(self: _Self, config: SleepConfig | None = None) -> _Self:
        """Add the ``sleep`` verb.

        Args:
            config: The ``sleep`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def stop_denoise(
        self: _Self, config: dict[str, Any] | list[Any] | float | str | None = None
    ) -> _Self:
        """Add the ``stop_denoise`` verb (api_state: experimental).

        Args:
            config: The ``stop_denoise`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def stop_record_call(
        self: _Self, config: StopRecordCallConfig | None = None
    ) -> _Self:
        """Add the ``stop_record_call`` verb.

        Args:
            config: The ``stop_record_call`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def stop_stream(self: _Self, config: StopStreamConfig | None = None) -> _Self:
        """Add the ``stop_stream`` verb.

        Args:
            config: The ``stop_stream`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def stop_tap(self: _Self, config: StopTapConfig | None = None) -> _Self:
        """Add the ``stop_tap`` verb.

        Args:
            config: The ``stop_tap`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def stream(self: _Self, config: StreamConfig | None = None) -> _Self:
        """Add the ``stream`` verb.

        Args:
            config: The ``stream`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def switch(self: _Self, config: SwitchConfig | None = None) -> _Self:
        """Add the ``switch`` verb.

        Args:
            config: The ``switch`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def tap(self: _Self, config: TapConfig | None = None) -> _Self:
        """Add the ``tap`` verb.

        Args:
            config: The ``tap`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def transcribe(self: _Self, config: TranscribeConfig | None = None) -> _Self:
        """Add the ``transcribe`` verb.

        Args:
            config: The ``transcribe`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def transcribe_stop(
        self: _Self, config: dict[str, Any] | list[Any] | float | str | None = None
    ) -> _Self:
        """Add the ``transcribe_stop`` verb.

        Args:
            config: The ``transcribe_stop`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def transfer(self: _Self, config: TransferConfig | None = None) -> _Self:
        """Add the ``transfer`` verb.

        Args:
            config: The ``transfer`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def unset(self: _Self, config: list[str] | str | None = None) -> _Self:
        """Add the ``unset`` verb.

        Args:
            config: The ``unset`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime

    def user_event(self: _Self, config: UserEventConfig | None = None) -> _Self:
        """Add the ``user_event`` verb (api_state: experimental).

        Args:
            config: The ``user_event`` verb configuration.

        Returns:
            The builder, for chaining.

        Raises:
            NotImplementedError: Always: this is the static declaration; ``SwmlBuilder``
                installs the runtime implementation.
        """
        raise NotImplementedError  # installed dynamically at runtime


class _AiParamsSetters:
    """Static view of the hand-written ``set_param(key, value)``: one overload per
    ``AiParams`` key, typing ``value`` by ``key``. A static signature holder;
    the port's own method is what runs.
    """

    @overload
    def set_param(
        self, key: Literal["acknowledge_interruptions"], value: int | str | bool
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["acoustic_eot_gate_prob"], value: float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["acoustic_eot_trust_prob"], value: float | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["ai_model"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["ai_name"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["ai_volume"], value: int | str) -> Any: ...
    @overload
    def set_param(self, key: Literal["app_name"], value: str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["asr_diarize"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["asr_params"], value: dict[str, Any]) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["asr_smart_format"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["asr_speaker_affinity"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["attention_escalate_prompt"], value: str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["attention_timeout"], value: int | str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["attention_timeout_prompt"], value: str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["auth_token"], value: str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["auto_correct"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["azure_stream_first"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["azure_tts_key"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["background_file"], value: str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["background_file_loops"], value: int | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["background_file_volume"], value: int | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["barge_functions"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["barge_match_string"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["barge_min_words"], value: int | str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["bill_all_tts"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["cache"], value: bool | float | str) -> Any: ...
    @overload
    def set_param(self, key: Literal["call_uuid"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["cartesia_key"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["cartesia_model"], value: str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["cartesia_stream_first"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["confidence"], value: float | str) -> Any: ...
    @overload
    def set_param(self, key: Literal["conscience"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["conversation_id"], value: str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["conversation_sliding_window"], value: int | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["convo"], value: list[AiParamsConvoItem]
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["debug_webhook_level"], value: int | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["debug_webhook_url"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["deepgram_key_override"], value: str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["deepgram_stream_first"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["deepgram_tts_key"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["deepgram_url_override"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["developer_prompt"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["digit_terminators"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["digit_timeout"], value: int | str) -> Any: ...
    @overload
    def set_param(self, key: Literal["direction"], value: str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["double_turn_filler_every_n"], value: float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["double_turn_filler_min_ms"], value: float | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["double_turn_model"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["double_turn_prompt"], value: str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["double_turn_wait_ms"], value: float | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["double_turns"], value: bool | str) -> Any: ...
    @overload
    def set_param(self, key: Literal["eleven_labs_key"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["eleven_labs_model"], value: str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["eleven_labs_similarity"], value: float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["eleven_labs_stability"], value: float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["eleven_labs_stream_first"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["enable_barge"], value: str | bool) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["enable_inner_dialog"], value: bool | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["enable_pause"], value: bool | str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["enable_text_normalization"], value: str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["enable_thinking"], value: bool | str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["enable_turn_detection"], value: bool | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["enable_vision"], value: bool | str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["end_of_speech_timeout"], value: int | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["energy_level"], value: float | str) -> Any: ...
    @overload
    def set_param(self, key: Literal["escalate_after_ms"], value: int | str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["escalate_after_turns"], value: int | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["event_webhook_url"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["ext"], value: str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["first_word_timeout"], value: int | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["fish_key"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["fish_model"], value: str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["function_filler_sequence_gap_ms"], value: float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["function_wait_for_talking"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["functions_on_no_response"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["grok_key"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["groq_tts_key"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["hard_stop_prompt"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["hard_stop_time"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["hold_music"], value: str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["hold_on_process"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["inactivity_timeout"], value: int | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["initial_sleep_ms"], value: int | str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["inner_dialog"], value: AiParamsInnerDialog
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["inner_dialog_model"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["inner_dialog_prompt"], value: str) -> Any: ...
    @overload
    def set_param(
        self,
        key: Literal["inner_dialog_scorecard"],
        value: bool | AiParamsInnerDialogScorecard,
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["input_poll_freq"], value: int | str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["interrupt_on_noise"], value: int | str | bool
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["interrupt_prompt"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["inworld_apikey"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["inworld_key"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["inworld_model"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["language"], value: str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["languages_enabled"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["lipsync_debug"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["llm_diarize_aware"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["local_tz"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["max_emotion"], value: int | str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["max_response_tokens"], value: float | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["min_utterance_ms"], value: int | str) -> Any: ...
    @overload
    def set_param(self, key: Literal["minimax_key"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["minimax_model"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["mistral_key"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["mistral_model"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["model"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["openai_asr_engine"], value: str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["openai_azure"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["openai_gcloud_version"], value: str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["openai_stream_first"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["openai_tts_key"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["openai_tts_url"], value: str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["outbound_attention_timeout"], value: int | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["pcm_channels"], value: int | str) -> Any: ...
    @overload
    def set_param(self, key: Literal["pcm_rate"], value: int | str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["persist_global_data"], value: bool | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["pom_format"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["provider"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["pvt_params"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["realtime"], value: AiParamsRealtime) -> Any: ...
    @overload
    def set_param(self, key: Literal["redact_prompt"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["rime_apikey"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["rime_key"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["rime_model"], value: str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["rime_stream_first"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["sample_rate"], value: int | str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["save_conversation"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["send_single_llm_response"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["similarity"], value: float | str) -> Any: ...
    @overload
    def set_param(self, key: Literal["smallest_key"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["smallest_model"], value: str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["speak_when_spoken_to"], value: bool | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["speaker"], value: str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["speech_event_timeout"], value: int | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["speech_gen_quick_stops"], value: int | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["speech_timeout"], value: int | str) -> Any: ...
    @overload
    def set_param(self, key: Literal["speechify_key"], value: str) -> Any: ...
    @overload
    def set_param(
        self,
        key: Literal["speechify_loudness_normalization"],
        value: bool | float | str,
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["speechify_model"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["speechify_output_format"], value: str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["speechify_stream_first"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["speechify_text_normalization"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["speed"], value: float | str) -> Any: ...
    @overload
    def set_param(self, key: Literal["stability"], value: float | str) -> Any: ...
    @overload
    def set_param(self, key: Literal["start_paused"], value: bool | str) -> Any: ...
    @overload
    def set_param(self, key: Literal["static_greeting"], value: str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["static_greeting_no_barge"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["stream_first"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["streaming"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["strict_mode"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["summary_mode"], value: str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["swaig_allow_settings"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["swaig_allow_swml"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["swaig_post_conversation"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["swaig_post_swml_vars"], value: list[str] | bool | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["swaig_set_global_data"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["target_first_segment_ms"], value: int | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["text_normalization_far_dir"], value: str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["thinking_model"], value: str) -> Any: ...
    @overload
    def set_param(
        self,
        key: Literal["tool_result_distill"],
        value: bool | AiParamsToolResultDistill,
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["transfer_summary"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["transparent_barge"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["transparent_barge_max_time"], value: int | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["tts_number_format"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["turn_detection"], value: bool | str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["turn_detection_min_length"], value: int | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["turn_detection_timeout"], value: int | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["turn_filler_every_n"], value: float | str
    ) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["turn_filler_min_ms"], value: float | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["turn_filler_sources"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["url"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["utility_model"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["vad_config"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["video_fps"], value: int | str) -> Any: ...
    @overload
    def set_param(self, key: Literal["video_idle_file"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["video_listening_file"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["video_scale"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["video_talking_file"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["vision_model"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["voice_name"], value: str) -> Any: ...
    @overload
    def set_param(self, key: Literal["vol"], value: int | str) -> Any: ...
    @overload
    def set_param(
        self, key: Literal["wait_for_user"], value: bool | float | str
    ) -> Any: ...
    @overload
    def set_param(self, key: Literal["wake_prefix"], value: str) -> Any: ...
    @overload
    def set_param(self, key: str, value: Any) -> Any: ...
    def set_param(self, key: str, value: Any) -> Any:
        raise NotImplementedError  # signature only; never called


# Deprecated aliases: names this module exported before its types were re-derived
# (signalwire-python 3.x at f870cc15). Kept so existing imports keep working; use the
# new name. Names with no single replacement are listed in CHANGELOG.md instead.
# deprecated: use AiConfig
AIObject = AiConfig
# deprecated: use AiParams
AIParams = AiParams
# deprecated: use AiPostPrompt
AIPostPrompt = AiPostPrompt
# deprecated: use AiPrompt
AIPrompt = AiPrompt
# deprecated: use AmazonBedrockConfig
AmazonBedrockObject = AmazonBedrockConfig
# deprecated: use AmazonBedrockParams
BedrockParams = AmazonBedrockParams
# deprecated: use AmazonBedrockPostPrompt
BedrockPostPrompt = AmazonBedrockPostPrompt
# deprecated: use AmazonBedrockPrompt
BedrockPrompt = AmazonBedrockPrompt
# deprecated: use AmazonBedrockSWAIG
BedrockSWAIG = AmazonBedrockSWAIG
# deprecated: use AmazonBedrockSWAIGFunctionsItem
BedrockSWAIGFunction = AmazonBedrockSWAIGFunctionsItem
# deprecated: use CondItem
CondParams = CondItem
# deprecated: use AiParamsConvoItem
ConversationMessage = AiParamsConvoItem
# deprecated: use EnterQueueConfig
EnterQueueObject = EnterQueueConfig
# deprecated: use ExecuteResult
ExecuteSwitch = ExecuteResult
# deprecated: use AiHintsItem
Hint = AiHintsItem
# deprecated: use JoinConferenceConfig
JoinConferenceObject = JoinConferenceConfig
# deprecated: use AiLanguagesItem
Languages = AiLanguagesItem
# deprecated: use CallPayParameters
PayParameters = CallPayParameters
# deprecated: use CallPayPrompts
PayPrompts = CallPayPrompts
# deprecated: use AiPronounceItem
Pronounce = AiPronounceItem
# deprecated: use AiSWAIGIncludesItem
SWAIGIncludes = AiSWAIGIncludesItem
# deprecated: use AiSWAIGInternalFillers
SWAIGInternalFiller = AiSWAIGInternalFillers
# deprecated: use LiveTranscribeAction
TranscribeAction = LiveTranscribeAction
# deprecated: use LiveTranslateAction
TranslateAction = LiveTranslateAction
