# AI Chat Gateway

A browser-facing proxy so a chat widget never holds a SignalWire API token.

## The problem

A chat widget runs in a page. To reach the AI Chat service it needs
`project_id:api_token`, and that token carries the whole project. Put it in
JavaScript and every visitor can read it, run up turns on your project, and
each of those turns bills you.

## The shape

The gateway sits between the browser and the chat service, so only it ever holds the project token:

```
browser --(publishable key)--> your app --(project:token)--> chat service
```

The widget learns exactly two things: the gateway's URL and a publishable key.
Not the project, not the space, not the token, and not which agent config runs:
the gateway injects `config_url` itself, so a key can only ever reach the one
script it was issued for.

If you already run an agent, you already run the server this mounts on.

## Quick start

Create the gateway and mount it on your agent's app:

```python
from signalwire.ai_chat import ChatGateway

gateway = ChatGateway(
    config_url="https://my-agent.example.com/swml",   # the one script this key reaches
    key="pk_live_...",                                # what the widget carries
    allowed_origins=["https://shop.example.com"],     # localhost is always allowed
)

agent.get_app().include_router(gateway.router(), prefix="/chat")
```

Credentials come from `SIGNALWIRE_PROJECT_ID` / `SIGNALWIRE_API_TOKEN` /
`SIGNALWIRE_SPACE`, the same as `AIChatClient`. Pass `client=` to supply your
own.

It mounts on any FastAPI app, not only an agent:

<!-- snippet: no-run illustrative fragment (references `gateway` established in the surrounding prose, and needs `from fastapi import FastAPI`) -->
```python
app = FastAPI()
app.include_router(gateway.router(), prefix="/chat")
```

## The wire

One endpoint. `POST {prefix}/` with the key in `Authorization: Bearer`.

**First message:** there's no handle yet, so the gateway mints a conversation:

```http
POST /chat/
Authorization: Bearer pk_live_...
{"message": "hello"}
```

The response carries the new handle in a header:

```http
200 OK
X-Chat-Handle: eyJ...abc.def...

{"jsonrpc": "2.0", "result": {"response": "Hi! How can I help?"}, "id": "req-1"}
```

Keep `X-Chat-Handle` and send it on every subsequent message:

```http
POST /chat/
{"handle": "eyJ...abc.def...", "message": "where is my order?"}
```

**Ending:**

```http
POST /chat/
{"method": "end", "handle": "eyJ...abc.def..."}
```

The gateway confirms with:

```json
{"status": "ended"}
```

Two notes on the response body:

- **It is the service's JSON-RPC envelope, relayed verbatim.** A failed turn
  arrives as `{"error": {"code": ..., "message": ...}}` under **HTTP 200**: the
  service commits `200` before the turn's outcome is known. Check for `error`
  in the body, not the status code.
