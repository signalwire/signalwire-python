# AUTO-GENERATED from porting-sdk/swaig-specs/post-prompt.yaml — DO NOT EDIT.
# (regenerate via
#  python3 porting-sdk/scripts/generate_python_rest_types.py)
"""TypedDicts for the SWAIG post-prompt callback payload.

The call summary and enriched call log an agent's post-prompt handler receives.
Static-only: a plain ``dict`` at runtime; conditional fields are optional and extra keys
are tolerated.
"""

from __future__ import annotations
from typing import Any, Literal, TypeAlias, TypedDict
from typing import TYPE_CHECKING

# Types owned by sibling swaig specs, imported so the cross-file
# $ref fields below resolve to the real type rather than a dict.
if TYPE_CHECKING:
    from signalwire.core.swaig_actions_generated import SwaigResponse as SwaigResponse
    from signalwire.core.swaig_request_generated import SwaigRequest as SwaigRequest


class PostPrompt(TypedDict, total=False):
    """The post-prompt callback payload.

    No `version` field. Open shape: conditional fields appear only when their
    precondition holds.

    Open shape: extra server keys are permitted and partial payloads are valid; not
    validated at runtime (a TypedDict is a plain ``dict``).
    """

    content_type: Literal["text/json"]
    content_disposition: Literal["agent.summary"]
    conversation_type: Literal["voice"]
    action: Literal["post_conversation"]
    project_id: str
    space_id: str
    call_id: str
    app_name: str
    ai_session_id: str
    ai_id_tag: str
    conversation_id: str
    call_ended_by: str
    caller_id_name: str
    caller_id_number: str
    conversation_summary: str
    hard_timeout: bool
    call_start_date: int
    call_answer_date: int
    call_end_date: int
    ai_start_date: int
    ai_end_date: int
    post_prompt_data: PostPromptData
    global_data: dict[str, Any]
    SWMLVars: dict[str, Any]
    SWMLCall: dict[str, Any]
    call_log: list[PostPromptCallLogEntry]
    raw_call_log: list[PostPromptCallLogEntry]
    call_timeline: list[dict[str, Any]]
    previous_contexts: list[list[dict[str, Any]]]
    times: list[PostPromptTimesEntry]
    swaig_log: list[PostPromptSwaigLogEntry]
    total_minutes: float
    total_input_tokens: float
    total_output_tokens: float
    total_wire_input_tokens: float
    total_wire_input_tokens_per_minute: float
    total_wire_output_tokens: float
    total_wire_output_tokens_per_minute: float
    total_tts_chars: float
    total_tts_chars_per_min: float
    total_asr_minutes: float
    total_asr_cost_factor: float


