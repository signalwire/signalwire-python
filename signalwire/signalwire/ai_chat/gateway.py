"""
Copyright (c) 2026 SignalWire

This file is part of the SignalWire SDK.

Licensed under the MIT License.
See LICENSE file in the project root for full license information.

A browser-facing gateway for the SignalWire AI Chat service.

The problem it solves: a chat widget running in a page cannot hold a
SignalWire API token. The token carries the whole project, so putting it in
JavaScript hands every visitor the ability to run up turns — and every turn
bills. Yet the widget has to reach the chat service somehow.

So it doesn't. The widget talks to a gateway you mount in your own app, which
holds the credential server-side and forwards on the widget's behalf::

    browser ──(publishable key)──▶ your app ──(project:token)──▶ chat service

The browser learns exactly two things: the gateway's URL and a publishable
key. Not the project, not the space, not the token, and not which agent
config runs — the gateway injects ``config_url`` itself, so a key can only
ever reach the one script it was issued for.

Mount it on an existing FastAPI app (an ``AgentBase`` already serves one, so
this costs you no new infrastructure)::

    from signalwire.ai_chat import ChatGateway

    gateway = ChatGateway(
        config_url="https://my-agent.example.com/swml",
        key="pk_live_...",                       # what the widget carries
        allowed_origins=["https://shop.example.com"],
    )
    agent.get_app().include_router(gateway.router(), prefix="/chat")

## What a stolen key gets you

Nothing to read: ``chat_log`` is not exposed, and a conversation handle is
signed by the gateway, so ids cannot be guessed or enumerated. What it gets
you is the ability to *talk*, which costs the project money. That makes the
caps the primary control rather than a nicety — see ``max_new_conversations``
and ``max_turns``, which bound the bill from both directions: how many
conversations can exist, and how long each can run.

The origin allowlist is a second layer, and an honest description of it is:
it stops a key pasted into someone else's page, because a browser will send
their origin and we refuse it. It does not stop anyone using curl. Treat it
as leak containment, not access control.

## What the browser may volunteer

Exactly one field is forwarded rather than overwritten: the page context a
widget collects about itself (url, title, referrer, locale, viewport), sent
as ``userVariables``, the name a voice call uses, or ``user_meta_data``;
given both, their keys are merged and ``userVariables`` wins. It exists so
a chat agent can tailor its greeting the way a voice agent already does from
dial-time ``userVariables``: same data, same shape, different transport. It
reaches the agent's config request as ``params.user_meta_data``.

The service reads it when it *creates* a conversation, which is the ``start``
call or whichever ``chat`` auto-creates. An already-open conversation does not
re-fetch its config, so metadata sent on later turns is accepted and goes
nowhere. Send it every turn regardless — that is what guarantees the creating
turn carries it — but do not design as though the agent sees a visitor move
between pages mid-conversation. It does not.

It is browser-authored, so treat it as a visitor's *claim* about themselves
and never as authority; a page can put anything in it, including text aimed
at your prompt. The gateway bounds it (``MAX_USER_METADATA_BYTES``) and keeps
it nested under its own key, so it cannot collide with the conversation id or
``config_url`` the gateway owns — but it cannot vouch for the contents, and
neither can you.

## Size limits

Every field above is sized by whoever holds the key, so each is bounded and
answered with ``413`` past its limit: the request body
(``MAX_REQUEST_BODY_BYTES``, 64 KiB, refused before it is parsed), a chat
message (``MAX_MESSAGE_BYTES``, 8 KiB of UTF-8, refused before a conversation
is minted or a turn charged) and ``user_meta_data``
(``MAX_USER_METADATA_BYTES``, 8 KiB serialized). ``HandoffRouter`` applies the
same body and message limits to its routes.
"""

import asyncio
import base64
import contextlib
import hashlib
import hmac
import json
import os
import secrets
import time
from typing import TYPE_CHECKING, Any
from urllib.parse import urlparse

import aiohttp

from signalwire.core.logging_config import get_logger