- **It may begin with whitespace.** See [Streaming](#streaming).

**Opening without speaking:** `start` creates the conversation so the agent
greets first, which is what a widget wants before the visitor has typed:

```http
POST /chat/
{"method": "start"}
```

The gateway creates the conversation and returns its greeting:

```json
{"greeting": "Hi! How can I help?", "status": "created", "timeout": 3600}
```

**Replaying after a reload:** `log` returns the dialogue for the handle's
conversation, and enough to restart a client-side idle clock:

```http
POST /chat/
{"method": "log", "handle": "eyJ...abc.def..."}
```

The response carries the dialogue and the three fields described next:

```json
{
  "messages": [
    {"role": "assistant", "content": "Hi! How can I help?", "timestamp": 1786258737.147},
    {"role": "user", "content": "where is my order?", "timestamp": 1786258812.004}
  ],
  "timeout": 3600,
  "last_activity": 1786258812.004
}
```

`messages` is user and assistant turns only. The system prompt and the tool
traffic never leave the gateway. Three fields exist for one reason, which is
that **a browser cannot discover when its conversation dies**: the JSON-RPC
result carries no deadline and no server clock.

- `timeout`: the `conversation_timeout` this gateway sets on create, so the
  number lives in one place instead of being configured into the page too.
- `last_activity`: epoch seconds of the newest turn, so a reload resumes the
  idle clock instead of restarting it. A tab closed for 55 minutes of a
  60-minute timeout should have five minutes left, not sixty.
- per-message `timestamp`: so a restored transcript shows when each message
  was actually sent, rather than stamping all of them with the reload.

All times are epoch **seconds**; the service stores microseconds and the
gateway converts. A slip here is silent: a microsecond value reads as a date
in the far future and the conversation never appears to age.

`start`, `chat`, `log` and `end` are the whole surface. Anything else is a
`400`.

**When the service refuses:** `start`, `log` and `end` answer with the
gateway's own JSON when the chat service refuses them, so the page can act on
the status:

| status | body | when |
|---|---|---|
| `404` | `{"error": "conversation not found"}` | the handle's conversation expired or was removed: drop the stored handle and start a new conversation |
| `429` | `{"error": "rate limited"}` | the project or conversation hit a rate limit |
| `409` | `{"error": "chat in progress"}` | another message is still being answered |
| `502` | `{"error": "chat service error"}` | any other refusal |
| `502` | `{"error": "chat service unavailable"}` | the gateway can't reach the service, for `chat` too |

`end` on a conversation that's already gone answers `{"status": "ended"}`.
A `chat` turn's own failure stays in the relayed body under `200`, as above.

The gateway logs each of these with the conversation id (never the handle)
and how long the service took, and warns when the service hasn't started
answering after 5 seconds (`SLOW_UPSTREAM_SECONDS`). The service starts its
response within a second or two, so a page that times out with no such line
in the log never reached the gateway.

## Telling the agent about the page

`start` and `chat` accept one optional field the gateway forwards rather than
overwrites: the page context, as `userVariables`, the name a voice call uses,
or `user_meta_data`. Given both, their keys are merged and `userVariables`
wins. The gateway forwards it as `user_meta_data`.

```http
POST /chat/
{"method": "start",
 "userVariables": {"metadata": {"page": {"title": "Pricing",
                                         "url": "https://shop.example.com/pricing"}}}}
```

It arrives at your agent's config endpoint as `vars.userVariables`, where a
voice call's user variables are, so `user_variables(body_params)` reads both;
and, under chat's older name, as `params.user_meta_data`:

```json
{
  "conversation_type": "chat",
  "conversation_id": "chat-QGw3...",
  "call_id": "chat-QGw3...",
  "params": {
    "id": "chat-QGw3...",
    "config_url": "https://my-agent.example.com/swml",
    "user_meta_data": {"metadata": {"page": {"title": "Pricing", "…": "…"}}}
  },
  "vars": {
    "userVariables": {"metadata": {"page": {"title": "Pricing", "…": "…"}}}
  }
}
```

so a chat agent can tailor its greeting the way a voice agent already does
from dial-time `userVariables`. Send the same structure on both and one parse
serves both transports. `@signalwire/address-widget` does exactly that.

**It is read only when the conversation is created.** That is the `start`
call, or whichever `chat` auto-creates when nothing was started. An open
conversation does not re-fetch its config, so metadata on later turns is
accepted and goes nowhere. Send it on every call regardless, since that is
what guarantees the creating one carries it, but design for a snapshot taken
at the greeting, not a feed of where the visitor is now.

**It is browser-authored.** The gateway bounds it (8 KiB serialized, `413`
past that; `400` if it is not an object) and keeps it nested under its own
key, so it cannot displace the conversation id or the `config_url` the gateway
owns. It cannot vouch for the contents. Treat it as a visitor's claim about
themselves, including that a page can put text in it aimed at your prompt.

## What a stolen key can do

Design for this, because a publishable key is public by definition.

**It cannot read anything.** `chat_log` is not exposed, and conversation
handles are HMAC-signed by the gateway, so ids cannot be guessed or
enumerated: a caller can only present handles the gateway issued.

**It can talk, and talking costs money.** That is the real exposure, which is
why the caps are the primary control rather than a nicety:

| | default | bounds |
|---|---|---|
| `max_new_conversations` | 60 / minute | how many conversations can exist |
| `max_turns` | 200 / conversation | how long each one runs |

The first is the one that matters most. A leaked key does not hammer a single
conversation: it mints thousands of one-turn ones, and **every one of those
bills its opening turn**. Rate-limiting turns alone would not catch that.

Counters live in the serving process. Behind several replicas each keeps its
own, so the effective cap multiplies by replica count. Set them with that in
mind, or put a shared limiter in front.

## Size limits

Whoever holds the key chooses how large each request is, so the gateway
bounds every part of it and answers `413` past the limit:

| limit | constant in `signalwire.ai_chat.gateway` | when it is checked |
|---|---|---|
| 64 KiB request body | `MAX_REQUEST_BODY_BYTES` | before the body is parsed |
| 8 KiB chat message, UTF-8 | `MAX_MESSAGE_BYTES` | before a conversation is minted or a turn charged |
| 8 KiB `user_meta_data`, serialized | `MAX_USER_METADATA_BYTES` | before a conversation is minted |

The body limit leaves room for a full message and a full metadata bag, even
when JSON escaping triples the size of non-ASCII text. A body sent without a
`Content-Length` is counted as it arrives and dropped once it passes the
limit. The error names the limit that was hit: `request too large`,
`message too large` or `user_meta_data too large`.

`HandoffRouter` applies the same limits to its routes. `/handoff`,
`/escalate` and `/say` refuse a body over 64 KiB, and `/say` refuses text
over 8 KiB. Both checks come before the nonce is looked up, so the answer
says nothing about whether a nonce is live.

## Origins

`allowed_origins` is a list; **localhost is always allowed** so local
development works unconfigured, and anything else must be listed, so nothing
ships open by accident.

Be clear-eyed about what this buys. It stops a key pasted into someone else's
page, because a browser sends their origin and the gateway refuses it. It does
not stop anyone using curl, who omits the header. Treat it as leak
containment, not access control: the caps in
[What a Stolen Key Can Do](#what-a-stolen-key-can-do) are what actually bound
your exposure.

The same list drives CORS: allowed origins get `Access-Control-Allow-Origin`,
`Access-Control-Expose-Headers: X-Chat-Handle`, and a preflight response.

## Handles

Signed with an HMAC secret, carrying the conversation id and an expiry
(`handle_ttl`, 24h by default).

Set `secret=` (or `SIGNALWIRE_CHAT_GATEWAY_SECRET`) explicitly if you run more
than one replica or restart often. A random per-process secret means
outstanding handles stop working on restart, and a handle minted by one
replica is refused by another.

Dropping `chat_log` is a deliberate trade: the widget cannot rehydrate a
transcript after a page refresh. Keep it client-side, or start fresh.

## Streaming

The gateway relays the response body **unbuffered**.

The chat service pads a slow turn with keepalive whitespace so intermediaries
do not sever the connection mid-turn. That padding is valid JSON leading
whitespace, so `JSON.parse` is unaffected, but only if the relay forwards
bytes instead of decoding them. A gateway that awaited the whole body would
swallow the padding and recreate the very timeout it exists to prevent, this
time inside your own stack where nobody thinks to look.

This is why a newly minted handle comes back in a **header**: headers are sent
before the body, so the widget gets its handle immediately without anything
waiting on the turn to finish.

If you put your own proxy in front of the gateway, make sure it does not
buffer either.

## Rotating a key

There is no expiry on the key itself: publishable keys live in static pages,
and a TTL means the widget silently dies at some point. Rotate on demand
instead: construct the gateway with a new `key` and redeploy. Change `secret`
at the same time if you want outstanding handles invalidated too.

## Reference

The constructor accepts these keyword-only parameters:

<!-- snippet: no-compile signature-illustration -->
```python
ChatGateway(
    *,
    config_url: str,                       # required; what the key is scoped to
    key: str | None = None,                # SIGNALWIRE_CHAT_GATEWAY_KEY, else generated
    allowed_origins: list[str] = (),       # localhost always allowed
    client: AIChatClient | None = None,    # built from env if omitted
    secret: bytes | str | None = None,     # SIGNALWIRE_CHAT_GATEWAY_SECRET, else random
    handle_ttl: int = 86400,
    conversation_timeout: int | None = None,   # idle seconds; None -> service default (3600)
    max_new_conversations: int = 60,
    max_turns: int = 200,
    window_seconds: int = 60,
)
```

| method | purpose |
|---|---|
| `router()` | `APIRouter` to `include_router` |
| `mint_handle(conversation_id=None)` | issue a signed handle server-side |
| `read_handle(handle)` | conversation id, or raise `GatewayRejection` |
| `prepare(body, *, origin, key)` | validate and build the upstream call: the framework-agnostic core, if you are not using FastAPI |
| `close()` | close the client, if the gateway built it |
| `visible_messages(messages)` | dialogue only: role, content, timestamp |
| `last_activity(messages)` | epoch seconds of the newest turn, or `None` |
| `effective_timeout` | the idle timeout reported to clients; never `None` |

`GatewayRejection` carries `.status` and `.reason`. Reasons are deliberately
coarse: anything finer would let a caller map the caps and the allowlist by
probing.