class PostPromptData(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime.

    Attributes:
        parsed: JSON values scraped from the LLM's post-prompt completion (always an
            array, possibly empty). Each element is an object or an array -- never a
            scalar.
        raw: the LLM's post-prompt completion, verbatim.
        substituted: the LLM's post-prompt completion with the extracted JSON removed.
            Absent when the last extraction left no leading text.
    """

    parsed: list[dict[str, Any] | list[Any]]
    raw: str
    substituted: str


PostPromptCallLogEntry: TypeAlias = "PostPromptUserEntry | PostPromptAssistantEntry | PostPromptThinkingEntry | PostPromptToolEntry | PostPromptSystemLogEntry | PostPromptSystemEntry"


class PostPromptUserEntry(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    role: str
    content: str
    timestamp: int
    confidence: float
    content_type: str
    speaker: str
    start_timestamp: int
    end_timestamp: int
    speaking_to_final_event: float
    speaking_to_turn_detection: float
    turn_detection_to_final_event: float
    barge_count: int
    merged: bool
    merge_count: int
    entity: PostPromptEntity
    eot: PostPromptEot
    timing: PostPromptTiming


class PostPromptAssistantEntry(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    role: str
    content: str
    timestamp: int
    tool_calls: list[dict[str, Any]]
    latency: float
    utterance_latency: float
    audio_latency: float
    acoustic_latency: float | None
    eos_to_push_latency: float | None
    dg_decision_latency: float | None
    poll: float | None
    speech_start_wall_us: int
    last_word_end_wall_us: int
    turn_decided_wall_us: int
    status_pushed_wall_us: int
    stamps_us: PostPromptStampsUs
    barged: bool
    barge_elapsed_ms: float
    text_heard_approx: str
    text_spoken_total: str


class PostPromptThinkingEntry(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    role: str
    content: str
    timestamp: int
    lang: str
    tokens: int


class PostPromptToolEntry(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    role: str
    tool_call_id: str
    content: str
    timestamp: int
    function_name: str
    latency: float
    utterance_latency: float
    function_latency: float
    audio_latency: float
    execution_latency: float
    deprecation_warning: str
    start_timestamp: int
    end_timestamp: int
    distilled: bool
    original_result: str


class PostPromptSystemLogEntry(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime.

    Attributes:
        action: closed set of 27 values, from two producers:
            `ai_conversation_system_log` (7); `tl_make_entry` (21). Derived from the
            call sites, not hand-listed.
        metadata: per-action detail. `tl_stamp_location` stamps
            `context`/`step`/`step_index` here; the remaining keys vary by `action` and
            are open. Entries from the second producer carry their detail as TOP-LEVEL
            keys instead and have no `metadata` object.
    """

    role: str
    content: str
    timestamp: int
    action: Literal[
        "attention_timeout",
        "attention_wait",
        "auto_correct",
        "change_step_failed",
        "check_for_input",
        "context_enter",
        "double_turn",
        "filler",
        "function_call",
        "function_error",
        "function_loop",
        "gather_answer",
        "gather_complete",
        "gather_question",
        "gather_reject",
        "gather_start",
        "hangup_hook",
        "hearing_hint",
        "inner_dialog",
        "manual_say",
        "reset",
        "session_end",
        "session_start",
        "startup_hook",
        "step_change",
        "summarize_start",
        "swaig_problem",
    ]
    lang: str
    tokens: int
    content_type: str
    metadata: dict[str, Any]


class PostPromptSystemEntry(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    role: str
    content: str
    timestamp: int


class PostPromptSwaigLogEntry(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime.

    Attributes:
        native: present and true for a NATIVE function, which has no SWAIG handle;
            absent otherwise
        active_count: the function's remaining activation count, or "endless". Written
            only for a non-native function, so it is absent whenever `native` is
            present.
        post_response: the SWAIG webhook's response body, as returned. Mutually
            exclusive with delayed_post_response.
        delayed_post_response: the SWAIG webhook's response body when it is held for
            post-processing instead of executed immediately. Mutually exclusive with
            post_response.
        mcp_response: Not parsed JSON.
        mcp_error: present and true when the MCP tool returned no result; absent
            otherwise
    """

    command_name: str
    command_arg: str
    epoch_time: int
    native: Literal[True]
    active_count: int | Literal["endless"]
    url: str
    post_data: SwaigRequest
    post_response: SwaigResponse
    delayed_post_response: SwaigResponse
    mcp_url: str
    mcp_tool: str
    mcp_response: str
    mcp_error: Literal[True]


class PostPromptTimesEntry(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    response: str
    response_word_count: int
    answer_time: float
    token_time: float
    tokens: int
    avg_tps: float
    tps: float


class PostPromptEntity(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    type: Literal[
        "phone",
        "email",
        "ssn",
        "card",
        "uuid",
        "url",
        "money",
        "time",
        "date",
        "ordinal",
    ]
    value: str
    valid: bool


class PostPromptEot(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    basis: Literal["entity_snap", "growth_stop", "ceiling", "natural"]
    confidence: float


class PostPromptTiming(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    hold_ms: float
    commit_latency_ms: float
    segments: int
    walkbacks: int


class PostPromptStampsUs(TypedDict, total=False):
    """Open shape: extra server keys permitted; not validated at runtime."""

    speech_start: int
    last_word_end: int
    turn_decided: int
    status_pushed: int
    request_detect: int
    first_token: int
    first_utterance: int
    first_audio: int
