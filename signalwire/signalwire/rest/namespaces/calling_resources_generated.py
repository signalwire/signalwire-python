# AUTO-GENERATED from porting-sdk/rest-apis/calling/openapi.yaml — DO NOT EDIT.
# Regenerate: python3 porting-sdk/scripts/generate_python_rest_types.py
"""Typed ``calling`` REST resources, generated from the OpenAPI spec.

One resource class per spec collection: closed, typed ``create`` / ``update``
parameters (the explicit spec fields) and typed sub-operation methods, plus an
``extras`` escape hatch and a ``**_reserved_kw`` tail for unknown or reserved-word
wire fields.
"""

from __future__ import annotations

import uuid as _uuid
from typing import TYPE_CHECKING, Any, Literal, cast
from collections.abc import Mapping

from .._base import BaseResource, _required_via_extras

if TYPE_CHECKING:
    from .._request_options import RequestOptions

    from .calling_types_generated import (
        CallResponse,
        RelayCallCollectDigitsInner,
        RelayCallCollectSpeechInner,
        RelayCallDetectInner,
        RelayCallPlayInner,
        RelayCallRecordAudio,
        RelayCallRecordInner,
        RelayCallReferDevice,
        RelayCallTapDevice,
        RelayIsReset,
        RelayTap,
        SWMLObject,
        uuid,
    )