from .client import (
    AIChatClient,
    AIChatError,
    ChatInProgressError,
    ConversationNotFoundError,
    RateLimitError,
)

logger = get_logger(__name__)

if TYPE_CHECKING:  # pragma: no cover - typing only
    from fastapi import APIRouter, Request
    from starlette.responses import Response

# A handle outlives a page refresh but not a session left open overnight.
DEFAULT_HANDLE_TTL = 24 * 60 * 60

# The chat service commits its response within a second or two, padding a
# slow turn; past this, the gateway logs that it hasn't started answering.
SLOW_UPSTREAM_SECONDS = 5.0

# The chat service's own Config.DEFAULT_CONVERSATION_TIMEOUT. Mirrored so the
# gateway can report a real number when it has not been given one; the service
# still owns the behaviour, this is only what we tell the browser to expect.
SERVICE_DEFAULT_CONVERSATION_TIMEOUT = 3600

# Caps chosen to be invisible to a real conversation and ruinous to a script.
DEFAULT_MAX_NEW_CONVERSATIONS = 60  # per window, per gateway
DEFAULT_MAX_TURNS = 200  # per conversation, ever
DEFAULT_WINDOW_SECONDS = 60

# Hosts that never need listing, so `pip install` → run → it works.
_LOCAL_HOSTS = frozenset({"localhost", "127.0.0.1", "::1", "[::1]"})

ALLOWED_METHODS = frozenset({"start", "chat", "log", "end"})

# Bound on the browser-volunteered `user_meta_data` bag, serialized. The real
# payload a widget sends is one to two KB, so this is invisible to anything
# honest; without it a page rides every turn with unbounded bytes into a
# metered service on the project's tab.
MAX_USER_METADATA_BYTES = 8 * 1024

# Bound on one typed message, UTF-8 encoded: a chat turn here, and the text a
# HandoffRouter's /say injects into a live call. 8 KiB is several pages of
# typing, far past what a visitor types into a widget, and every byte of it
# goes into a billed turn.
MAX_MESSAGE_BYTES = 8 * 1024

# Bound on a whole request body, checked before it is parsed. The largest
# honest request is a chat turn carrying a full message and a full metadata
# bag; JSON escaping can triple the size of non-ASCII text, and this leaves
# room for that.
MAX_REQUEST_BODY_BYTES = 64 * 1024

# Roles a browser may see. `chat_log` returns the WHOLE conversation as the
# service holds it — the substituted system prompt, tool calls, tool results.
# The system prompt is the developer's own content and the tool traffic is
# nobody's business, so the transcript is filtered down to what the visitor
# already watched go past.
VISIBLE_ROLES = frozenset({"user", "assistant"})


class GatewayRejection(Exception):
    """A request the gateway refused, with the status the browser should see.

    Deliberately coarse: the browser is told *that* it was refused and, at
    most, which of a handful of buckets it fell into. Anything finer would
    let a caller map out the caps and the allowlist by probing.
    """

    def __init__(self, status: int, reason: str) -> None:
        """Refuse a browser request with the HTTP status the route should return.

        Args:
            status: HTTP status to send back (401 bad key, 403 origin/handle,
                400 disallowed method, 413 a request, message or metadata
                over its size limit, 429 a cap was hit).
            reason: Short, fixed explanation. It reaches the browser, so it
                names only the bucket: for a handle, "malformed handle" (it
                doesn't parse), "invalid handle" (its signature doesn't
                verify) or "expired handle" (it verified but is past its
                expiry), and never the caps' values or the allowlist.
        """
        self.status = status
        self.reason = reason
        super().__init__(f"{status}: {reason}")


class ChatGateway:
    """Server-side proxy that lets a browser chat without holding a token.

    Args:
        config_url: The agent this key may talk to. Injected on every call —
            never accepted from the request, or whoever holds a key would
            choose which agent runs.
        key: The publishable key the widget carries. Generated for you if
            omitted, which is only useful for a process that also serves the
            page and can embed it.
        allowed_origins: Origins permitted to use this key. Localhost is
            always allowed so local development works unconfigured; anything
            else must be listed, so nothing ships open by accident.
        client: An ``AIChatClient``. Built from the environment if omitted.
        secret: HMAC key for signing handles. Random per process if omitted —
            which invalidates outstanding handles on restart, so set it
            explicitly if you run more than one replica or restart often.
        handle_ttl: Seconds a handle stays valid.
        conversation_timeout: Seconds of idle before the service ends a
            conversation, passed on every create. Chosen HERE rather than
            configured into the page, because the JSON-RPC result exposes
            neither the deadline nor the server's clock — a browser cannot
            discover it, and two places holding the same number drift. The
            gateway reports it back on ``start`` and ``log`` so a widget can
            warn that the next message would open a new conversation. ``None``
            leaves it to the service default (3600).
        max_new_conversations: New conversations per ``window_seconds``. The
            cap that matters: a leaked key does not need to hammer one
            conversation, it mints thousands of one-turn ones, and every one
            of those bills its opening turn.
        max_turns: Turns a single conversation may run.
        window_seconds: Window for ``max_new_conversations``.

    Counters live in this process. Behind several replicas each holds its own,
    so the effective cap multiplies by replica count — set them with that in
    mind, or put a shared limiter in front.
    """

    def __init__(
        self,
        *,
        config_url: str,
        key: str | None = None,
        allowed_origins: list[str] | tuple[str, ...] = (),
        client: AIChatClient | None = None,
        secret: bytes | str | None = None,
        handle_ttl: int = DEFAULT_HANDLE_TTL,
        conversation_timeout: int | None = None,
        max_new_conversations: int = DEFAULT_MAX_NEW_CONVERSATIONS,
        max_turns: int = DEFAULT_MAX_TURNS,
        window_seconds: int = DEFAULT_WINDOW_SECONDS,
    ) -> None:
        """Build a gateway that fronts one agent for browser traffic.

        Args:
            config_url: SWML config the gateway always sends upstream. Required,
                and never taken from the request body — if a browser could name
                it, whoever holds a key would pick which agent runs and which
                project pays for it.
            key: Publishable key the browser presents. Safe to ship in a page:
                it names no credential and the caps below bound what it can cost.
            allowed_origins: Origins permitted to call in. localhost is always
                allowed so `pip install` → run works without shipping
                open-by-default; every other origin must be listed.
            client: An `AIChatClient` to reuse. Omit and the gateway builds (and
                owns) its own from the ambient credentials.
            secret: HMAC key for signing conversation handles. Omit to generate
                one per process — handles then stop verifying across a restart
                or a second worker, so set it in production.
            handle_ttl: Seconds a signed handle stays valid.
            conversation_timeout: Idle seconds before the service ends a
                conversation. Omit to report the service default.
            max_new_conversations: Cap on conversations minted per window — the
                control that makes a leaked key a bill rather than a breach.
            max_turns: Cap on turns per conversation.
            window_seconds: Length of the rolling window the caps count over.

        Raises:
            ValueError: If `config_url` is empty.
        """
        if not config_url:
            raise ValueError("config_url is required — it is what a key is scoped to.")

        self.config_url = config_url
        self.key = (
            key
            or os.environ.get("SIGNALWIRE_CHAT_GATEWAY_KEY")
            or ("pk_" + secrets.token_urlsafe(24))
        )
        self.allowed_origins = {o.rstrip("/") for o in allowed_origins}
        self.handle_ttl = handle_ttl
        self.conversation_timeout = conversation_timeout
        self.max_new_conversations = max_new_conversations
        self.max_turns = max_turns
        self.window_seconds = window_seconds

        self._client = client or AIChatClient()
        self._owns_client = client is None

        if secret is None:
            secret = os.environ.get(
                "SIGNALWIRE_CHAT_GATEWAY_SECRET"
            ) or secrets.token_bytes(32)
        self._secret = secret.encode() if isinstance(secret, str) else secret

        self._mints: list[float] = []
        self._turns: dict[str, tuple[int, float]] = {}

    @staticmethod
    def last_activity(messages: list[dict[str, Any]] | None) -> float | None:
        """Epoch SECONDS of the newest message, or None if nothing is dated.

        Bootstraps a browser's idle clock across a reload. Without it a widget
        restarts the clock at zero on load, so a tab closed for 55 minutes of a
        60-minute timeout would wait another full hour before warning — while
        the conversation actually dies in five.

        The service stamps messages in MICROseconds (`timeline.timestamp()`);
        this converts, because every browser API speaks milliseconds and a
        1000x unit error here is silent — it reads as "always fresh".

        Every role counts, not just the visible ones: the service's idle clock
        runs off `updated_at`, which any write moves. Filtering to user and
        assistant would report an older time than the service is measuring,
        and warn early for no reason.
        """
        newest: int | None = None
        for msg in messages or []:
            if not isinstance(msg, dict):
                continue
            ts = msg.get("timestamp")
            if isinstance(ts, int) and ts > 0 and (newest is None or ts > newest):
                newest = ts
        return newest / 1_000_000 if newest is not None else None

    @property
    def effective_timeout(self) -> int:
        """Idle seconds a conversation actually gets.

        Falls back to the service's documented default when unset, so the
        number handed to a browser is never null — a widget cannot warn about
        a deadline it was told nothing about, and guessing in the page is the
        duplication this exists to remove.
        """
        return self.conversation_timeout or SERVICE_DEFAULT_CONVERSATION_TIMEOUT

    async def close(self) -> None:
        """Release the upstream HTTP session, if this gateway owns it.

        A client passed in via `client=` belongs to the caller and is left
        open; only a client the gateway built for itself is closed here.
        """
        if self._owns_client:
            await self._client.close()

    # ── Handles ──────────────────────────────────────────────────────

    def mint_handle(self, conversation_id: str | None = None) -> str:
        """Issue a signed handle for a new conversation.

        The browser never names a conversation. If it did, a publishable key
        plus a guessed id would be enough to continue someone else's chat;
        signing means a caller can only present handles this gateway issued.
        """
        conversation_id = conversation_id or f"chat-{secrets.token_urlsafe(18)}"
        expires = int(time.time()) + self.handle_ttl
        payload = f"{conversation_id}:{expires}".encode()
        sig = hmac.new(self._secret, payload, hashlib.sha256).digest()
        return f"{_b64(payload)}.{_b64(sig)}"

    def read_handle(self, handle: str) -> str:
        """Return the conversation id inside a handle, or raise.

        Signature first, expiry second, both before the id is trusted for
        anything.
        """
        try:
            raw, sig = handle.split(".", 1)
            payload = _unb64(raw)
            given = _unb64(sig)
        except Exception as err:
            raise GatewayRejection(400, "malformed handle") from err

        expected = hmac.new(self._secret, payload, hashlib.sha256).digest()
        if not hmac.compare_digest(given, expected):
            raise GatewayRejection(403, "invalid handle")

        try:
            conversation_id, expires = payload.decode().rsplit(":", 1)
            if time.time() > int(expires):
                raise GatewayRejection(403, "expired handle")
        except GatewayRejection:
            raise
        except Exception as err:
            raise GatewayRejection(400, "malformed handle") from err
        return conversation_id

    # ── Guards ───────────────────────────────────────────────────────

    def check_origin(self, origin: str | None) -> None:
        """Localhost always; anything else must be listed.

        A missing ``Origin`` is allowed: browsers always send one for the
        cross-origin POSTs this serves, so absence means a non-browser caller
        — and refusing those would break server-side use without stopping an
        attacker, who simply omits the header.
        """
        if origin is None:
            return
        host = urlparse(origin).hostname or ""
        if host in _LOCAL_HOSTS or host.endswith(".localhost"):
            return
        if origin.rstrip("/") in self.allowed_origins:
            return
        raise GatewayRejection(403, "origin not allowed")

    def check_key(self, presented: str | None) -> None:
        """Verify the publishable key the browser sent.

        Compared with `hmac.compare_digest` rather than `==` so the check does
        not leak the key a character at a time through timing.

        Args:
            presented: Key from the request, or None when the header is absent.

        Raises:
            GatewayRejection: 401 if the key is missing or does not match.
        """
        if not presented or not hmac.compare_digest(presented, self.key):
            raise GatewayRejection(401, "bad key")

    @staticmethod
    def visible_messages(
        messages: list[dict[str, Any]] | None,
    ) -> list[dict[str, Any]]:
        """The transcript a browser may redraw, and nothing else.

        `chat_log` hands back the conversation as the service holds it: the
        substituted system prompt first, then tool calls and their results
        alongside the dialogue. Relaying that verbatim would publish the
        developer's prompt to anyone holding a handle. Only user and assistant
        turns with actual text survive, reduced to role, content and when they
        were said — no tool_calls, no ids, no metadata.

        The timestamp is included because a client that redraws a restored
        transcript has to date it somehow, and its only other option is "now"
        — which makes an hour-old conversation claim every message was sent
        this second. It is the turn's own time, already visible to whoever
        holds the handle, so it discloses nothing the content does not.

        Emitted in epoch SECONDS; the service stores microseconds.
        """
        out: list[dict[str, Any]] = []
        for msg in messages or []:
            if not isinstance(msg, dict):
                continue
            role = msg.get("role")
            content = msg.get("content")
            if role in VISIBLE_ROLES and isinstance(content, str) and content.strip():
                entry: dict[str, Any] = {"role": role, "content": content}
                ts = msg.get("timestamp")
                if isinstance(ts, int) and ts > 0:
                    entry["timestamp"] = ts / 1_000_000
                out.append(entry)
        return out

    def _charge_mint(self) -> None:
        now = time.monotonic()
        cutoff = now - self.window_seconds
        self._mints = [t for t in self._mints if t > cutoff]
        if len(self._mints) >= self.max_new_conversations:
            raise GatewayRejection(429, "too many new conversations")
        self._mints.append(now)

    def _charge_turn(self, conversation_id: str) -> None:
        now = time.monotonic()
        # Sweep here rather than on a timer: a handle cannot outlive its TTL,
        # so anything older can never be charged against again.
        cutoff = now - self.handle_ttl
        self._turns = {k: v for k, v in self._turns.items() if v[1] > cutoff}
        count, _ = self._turns.get(conversation_id, (0, now))
        if count >= self.max_turns:
            raise GatewayRejection(429, "conversation turn limit reached")
        self._turns[conversation_id] = (count + 1, now)

    # ── The proxied call ─────────────────────────────────────────────

    def read_user_metadata(self, body: dict[str, Any]) -> dict[str, Any] | None:
        """Validate the page context a browser volunteered, or None.

        The only field the gateway forwards instead of overwriting, so it is
        the only one that needs a shape and a size. A browser may send it as
        ``userVariables``, the name a voice call uses, or ``user_meta_data``;
        given both, their keys are merged and ``userVariables`` wins. Absent,
        null and empty all collapse to None: an empty bag upstream is noise,
        not information.

        Raises:
            GatewayRejection: 400 if either is not a JSON object, 413 if the
                merged result exceeds :data:`MAX_USER_METADATA_BYTES`
                serialized.
        """
        merged: dict[str, Any] = {}
        for name in ("user_meta_data", "userVariables"):
            raw = body.get(name)
            if raw is None:
                continue
            if not isinstance(raw, dict):
                raise GatewayRejection(400, f"{name} must be an object")
            merged.update(raw)
        if not merged:
            return None
        try:
            encoded = json.dumps(merged, separators=(",", ":")).encode()
        except (TypeError, ValueError):
            # prepare() is public, so this can be reached with a dict that
            # never went through request.json() and holds something unsendable.
            raise GatewayRejection(
                400, "user_meta_data must be JSON-serializable"
            ) from None
        if len(encoded) > MAX_USER_METADATA_BYTES:
            raise GatewayRejection(413, "user_meta_data too large")
        return merged

    def prepare(
        self, body: dict[str, Any], *, origin: str | None, key: str | None
    ) -> tuple[str, dict[str, Any], str | None]:
        """Validate a browser request and build the upstream JSON-RPC call.

        Returns ``(method, params, minted_handle)`` — ``minted_handle`` is set
        only on the call that created the conversation, so the caller can
        hand it back.

        Everything the browser could use to widen its own access is either
        rejected or overwritten here: the method must be one of two, the
        conversation comes from a signed handle, and ``config_url`` is ours.
        The single exception is ``user_meta_data``, which is forwarded — see
        :meth:`read_user_metadata` and the module docstring for why that is
        narrow enough to be safe and what it still does not vouch for.

        A chat message over :data:`MAX_MESSAGE_BYTES` (UTF-8) is refused with
        413 before a conversation is minted or a turn charged.
        """
        self.check_key(key)
        self.check_origin(origin)

        method = body.get("method", "chat")
        if method not in ALLOWED_METHODS:
            raise GatewayRejection(400, "method not allowed")

        # Read before minting so a malformed bag costs the caller nothing —
        # rejecting after _charge_mint() would burn a conversation slot on a
        # request that never reaches the service.
        user_metadata = self.read_user_metadata(body)

        # The message size is checked before minting for the same reason.
        message = body.get("message")
        if (
            method == "chat"
            and isinstance(message, str)
            and _utf8_len(message) > MAX_MESSAGE_BYTES
        ):
            raise GatewayRejection(413, "message too large")

        handle = body.get("handle")
        minted = None
        if handle:
            conversation_id = self.read_handle(handle)
        elif method in ("end", "log"):
            raise GatewayRejection(400, f"{method} requires a handle")
        else:
            self._charge_mint()
            minted = self.mint_handle()
            conversation_id = self.read_handle(minted)

        if method == "end":
            return "end_conversation", {"id": conversation_id}, None

        if method == "log":
            # Scoped to the conversation named INSIDE the signed handle, never
            # to anything the caller sent, so a handle reads one conversation
            # and only for as long as it is valid.
            return "chat_log", {"id": conversation_id}, None

        if method == "start":
            # Opens the conversation with no user message, so the agent speaks
            # first. Separate from `chat` because the auto-create path needs a
            # message to ride on, and a widget wants the greeting before the
            # visitor has typed anything.
            params: dict[str, Any] = {
                "id": conversation_id,
                "config_url": self.config_url,
            }
            if self.conversation_timeout:
                params["conversation_timeout"] = self.conversation_timeout
            if user_metadata:
                params["user_meta_data"] = user_metadata
            return "create_conversation", params, minted

        if not isinstance(message, str) or not message.strip():
            raise GatewayRejection(400, "message is required")

        self._charge_turn(conversation_id)
        # config_url on every chat so the service auto-creates on the first
        # one and ignores it after — no separate create method on the wire,
        # and nothing for the browser to point somewhere else.
        chat_params: dict[str, Any] = {
            "id": conversation_id,
            "message": message,
            "config_url": self.config_url,
        }
        # chat auto-creates when the conversation does not exist yet, and that
        # create path takes the same timeout — otherwise a conversation opened
        # by a first message would silently get the service default instead.
        if self.conversation_timeout:
            chat_params["conversation_timeout"] = self.conversation_timeout
        # On every chat, because any chat may be the one that creates: the
        # service auto-creates from this method when the conversation does not
        # exist yet, and that is the only moment it reads the bag.
        #
        # Verified against the service, because the natural assumption is
        # wrong: an existing conversation is NOT re-fetched, so metadata sent
        # on later turns is accepted and discarded. Sending it anyway costs a
        # bounded field and means the creating turn is never the one that
        # missed — do not read it as the agent tracking a visitor's movement.
        if user_metadata:
            chat_params["user_meta_data"] = user_metadata
        return "chat", chat_params, minted

    # ── FastAPI surface ──────────────────────────────────────────────

    async def _relay(
        self,
        method: str,
        params: dict[str, Any],
        minted: str | None,
        cors: dict[str, str],
    ) -> "Response":
        """Send a prepared request to the chat service and answer the browser."""
        from fastapi.responses import JSONResponse, StreamingResponse
        from starlette.background import BackgroundTask

        if method == "end_conversation":
            # One that's already gone is what ending it asks for
            with contextlib.suppress(ConversationNotFoundError):
                await self._client.end(params["id"])
            return JSONResponse({"status": "ended"}, headers=cors)

        if method == "create_conversation":
            # prepare() decides whether a timeout applies; dropping it here
            # would report one number to the browser below while the
            # service quietly keeps its own default.
            info = await self._client.create_conversation(
                params["id"],
                config_url=params["config_url"],
                timeout=params.get("conversation_timeout"),
                user_metadata=params.get("user_meta_data"),
            )
            if minted:
                cors["X-Chat-Handle"] = minted
            return JSONResponse(
                {
                    "greeting": info.initial_message,
                    "status": info.status,
                    # So the page can say "your next message starts a new
                    # conversation" without being told the number twice.
                    "timeout": self.effective_timeout,
                },
                headers=cors,
            )

        if method == "chat_log":
            log = await self._client.log(params["id"])
            return JSONResponse(
                {
                    "messages": self.visible_messages(log.messages),
                    "timeout": self.effective_timeout,
                    # Computed BEFORE visible_messages strips timestamps —
                    # it is the only place they still exist.
                    "last_activity": self.last_activity(log.messages),
                },
                headers=cors,
            )

        headers = dict(cors)
        if minted:
            headers["X-Chat-Handle"] = minted

        # Open the service's response before answering, so a service that
        # can't be reached is a 502 rather than a 200 whose body breaks off.
        # Its status is 200 either way: the turn's outcome is in its body.
        upstream = contextlib.AsyncExitStack()
        try:
            resp = await upstream.enter_async_context(
                self._client.raw_post(method, params)
            )
        except BaseException:
            await upstream.aclose()
            raise

        async def stream() -> Any:
            try:
                async for chunk in resp.content.iter_any():
                    yield chunk
            finally:
                await upstream.aclose()

        return StreamingResponse(
            stream(),
            media_type="application/json",
            headers=headers,
            # Closes the service's response if the browser left before the end
            background=BackgroundTask(upstream.aclose),
        )

    def router(self) -> "APIRouter":
        """An ``APIRouter`` exposing this gateway.

        ``POST /`` takes
        ``{"method": "chat"|"end", "handle"?, "message"?, "user_meta_data"?}``
        with the key in ``Authorization: Bearer``. A chat streams the
        service's JSON-RPC response body through **unbuffered** — the service
        pads slow turns with keepalive whitespace so proxies do not sever the
        connection, and collecting the body here would swallow that padding
        and recreate the timeout inside your own stack. A newly minted handle
        rides back in the ``X-Chat-Handle`` header, which is why it can be
        sent before the body has been produced.

        A request body over :data:`MAX_REQUEST_BODY_BYTES` is answered with
        413 without being parsed.
        """
        from fastapi import APIRouter, Request
        from fastapi.responses import JSONResponse, Response

        router = APIRouter()

        def _cors(origin: str | None) -> dict[str, str]:
            if origin is None:
                return {}
            try:
                self.check_origin(origin)
            except GatewayRejection:
                return {}
            return {
                "Access-Control-Allow-Origin": origin,
                "Access-Control-Expose-Headers": "X-Chat-Handle",
                "Vary": "Origin",
            }

        @router.options("/")
        async def preflight(request: Request) -> Response:
            origin = request.headers.get("origin")
            headers = _cors(origin)
            if headers:
                headers["Access-Control-Allow-Headers"] = "Authorization, Content-Type"
                headers["Access-Control-Allow-Methods"] = "POST, OPTIONS"
                headers["Access-Control-Max-Age"] = "600"
            return Response(status_code=204, headers=headers)

        @router.post("/")
        async def proxy(request: Request) -> Response:
            origin = request.headers.get("origin")
            auth = request.headers.get("authorization", "")
            key = auth[7:] if auth.lower().startswith("bearer ") else None
            cors = _cors(origin)

            try:
                body = await _read_json_body(request)
                if not isinstance(body, dict):
                    raise GatewayRejection(400, "body must be an object")
                method, params, minted = self.prepare(body, origin=origin, key=key)
            except GatewayRejection as rej:
                return JSONResponse(
                    {"error": rej.reason}, status_code=rej.status, headers=cors
                )
            except Exception:
                return JSONResponse(
                    {"error": "bad request"}, status_code=400, headers=cors
                )

            # So a server log tells a chat service that didn't answer from a
            # request that never reached the gateway, which the browser can't
            conversation = str(params.get("id", ""))
            started = time.monotonic()
            slow = asyncio.get_running_loop().call_later(
                SLOW_UPSTREAM_SECONDS, _log_slow, method, conversation, started
            )
            try:
                return await self._relay(method, params, minted, cors)
            except (AIChatError, aiohttp.ClientError, asyncio.TimeoutError) as err:
                return _upstream_failure(
                    err, cors, method, conversation, time.monotonic() - started
                )
            finally:
                slow.cancel()

        return router