class Calling(BaseResource):
    """Typed resource for ``/calls`` (generated).

    Bound to ``/api/calling/calls``; construct it as ``Calling(http)`` with the client's
    HTTP transport.
    """

    def __init__(self, http: Any) -> None:
        super().__init__(http, "/api/calling/calls")

    @_required_via_extras(from_="from")
    def dial(
        self,
        *,
        from_: str,
        to: str | None = None,
        caller_id: str | None = None,
        fallback_url: str | None = None,
        status_url: str | None = None,
        status_events: list[
            Literal["answered", "queued", "initiated", "ringing", "ending", "ended"]
        ]
        | None = None,
        url_method: str | None = None,
        codecs: list[str] | str | None = None,
        to_script: str | dict[str, Any] | None = None,
        timeout: int | None = None,
        max_price_per_minute: float | None = None,
        send_digits: str | None = None,
        region: str | list[str] | None = None,
        username: str | None = None,
        password: str | None = None,
        headers: list[dict[str, Any]] | None = None,
        custom_variables: dict[str, str] | None = None,
        url: str | None = None,
        swml: str | dict[str, Any] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``dial`` command.

        Args:
            from_: The address that initiated the call. Can be either a E.164 formatted
                number (`+xxxxxxxxxxx`), or a SIP endpoint (`sip:xxx@yyy.zzz`). Sent as
                the wire key ``from``.
            to: The address that received the call. Can be either a E.164 formatted
                number (`+xxxxxxxxxxx`), or a SIP endpoint (`sip:xxx@yyy.zzz`).
            caller_id: The number, in E.164 format, or identifier of the caller.
            fallback_url: The Fallback URL to handle the call. This parameter allows you
                to specify a backup webhook or different route in your code containing
                SWML instructions for handling the call.
            status_url: A URL that will recieve status updates of the current call. Any
                call events defined in `status_events` will be delivered to the defined
                URL.
            status_events: The call events that will be monitored and sent to the
                `status_url` when active.
            url_method: The HTTP method to use when requesting the URL.
            codecs: A list of codecs to use for the call. Can be an array of codec
                strings or a comma-separated string. Valid codecs are: `PCMU`, `PCMA`,
                `G722`, `G729`, `OPUS`, `VP8`, `H264`. For PSTN calls, `PCMA` and `PCMU`
                are recommended as many other codecs are not supported by PSTN gateways.
                If a SIP URI with included codecs is passed in the `to` field along with
                this parameter, the SIP URI codecs will be prioritized.
            to_script: SWML to run on the destination leg, instead of dialing `to`.
                Either an SWML document (object, or a JSON/YAML string) or an `http(s)`
                URL that returns SWML. When set, `to` may be omitted.
            timeout: Time, in seconds, to wait for the call to be answered.
            max_price_per_minute: The maximum price, in USD, per minute that the call
                may cost. The call is rejected if the route costs more.
            send_digits: DTMF digits to send once the call is answered (`0-9`, `A-D`,
                `*`, `#`, `w` for wait, `,` for pause), at most 98 characters.
            region: The region, or ordered list of regions, to originate the call from.
                Values must be regions available to the project; defaults to the
                project's region preference.
            username: SIP authentication username, used when the destination is a SIP
                endpoint.
            password: SIP authentication password, used when the destination is a SIP
                endpoint.
            headers: Custom SIP headers to send on the outbound leg (at most 20).
            custom_variables: Variables to set on the call, readable from SWML as
                `${envs.<name>}` (at most 20). Names must be valid SWML variable names
                and may not start with `signalwire_`, `sw_`, `rtc_` or `internal_`;
                values are non-empty strings of at most 1024 bytes.
            url: The URL to handle the call. This parameter allows you to specify a
                webhook or different route in your code containing SWML instructions for
                handling the call. Either `url` or `swml` must be included for a new
                call.
            swml: Inline SWML object containing SWML instructions for handling the call.
                Either `url` or `swml` must be included for a new call.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v
            for k, v in {
                "from": from_,
                "to": to,
                "caller_id": caller_id,
                "fallback_url": fallback_url,
                "status_url": status_url,
                "status_events": status_events,
                "url_method": url_method,
                "codecs": codecs,
                "to_script": to_script,
                "timeout": timeout,
                "max_price_per_minute": max_price_per_minute,
                "send_digits": send_digits,
                "region": region,
                "username": username,
                "password": password,
                "headers": headers,
                "custom_variables": custom_variables,
                "url": url,
                "swml": swml,
            }.items()
            if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {"command": "dial", "params": params}
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("id")
    def update(
        self,
        *,
        id: uuid,
        fallback_url: str | None = None,
        status: Literal["canceled", "completed"] | None = None,
        status_url: str | None = None,
        url: str | None = None,
        swml: str | dict[str, Any] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``update`` command.

        Args:
            id: The unique identifying ID of a existing call.
            fallback_url: The Fallback URL to handle the call. This parameter allows you
                to specify a backup webhook or different route in your code containing
                SWML instructions for handling the call.
            status: Either `canceled` (to cancel a not yet connected call) or
                `completed` (to end a call that is in progress).
            status_url: A URL to receive call status update callbacks.
            url: The URL to handle the call. This parameter allows you to specify a
                webhook or different route in your code containing SWML instructions for
                handling the call. Either `url` or `swml` must be included for a new
                call.
            swml: Inline SWML object containing SWML instructions for handling the call.
                Either `url` or `swml` must be included for a new call.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v
            for k, v in {
                "id": id,
                "fallback_url": fallback_url,
                "status": status,
                "status_url": status_url,
                "url": url,
                "swml": swml,
            }.items()
            if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {"command": "update", "params": params}
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def end(
        self,
        call_id: str,
        *,
        reason: Literal["hangup", "cancel", "busy", "noAnswer", "decline", "error"]
        | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.end`` command.

        Args:
            call_id: The unique identifying ID of a existing call.
            reason: Set the reason why the call was hung up.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v for k, v in {"reason": reason}.items() if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.end",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def ai_hold(
        self,
        call_id: str,
        *,
        prompt: str | None = None,
        timeout: str | float | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.ai_hold`` command.

        Args:
            call_id: The unique identifying ID of a existing call.
            prompt: A system message added to the AI conversation before placing the
                caller on hold. The AI will speak this message to the caller before hold
                music begins.
            timeout: The duration to hold the caller in seconds.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v
            for k, v in {"prompt": prompt, "timeout": timeout}.items()
            if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.ai_hold",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def ai_unhold(
        self,
        call_id: str,
        *,
        prompt: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.ai_unhold`` command.

        Args:
            call_id: The unique identifying ID of a existing call.
            prompt: A system message added to the AI conversation when taking the caller
                off hold. The AI will use this context when resuming the conversation.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v for k, v in {"prompt": prompt}.items() if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.ai_unhold",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def ai_message(
        self,
        call_id: str,
        *,
        global_data: dict[str, Any] | None = None,
        message_text: str | None = None,
        reset: RelayIsReset | None = None,
        role: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.ai_message`` command.

        Args:
            call_id: The unique identifying ID of a existing call.
            global_data: Arbitrary JSON data to merge into the AI session's global data
                store.
            message_text: The text content that will be sent to the AI. Required when
                `reset` is not provided.
            reset: Parameters for resetting the AI conversation state. When provided,
                `role` and `message_text` are optional.
            role: The role that the message is from. Required when `reset` is not
                provided. Each role type has a different purpose and will influence how
                the AI will interpret the message.
                - `system`: Inject instructions or context that modify the AI's behavior
                  mid-conversation without the caller hearing it. This could change the
                  AI's personality, add new constraints, provide context about the
                  conversation, or give the AI information it should know going forward.
                - `user`: Inject a message as if the caller said it. This would appear
                  in the conversation history as coming from the caller, and the AI
                  would respond to it as if the caller just spoke it.
                - `assistant`: Inject a message as if the AI said it. This would appear
                  as an AI response in the conversation history. The AI would treat this
                  as its own previous response when generating future replies.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v
            for k, v in {
                "global_data": global_data,
                "message_text": message_text,
                "reset": reset,
                "role": role,
            }.items()
            if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.ai_message",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("action")
    def live_transcribe(
        self,
        call_id: str,
        *,
        action: Literal["start", "stop", "summarize"] | dict[str, Any],
        hints: list[Any] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.live_transcribe`` command.

        Args:
            call_id: The unique identifying ID of a existing call.
            action: The transcription action to perform: start, stop, or summarize.
            hints: The ``hints`` request field.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v for k, v in {"action": action, "hints": hints}.items() if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.live_transcribe",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("action")
    def live_translate(
        self,
        call_id: str,
        *,
        action: Literal["start", "stop", "summarize", "inject"] | dict[str, Any],
        status_url: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.live_translate`` command.

        Args:
            call_id: The unique identifying ID of a existing call.
            action: The translation action to perform: start, stop, summarize, or
                inject.
            status_url: A URL to receive status update callbacks for the translation
                session.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v
            for k, v in {"action": action, "status_url": status_url}.items()
            if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.live_translate",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("dest")
    def transfer(
        self,
        call_id: str,
        *,
        dest: str | SWMLObject,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.transfer`` command.

        Args:
            call_id: The unique identifying ID of a existing call.
            dest: The destination to transfer the call to. Can be a SIP URI, phone
                number, or an inline SWML object.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v for k, v in {"dest": dest}.items() if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.transfer",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("event")
    def user_event(
        self,
        call_id: str,
        *,
        event: dict[str, Any],
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.user_event`` command.

        Args:
            call_id: The unique identifying ID of a existing call.
            event: Arbitrary JSON event data to fire on the call.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v for k, v in {"event": event}.items() if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.user_event",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def disconnect(
        self,
        call_id: str,
        *,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.disconnect`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {}
        body: dict[str, Any] = {
            "command": "calling.disconnect",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("play")
    def play(
        self,
        call_id: str,
        *,
        play: list[RelayCallPlayInner],
        control_id: str | None = None,
        direction: Literal["listen", "speak", "both"] | None = None,
        gender: Literal["male", "female"] | None = None,
        language: str | None = None,
        loop: int | None = None,
        status_url: str | None = None,
        voice: str | None = None,
        volume: float | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.play`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            play: Array of media objects to play.
            control_id: Unique identifier for this play operation. Generated (a random
                UUID) when omitted.
            direction: Which leg of the call to play to.
            gender: The ``gender`` request field.
            language: The ``language`` request field.
            loop: Number of times to loop. 0 means infinite.
            status_url: Webhook URL for play state events.
            voice: The ``voice`` request field.
            volume: Volume adjustment in dB. 0 is default.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v
            for k, v in {
                "control_id": control_id,
                "direction": direction,
                "gender": gender,
                "language": language,
                "loop": loop,
                "play": play,
                "status_url": status_url,
                "voice": voice,
                "volume": volume,
            }.items()
            if v is not None
        }
        if extras:
            params.update(extras)
        params.setdefault("control_id", str(_uuid.uuid4()))
        body: dict[str, Any] = {
            "command": "calling.play",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("control_id")
    def play_pause(
        self,
        call_id: str,
        *,
        control_id: str,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.play.pause`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            control_id: The control_id of the play operation to pause.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v for k, v in {"control_id": control_id}.items() if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.play.pause",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("control_id")
    def play_resume(
        self,
        call_id: str,
        *,
        control_id: str,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.play.resume`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            control_id: The control_id of the play operation to resume.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v for k, v in {"control_id": control_id}.items() if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.play.resume",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("control_id")
    def play_stop(
        self,
        call_id: str,
        *,
        control_id: str,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.play.stop`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            control_id: The control_id of the play operation to stop.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v for k, v in {"control_id": control_id}.items() if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.play.stop",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("control_id", "volume")
    def play_volume(
        self,
        call_id: str,
        *,
        control_id: str,
        volume: float,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.play.volume`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            control_id: The control_id of the play operation.
            volume: Volume adjustment in dB.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v
            for k, v in {"control_id": control_id, "volume": volume}.items()
            if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.play.volume",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def record(
        self,
        call_id: str,
        *,
        control_id: str | None = None,
        record: RelayCallRecordInner | None = None,
        status_url: str | None = None,
        audio: RelayCallRecordAudio | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.record`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            control_id: Unique identifier for this recording. Generated (a random UUID)
                when omitted.
            record: What to record.
            status_url: Webhook URL for recording state events.
            audio: Sent as ``record.audio`` in the command params; kept for
                compatibility.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v
            for k, v in {
                "control_id": control_id,
                "record": record,
                "status_url": status_url,
            }.items()
            if v is not None
        }
        if audio is not None:
            params["record"] = {**params.get("record", {}), "audio": audio}
        if extras:
            params.update(extras)
        params.setdefault("control_id", str(_uuid.uuid4()))
        body: dict[str, Any] = {
            "command": "calling.record",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("control_id")
    def record_pause(
        self,
        call_id: str,
        *,
        control_id: str,
        behavior: Literal["skip", "silence"] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.record.pause`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            control_id: The control_id of the recording to pause.
            behavior: The ``behavior`` request field.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v
            for k, v in {"behavior": behavior, "control_id": control_id}.items()
            if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.record.pause",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("control_id")
    def record_resume(
        self,
        call_id: str,
        *,
        control_id: str,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.record.resume`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            control_id: The control_id of the recording to resume.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v for k, v in {"control_id": control_id}.items() if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.record.resume",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("control_id")
    def record_stop(
        self,
        call_id: str,
        *,
        control_id: str,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.record.stop`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            control_id: The control_id of the recording to stop.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v for k, v in {"control_id": control_id}.items() if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.record.stop",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def collect(
        self,
        call_id: str,
        *,
        continue_: bool | None = None,
        continuous: bool | None = None,
        control_id: str | None = None,
        digits: RelayCallCollectDigitsInner | None = None,
        initial_timeout: float | None = None,
        partial_results: bool | None = None,
        send_start_of_input: bool | None = None,
        speech: RelayCallCollectSpeechInner | None = None,
        start_input_timers: bool | None = None,
        status_url: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.collect`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            continue_: The ``continue`` request field. Sent as the wire key
                ``continue``.
            continuous: Keep collecting after each result. Deprecated.
            control_id: Unique identifier for this collect operation. Generated (a
                random UUID) when omitted.
            digits: DTMF digit collection parameters.
            initial_timeout: Seconds to wait for first input before timeout.
            partial_results: Deliver partial recognition results.
            send_start_of_input: The ``send_start_of_input`` request field.
            speech: Speech recognition parameters.
            start_input_timers: The ``start_input_timers`` request field.
            status_url: The ``status_url`` request field.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v
            for k, v in {
                "continue": continue_,
                "continuous": continuous,
                "control_id": control_id,
                "digits": digits,
                "initial_timeout": initial_timeout,
                "partial_results": partial_results,
                "send_start_of_input": send_start_of_input,
                "speech": speech,
                "start_input_timers": start_input_timers,
                "status_url": status_url,
            }.items()
            if v is not None
        }
        if extras:
            params.update(extras)
        params.setdefault("control_id", str(_uuid.uuid4()))
        body: dict[str, Any] = {
            "command": "calling.collect",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("control_id")
    def collect_stop(
        self,
        call_id: str,
        *,
        control_id: str,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.collect.stop`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            control_id: The control_id of the collect operation to stop.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v for k, v in {"control_id": control_id}.items() if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.collect.stop",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("control_id")
    def collect_start_input_timers(
        self,
        call_id: str,
        *,
        control_id: str,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.collect.start_input_timers`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            control_id: The control_id of the collect operation.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v for k, v in {"control_id": control_id}.items() if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.collect.start_input_timers",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("detect")
    def detect(
        self,
        call_id: str,
        *,
        detect: RelayCallDetectInner,
        control_id: str | None = None,
        status_url: str | None = None,
        timeout: float | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.detect`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            detect: Detection configuration.
            control_id: Unique identifier for this detect operation. Generated (a random
                UUID) when omitted.
            status_url: The ``status_url`` request field.
            timeout: Overall timeout in seconds for the detect operation.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v
            for k, v in {
                "control_id": control_id,
                "detect": detect,
                "status_url": status_url,
                "timeout": timeout,
            }.items()
            if v is not None
        }
        if extras:
            params.update(extras)
        params.setdefault("control_id", str(_uuid.uuid4()))
        body: dict[str, Any] = {
            "command": "calling.detect",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("control_id")
    def detect_stop(
        self,
        call_id: str,
        *,
        control_id: str,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.detect.stop`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            control_id: The control_id of the detect operation to stop.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v for k, v in {"control_id": control_id}.items() if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.detect.stop",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("device", "tap")
    def tap(
        self,
        call_id: str,
        *,
        device: RelayCallTapDevice,
        tap: RelayTap,
        control_id: str | None = None,
        status_url: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.tap`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            device: Target device to send tapped audio to.
            tap: What to tap.
            control_id: Unique identifier for this tap operation. Generated (a random
                UUID) when omitted.
            status_url: The ``status_url`` request field.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v
            for k, v in {
                "control_id": control_id,
                "device": device,
                "status_url": status_url,
                "tap": tap,
            }.items()
            if v is not None
        }
        if extras:
            params.update(extras)
        params.setdefault("control_id", str(_uuid.uuid4()))
        body: dict[str, Any] = {
            "command": "calling.tap",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("control_id")
    def tap_stop(
        self,
        call_id: str,
        *,
        control_id: str,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.tap.stop`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            control_id: The control_id of the tap operation to stop.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v for k, v in {"control_id": control_id}.items() if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.tap.stop",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("url")
    def stream(
        self,
        call_id: str,
        *,
        url: str,
        authorization_bearer_token: str | None = None,
        codec: str | None = None,
        control_id: str | None = None,
        custom_parameters: dict[str, Any] | None = None,
        name: str | None = None,
        status_url: str | None = None,
        status_url_method: Literal["GET", "POST"] | None = None,
        track: Literal["inbound_track", "outbound_track", "both_tracks"] | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.stream`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            url: WebSocket URL (wss://) to stream audio to.
            authorization_bearer_token: Bearer token sent in the WebSocket handshake.
            codec: Audio codec for the stream.
            control_id: Unique identifier for this stream operation. Generated (a random
                UUID) when omitted.
            custom_parameters: Custom key-value pairs sent with the stream.
            name: The ``name`` request field.
            status_url: The ``status_url`` request field.
            status_url_method: The ``status_url_method`` request field.
            track: Which audio track(s) to stream.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v
            for k, v in {
                "authorization_bearer_token": authorization_bearer_token,
                "codec": codec,
                "control_id": control_id,
                "custom_parameters": custom_parameters,
                "name": name,
                "status_url": status_url,
                "status_url_method": status_url_method,
                "track": track,
                "url": url,
            }.items()
            if v is not None
        }
        if extras:
            params.update(extras)
        params.setdefault("control_id", str(_uuid.uuid4()))
        body: dict[str, Any] = {
            "command": "calling.stream",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("control_id")
    def stream_stop(
        self,
        call_id: str,
        *,
        control_id: str,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.stream.stop`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            control_id: The control_id of the stream to stop.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v for k, v in {"control_id": control_id}.items() if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.stream.stop",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def denoise(
        self,
        call_id: str,
        *,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.denoise`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {}
        body: dict[str, Any] = {
            "command": "calling.denoise",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def denoise_stop(
        self,
        call_id: str,
        *,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.denoise.stop`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {}
        body: dict[str, Any] = {
            "command": "calling.denoise.stop",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def transcribe(
        self,
        call_id: str,
        *,
        control_id: str | None = None,
        status_url: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.transcribe`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            control_id: Unique identifier for this transcription. Generated (a random
                UUID) when omitted.
            status_url: Webhook URL for transcription results.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v
            for k, v in {"control_id": control_id, "status_url": status_url}.items()
            if v is not None
        }
        if extras:
            params.update(extras)
        params.setdefault("control_id", str(_uuid.uuid4()))
        body: dict[str, Any] = {
            "command": "calling.transcribe",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("control_id")
    def transcribe_stop(
        self,
        call_id: str,
        *,
        control_id: str,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.transcribe.stop`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            control_id: The control_id of the transcription to stop.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v for k, v in {"control_id": control_id}.items() if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.transcribe.stop",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def ai_stop(
        self,
        call_id: str,
        *,
        control_id: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.ai.stop`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            control_id: The control_id of the AI session to stop.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v for k, v in {"control_id": control_id}.items() if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.ai.stop",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("lang")
    def ai_sidecar(
        self,
        call_id: str,
        *,
        lang: str,
        SWAIG: dict[str, Any] | None = None,
        action: dict[str, Any] | None = None,
        customer_role: Literal["remote-caller", "local-caller"] | None = None,
        direction: list[Literal["remote-caller", "local-caller"]] | None = None,
        global_data: dict[str, Any] | None = None,
        hints: list[str] | None = None,
        model: str | None = None,
        params: dict[str, Any] | None = None,
        permissions: dict[str, Any] | None = None,
        prompt: dict[str, Any] | str | None = None,
        url: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.ai_sidecar`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            lang: The ``lang`` request field.
            SWAIG: The ``SWAIG`` request field.
            action: The ``action`` request field.
            customer_role: The ``customer_role`` request field.
            direction: The ``direction`` request field.
            global_data: The ``global_data`` request field.
            hints: The ``hints`` request field.
            model: The ``model`` request field.
            params: The ``params`` request field.
            permissions: The ``permissions`` request field.
            prompt: The ``prompt`` request field.
            url: The ``url`` request field.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        command_params: dict[str, Any] = {
            k: v
            for k, v in {
                "SWAIG": SWAIG,
                "action": action,
                "customer_role": customer_role,
                "direction": direction,
                "global_data": global_data,
                "hints": hints,
                "lang": lang,
                "model": model,
                "params": params,
                "permissions": permissions,
                "prompt": prompt,
                "url": url,
            }.items()
            if v is not None
        }
        if extras:
            command_params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.ai_sidecar",
            "params": command_params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("text")
    def ai_sidecar_ask(
        self,
        call_id: str,
        *,
        text: str,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.ai_sidecar.ask`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            text: The ``text`` request field.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v for k, v in {"text": text}.items() if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.ai_sidecar.ask",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("text")
    def ai_sidecar_poke(
        self,
        call_id: str,
        *,
        text: str,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.ai_sidecar.poke`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            text: The ``text`` request field.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v for k, v in {"text": text}.items() if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.ai_sidecar.poke",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def ai_sidecar_stop(
        self,
        call_id: str,
        *,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.ai_sidecar.stop`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {}
        body: dict[str, Any] = {
            "command": "calling.ai_sidecar.stop",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    def ai_sidecar_status(
        self,
        call_id: str,
        *,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.ai_sidecar.status`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {}
        body: dict[str, Any] = {
            "command": "calling.ai_sidecar.status",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("control_id")
    def send_fax_stop(
        self,
        call_id: str,
        *,
        control_id: str,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.send_fax.stop`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            control_id: The control_id of the fax send to stop.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v for k, v in {"control_id": control_id}.items() if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.send_fax.stop",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("control_id")
    def receive_fax_stop(
        self,
        call_id: str,
        *,
        control_id: str,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.receive_fax.stop`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            control_id: The control_id of the fax receive to stop.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v for k, v in {"control_id": control_id}.items() if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.receive_fax.stop",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )

    @_required_via_extras("device")
    def refer(
        self,
        call_id: str,
        *,
        device: RelayCallReferDevice,
        status_url: str | None = None,
        extras: Mapping[str, Any] | None = None,
        request_options: RequestOptions | None = None,
    ) -> CallResponse:
        """Send the ``calling.refer`` command.

        Args:
            call_id: The unique identifying ID of an existing call.
            device: Target device for the REFER.
            status_url: Webhook URL for REFER state events.
            extras: Additional wire fields to merge into the request body (fields the
                spec does not enumerate).
            request_options: Per-call HTTP options (timeout, retries, headers); never
                sent on the wire.

        Returns:
            The response varies based on the type of call.
        """
        params: dict[str, Any] = {
            k: v
            for k, v in {"device": device, "status_url": status_url}.items()
            if v is not None
        }
        if extras:
            params.update(extras)
        body: dict[str, Any] = {
            "command": "calling.refer",
            "params": params,
            "id": call_id,
        }
        return cast(
            "CallResponse",
            self._http.post(
                self._base_path, body=body, request_options=request_options
            ),
        )