def _log_slow(method: str, conversation: str, started: float) -> None:
    """Note a chat service that hasn't started answering yet."""
    logger.warning(
        f"chat service hasn't started answering {method} for conversation "
        f"{conversation} after {time.monotonic() - started:.1f}s"
    )


def _upstream_failure(
    err: BaseException,
    headers: dict[str, str],
    method: str = "",
    conversation: str = "",
    elapsed: float = 0.0,
) -> "Response":
    """The browser's answer when the chat service refuses a request or can't
    be reached: a conversation that's gone is a 404, so the page can start a
    new one; a rate limit a 429; a turn still running a 409; anything else
    a 502. Each is logged with the conversation and how long it took."""
    from fastapi.responses import JSONResponse

    if isinstance(err, ConversationNotFoundError):
        status, reason = 404, "conversation not found"
    elif isinstance(err, RateLimitError):
        status, reason = 429, "rate limited"
    elif isinstance(err, ChatInProgressError):
        status, reason = 409, "chat in progress"
    elif isinstance(err, AIChatError):
        status, reason = 502, "chat service error"
    else:
        status, reason = 502, "chat service unavailable"
    detail = type(err).__name__
    if isinstance(err, AIChatError):
        detail += f" {err.code}"
    # A gone conversation or a busy turn is routine; a 502 is the gateway's problem
    log = logger.warning if status == 502 else logger.info
    log(
        f"chat service answered {method} for conversation {conversation} with "
        f"{detail} after {elapsed:.1f}s; the browser gets {status}"
    )
    return JSONResponse({"error": reason}, status_code=status, headers=headers)


def _utf8_len(text: str) -> int:
    """Length of ``text`` in UTF-8 bytes. A lone surrogate counts, never raises."""
    return len(text.encode("utf-8", "surrogatepass"))


async def _read_json_body(
    request: "Request", limit: int = MAX_REQUEST_BODY_BYTES
) -> Any:
    """Parse a request's JSON body, refusing one over ``limit`` bytes.

    A declared ``Content-Length`` over the limit is refused before anything is
    read. The body is then read in chunks and abandoned as soon as it passes
    the limit, so a chunked or understated upload can't make the process hold
    more than ``limit`` bytes of it.

    Raises:
        GatewayRejection: 413 if the body is over ``limit``.
        ValueError: If the body isn't valid JSON.
    """
    declared = request.headers.get("content-length", "")
    # isdigit() also accepts digits such as "²", which int() refuses
    if declared.isascii() and declared.isdigit() and int(declared) > limit:
        raise GatewayRejection(413, "request too large")
    received = bytearray()
    async for chunk in request.stream():
        received += chunk
        if len(received) > limit:
            raise GatewayRejection(413, "request too large")
    return json.loads(bytes(received))


def _b64(raw: bytes) -> str:
    return base64.urlsafe_b64encode(raw).decode().rstrip("=")


def _unb64(text: str) -> bytes:
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))
