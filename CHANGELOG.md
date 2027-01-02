# Changelog

## [3.21.0] - 2027-01-01

### Added
- Retrieval aliases. A chunk with `"retrieval_alias": true` in its metadata is
  matched but not returned: search returns its document's best chunk for the
  query in its place, unchanged, with the alias's text as `matched_via` in
  its metadata and the higher of the two scores (with the chunk's
  `rank_weight` applied). Aliases are short chunks in the words people use
  for a page that the page doesn't use. Several aliases for one page bring it
  back once. An alias is returned as it is when no other chunk of its
  document can be found that the query may return. A backend object can
  resolve aliases to chunks outside the candidates with an optional
  `fetch_best_chunks` method. JSON quoted in a chunk's text doesn't mark it
  as an alias.
- pgvector collections get an index on `filename` when they're built, which
  the alias lookup uses for a page identified only by its file. In a
  collection built earlier, such a page resolves only among the candidates
  until the collection is rebuilt.

### Fixed
- On `.swsearch` (sqlite) indexes, search ignored a chunk's own metadata when
  ranking: `rank_weight` had no effect, and every chunk of a JSON file counted
  as one document whatever its `document`, `url` or `source`, so the file's
  documents pushed each other down the results. Both work as documented now,
  as they did on pgvector.
- Search could return one result twice and drop another. When the top
  results came from fewer than three documents, a result from another
  document replaced one of them but also stayed further down, and the one it
  replaced was lost. They now swap places.

## [3.20.1] - 2027-01-01

### Fixed
- The `SwaigRequest.tool_call_id` description named parts of the platform's
  build. It now describes what a webhook sees: the id the platform makes for
  Gemini, and the same id on a retry after a failed connection or a 5xx.

## [3.20.0] - 2027-01-01

### Deprecated
- `FunctionResult.wait_for_user(timeout=)`. The number was documented as
  seconds but is a count of turns: each caller turn lowers it by one, as does
  a silence that runs out `attention_timeout`, and the agent waits only while
  it is 1, so `timeout=30` didn't wait at the time but 29 turns later. It is
  still sent as given, with a `DeprecationWarning`. Use `enabled=True` (the
  same as `1`) or `answer_first=True` (the same as `2`); how long the agent
  waits is the `attention_timeout` AI param.

### Fixed
- `wait_for_user(enabled=False)` sent `false`, which the platform ignores, so
  it didn't cancel a wait an earlier result set. It sends `0`, which does.
- `wait_for_user()`'s documentation: the agent waits for the caller up to
  `attention_timeout` and then takes its turn (before the caller's first words,
  up to `outbound_attention_timeout`, and the call ends); `answer_first` starts
  the wait after the caller's next turn, not before the greeting.
- `CallSimulator.waiting_for_user` counts caller turns as the platform does:
  `"answer_first"` and numbers wait once the count reaches 1, `false` no longer
  cancels a wait, and true strings and fractional numbers are read as the
  platform reads them. A call starts waiting when its params say so: the
  `wait_for_user` param, an outbound `direction`, or `speak_when_spoken_to`.

## [3.19.2] - 2026-12-31

### Fixed
- `parse_post_prompt_data()` turned a summary that was JSON but not an object
  into Python's rendering of the value: `["a"]` became `"['a']"`, `true`
  became `"True"` and `null` became `"None"`. A list, number or boolean is now
  kept as the text the model wrote, without its code fence, and `null` gives
  `{}`, as for no summary. A JSON string is still its value.

## [3.19.1] - 2026-12-30

### Changed
- The AI chat gateway takes the page context a widget sends as
  `userVariables`, the name a voice call uses, as well as `user_meta_data`.
  Given both, their keys are merged and `userVariables` wins. The result has
  the same checks (an object, at most 8 KiB serialized) and is forwarded as
  `user_meta_data`.
- A chat conversation's SWML request carries the visitor's data as
  `vars.userVariables`, where a voice call's are, so `user_variables()` serves
  both; the gateway docs show it. The post-prompt module's notes on how voice
  and chat payloads differ cover chat's voice-named fields: `raw_call_log`,
  `SWMLVars.userVariables` and `post_prompt_data.parsed`.
- With AnyIO 4.17, a request cancelled while a synchronous tool handler or
  callback runs in its worker thread waits for it to finish, and the
  handler's context-variable changes then apply to the request, as they would
  had it run inline. Before 4.17 the request stops waiting at once, and they
  don't. The tests check that rule under either version, and pass AnyIO 4.17's
  types to mypy.

### Fixed
- `parse_post_prompt_data()` returned `{"substituted": ...}` as the summary
  when `post_prompt_data` held `substituted` and nothing parsed, as for a prose
  answer. The prose is the summary, as `{"summary": ...}`.

## [3.19.0] - 2026-12-24

### Added
- `AgentBase.set_status_callback(status_url, status_events)` sends an inbound
  call's states (`created`, `ringing`, `answered`, `ending`, `ended`) to a URL,
  as `dial`'s status callback does for an outbound call: the agent's document
  starts with the `set_status_callback` verb, before the answer, so it can
  send `ringing` and `answered`. `add_pre_answer_verb()` takes the verb too.
- RELAY's `Call.set_status_callback(status_url, status_events)` and REST's
  `client.calling.set_status_callback(call_id, ...)` do the same for a call
  you control.
- The agent setter and the RELAY method check the URL (http or https,
  printable ASCII, at most 8192 bytes) and the states (any case) as the
  platform does, and raise `ValueError` for a mistake. The REST command sends
  what it's given: the platform answers 200 and reports a refusal later as a
  `calling.error` event.

### Fixed
- `PromptObjectModel.from_json()` and `from_yaml()` raise `ValueError` for a
  section that isn't an object; they raised a `TypeError` partway through.
- The code type-checks under mypy 2.5, which CI now installs.

## [3.18.4] - 2026-12-13

### Fixed
- A pgvector search could miss a close match: an HNSW index search explored
  at least 200 candidates, and at that, on a 25,000-row collection, the best
  match fell out of the top 30 for about 2% of queries. It explores at least
  600, for a few milliseconds more, and `SIGNALWIRE_SEARCH_HNSW_EF_SEARCH`
  sets that floor for a deployment.
- A pgvector search for 56 results or more failed: it asked for more HNSW
  candidates than pgvector accepts, and the search service answered with no
  results under HTTP 200, logging the error. It now asks for at most 1000.

## [3.18.3] - 2026-12-11

### Fixed
- `ai_sidecar` takes one leg as well as both: `direction` may be
  `["remote-caller"]`, `["local-caller"]` or both, the default. On one leg,
  the sidecar hears only that side, and every final transcript from it starts
  a turn, so a sidecar can listen to the agent alone. The SDK's schema
  refused one leg with a `SchemaValidationError`; it still refuses an empty
  list or a repeated leg.

## [3.18.2] - 2026-12-04

### Changed
- The AI chat gateway logs each answer it gives for a chat service that
  refused or couldn't be reached, with the conversation id (never the
  handle), the method and how long the service took, and warns when the
  service hasn't started answering after 5 seconds
  (`SLOW_UPSTREAM_SECONDS`). A page that times out with no such line in the
  log never reached the gateway.

## [3.18.1] - 2026-12-04

### Fixed
- The AI chat gateway answered a `log`, `start` or `end` the chat service
  refused with a 500. A page reopening a stored handle whose conversation had
  expired got one. It now answers `404 {"error": "conversation not found"}`
  for a conversation that's gone, so the page can start a new one; `429` for
  a rate limit; `409` for a turn still running; and `502` for any other
  refusal. `end` on a conversation that's already gone answers
  `{"status": "ended"}`.
- A chat service the gateway can't reach is a `502`
  `{"error": "chat service unavailable"}`, `chat` included: the gateway opens
  the service's response before it answers, where a `chat` used to answer 200
  and break off.

## [3.18.0] - 2026-12-01

### Fixed
- `toggle_functions()` and `set_metadata()` reached no other tool of the
  agent. The platform scopes both by each tool's `meta_data_token`, and a
  tool without one gets a token from its URL, which carries a token of its
  own for each SDK tool. An agent's tools, DataMap tools included, now share
  one `meta_data_token`, stable for the agent, so a tool's toggle turns its
  other tools on and off and they share metadata. A tool's own
  `meta_data_token=` still wins.
- A classic `(args, raw_data)` tool handler with `dict[str, Any]` hints, in a
  module with `from __future__ import annotations`, was taken for a typed
  tool whose parameters are `args` and `raw_data`, and failed when called.

### Changed
- `CallSimulator` scopes toggles and metadata as the platform does: a toggle
  reaches only the tools that share the calling tool's `meta_data_token`;
  each tool request carries its token's `meta_data` and the token; a tool's
  own `meta_data` starts its token's; and a toggle's `active` may be a number
  of calls, which a call that runs spends.

## [3.17.1] - 2026-11-27

### Fixed
- Building an index with sentence-transformers 6 warned that
  `get_sentence_embedding_dimension()` has been renamed, and would break once
  the old name is removed. The index builder asks for the embedding width
  with `get_embedding_dimension()` where the model has it, and the older
  name otherwise.

## [3.17.0] - 2026-11-25

### Added
- `SearchEngine(backend=obj)` ranks candidates from your own storage, with
  the same scoring as the sqlite and pgvector backends: any object with the
  members of the `SearchBackend` protocol (`config`, `fetch_candidates()`,
  `get_stats()`), exported from `signalwire.search`.
- `DocumentProcessor.extract_units(path)` gives a file's text as units, each
  with an anchor saying where it came from: a PDF page, a Word paragraph or
  table with its headings, a slide, an HTML section with its headings, an
  Excel sheet and row, a CSV or TSV row, a JSON Pointer, a JSON Lines line.
- `extract_text()` reads CSV and TSV files as rows labelled with their
  headers, and JSON and JSON Lines files as `key.path: value` lines.
- `DocumentProcessor.parse_json_chunks(content)` reads a JSON chunk file's
  entries as written, checked against the format, without chunking them.
- `DocumentProcessor(model_name=...)` and `DocumentProcessor(model=...)`: the
  semantic strategy compares sentences with that model, or with one you
  already hold. `IndexBuilder` passes its own model's name.
- `signalwire.search.download_nltk_data()`, `missing_nltk_data()` and
  `sw-search download-nltk` fetch, or list, the NLTK data search uses.

### Changed
- Search never downloads NLTK data while it runs. Importing the query or
  document processor used to download whatever was missing. Fetch it once,
  when you set up a machine or build an image, with `sw-search download-nltk`;
  `sw-search` building and searching fetch what's missing, and say so.
  Without the data, search falls back to simpler sentence splitting and query
  processing and logs once what's missing. Only NLTK 3.9's formats are used
  (`punkt_tab`, `averaged_perceptron_tagger_eng`, `wordnet`, `stopwords`),
  not the pickled `punkt` and `averaged_perceptron_tagger`, and the search
  extras need `nltk>=3.9`.
- The `json` strategy raises `ChunkFormatError` (a `ValueError`, exported
  from `signalwire.search`) for a `.json` file outside the chunk format,
  naming the first entry that's wrong, and `sw-search` skips the file. It
  used to skip bad entries, or chunk the whole file as plain text. In a build
  that mixes other files with JSON, those are chunked by sentences. A
  subsection's inherited heading is cut to 200 characters, and their total
  is limited.
- Text extraction changes the text of existing indexes:
  - A PDF has one entry per page, `""` for a page without text, so pages keep
    their numbers, and a page that opens with "1. " keeps it.
  - A Word document includes its tables, in place, a line per row.
  - A slide includes grouped shapes, tables and its speaker notes.
  - HTML leaves out navigation, headers and footers.
  - An Excel workbook comes back as a row per entry, labelled with its sheet
    and headers, instead of one string of cells; merged values repeat into
    their rows, and a formula that was never calculated keeps its text.
  - Under the `markdown` strategy, a Word document, a slide and an HTML page
    come back as Markdown, with headings, lists and tables.
- Chunking:
  - The paragraph strategy splits a list into its entries; a Word document
    used to be one chunk. `min_chunk_size` merges short paragraphs forward,
    as it does markdown sections.
  - The page strategy keeps each page's own number.
  - Every other strategy leaves an empty page or slide out of the text it
    joins, still with newlines.
  - The semantic strategy uses the index's model; it always used
    all-mpnet-base-v2. Where no model loads, it still falls back to sentence
    chunks, whose metadata's `chunk_method` says `sentence_based`.

### Fixed
- `max_sentences_per_chunk=1` raised, as did the document-aware path on text
  with sentences longer than `chunk_size` words. The constructor refuses a
  sentence window under 1 and a sliding overlap that isn't less than the
  chunk size.
- A JSON chunk's top-level `section`, where `sw-search --output-format json`
  writes it, is read back; it was replaced with "Section N".
- Word and PowerPoint files that libmagic reports only as a zip container
  are read by their extension.
- A `rank_weight` below 1 promoted a chunk whose score was negative (a
  vector match below 0, with no similarity threshold), since multiplying
  moved it toward 0. A negative score is now divided by the weight.

## [3.16.0] - 2026-11-24

### Added
- `DocumentProcessor.extract_text(path)` reads a file by its type, as the
  index builder does, and raises `DocumentExtractionError` (exported from
  `signalwire.search`) when it can't: a type it doesn't support, a library
  the type needs that isn't installed, or a read that fails. The older
  `_extract_text_from_file()` still returns the error as a JSON string.
- `create_chunks()` is typed to take the list `extract_text()` gives for a
  PDF, Word document or PowerPoint deck, which it always accepted. The
  `json` and `markdown` strategies join the list into one text.

### Fixed
- HTML and RTF files reach their extractors. The type check took any
  `text/*` type as plain text first, so `text/html`, and RTF where
  python-magic reports `text/rtf`, were read as written: `sw-search`
  indexed an HTML page with its tags and scripts, and an RTF file with its
  control words.
- HTML's text leaves out its scripts and styles.

## [3.15.3] - 2026-11-23

### Added
- `signalwire.operations` exports `RECORD`, `RECORD_KEYS` and
  `RECORD_VERSION`, importable before only from
  `signalwire.operations.record`.

### Fixed
- `sw-search search` drops the terms an index was built to drop from
  queries (`--query-stopwords`), as an agent's search does, so it ranks
  results as the agent will.
- Docs and docstrings that disagreed with the code:
  - A gather's preamble is sent with every question, in the Contexts and
    Steps Guide's "How It Works Internally" and `set_gather_info()`'s
    docstring.
  - `steps_offering()`'s parameter is `function`.
  - `set_multilingual()` sends its config as given, without the voice
    checks of the other voice methods.
  - `Dialer` takes `swml=` in place of `url=`, and exactly one of them.
  - A deprecated prefab's `DeprecationWarning` shows by default only in
    `__main__` and under pytest.
  - `rank_weight` counts when it's greater than 0 and at most 1.
  - The record's key is the service's `namespace` when it has one.
  - `pay()` documents `ai_response`.
  - The `sw-search` man page has `--query-stopwords`.

## [3.15.2] - 2026-11-22

### Fixed
- A tool's arguments are checked against its parameters with jsonschema-rs
  again. The SDK still used the `JSONSchema` class, which jsonschema-rs no
  longer has, so the check fell back to jsonschema, or was skipped where
  jsonschema isn't installed, and the warning for arguments that don't match
  went with it. Both validators give the same messages.

## [3.15.1] - 2026-11-21

### Changed
- The docs for `set_agent_voice()` and `set_fallback_voice()` drop their
  note on platform releases, and earlier entries here drop the platform
  commits they cited. Docstrings, comments, tests, the bundled SWML schema's
  descriptions and the generated SWAIG types no longer cite the platform's
  source.
- A test pins what an agent with no voice settings renders, as it always
  has: a voice given as one string is still sent as its voice, engine and
  model, and numeric params are still numbers.

## [3.15.0] - 2026-11-21

### Added
- `set_agent_voice()` sets the agent's own voice (the AI verb's `voice`),
  for a language with none of its own, and `set_fallback_voice()` the
  voices tried once a language's or the agent's have all failed, before
  the platform's own last resort (`fallback_voice`). Each takes one voice
  or a list of up to 8.

## [3.14.0] - 2026-11-21

### Added
- Gather questions the platform says itself: `set_gather_info(say_questions=True)`
  has the platform say each question word for word when the gather reaches
  it, the model being told the caller was just asked it; the answer still
  goes through `gather_submit`. A question's `say=` overrides it. A
  realtime model asks every question itself, and a platform build without
  it ignores the setting and the model asks.

### Changed
- The generated REST, RELAY, SWML and SWAIG types carry the specs'
  descriptions as their module and field docstrings, so an editor shows
  what each field means.
- The generated `SWMLBuilder` methods for verbs whose body isn't an object
  are typed as the platform takes them: `cond()` a list of conditions,
  `sleep()` a number of milliseconds, a SWML variable or an object,
  `unset()` a name or a list of names, and `return_()` any value (#151,
  #152, #153, #154). `send_sms()` is typed as one of the SMS bodies the
  spec allows. The runtime methods took these bodies already.
- In the generated types' unions, `None` comes last.

## [3.13.1] - 2026-11-21

### Added
- `SwaigRequest` types `tool_call_id`, the id of the model's tool call that
  a SWAIG request carries, the same on a request the platform sends again.

## [3.13.0] - 2026-11-20

### Added
- `signalwire.operations`: an agent written as what it can do for a caller.
  Each operation is a class with `Field`s, a docstring the model reads, and
  `prepare(call, fields)`, which returns a `Change` or raises `Need` or
  `Refuse`. The SDK generates the tools, steps, gates and the call's record
  in `global_data`, and runs every change the same way: read back, one yes,
  the writes, the record. A request made while another change waits is
  combined with it, set aside, or refused by per-operation hooks.
  `ServiceAgent` is the prefab; `Operations(...).install(agent)` puts it on
  any `AgentBase`, adding to the agent's own prompt sections, steps and
  initial step rather than replacing them. Nothing about the call is
  assumed: money is exact, in the currency each change or the service gives
  (`currency=`, `format_money`, `CURRENCIES`, `money_format=`); the medium is
  given (`medium=`) or found on each call's first request; every generated
  string has a key in `DEFAULT_WORDING` that `wording=` replaces; the rules
  change by key; and `namespace=` names everything a service generates, so
  two can share an agent. The record carries a version (`v`). See
  docs/operations.md.
- `signalwire.operations.infobot`: `InfoBotKnowledge` answers from a corpus
  with a search you supply (sync or async) and your own ranking and
  grounding rules, and can take a caller's details for a follow-up;
  `Continuity` carries a conversation between voice and chat; and
  `say_into_call` speaks on a live call through the REST API.
- Task packs for `signalwire.operations`, against your own backend given as
  functions: `Appointments` (find open times, book, move and cancel, with
  every date said by your calendar), `Messages` (take a message, read back,
  with the caller's number offered for them to agree to) and `Payments` (a
  card payment the model never hears: the amount comes from your `charge`
  function, the platform's pay verb takes the card, and the outcome is read
  from what the platform recorded). `Change.then` tells the model what to do
  once a change is made, for one whose effect comes after the tool's result.
- `FrontDeskAgent` and `PersonalAssistantAgent` in `signalwire.prefabs`: a
  business's front desk (departments with opening hours, appointments,
  messages, answers from documents) and an assistant for one person, who
  screens callers and puts them through with a whisper the person accepts
  with a key, and otherwise takes a message or books time.
- `signalwire.operations.outbound.Dialer` places an outbound call to an
  agent only once every check passes (`consented`, `calling_hours` read on
  the callee's own clock, or your own), and otherwise raises `NotPlaced`
  with the reason and makes no request.
- Fallback voices: a voice can be a list of up to 8 in the
  `engine.voice:model` form, the first speaking and the rest tried in order
  when it fails, in `add_language()`, `FunctionResult.change_voice()` and
  `set_multilingual()`'s languages. `set_default_voice()` sets the SWML
  variable `default_voice` before the AI verb, for every voice the agent
  leaves out, by language. `CallingErrorEvent` types a voice failure's
  fields: the voice that failed and why, the one that took over
  (`fallback_index`, `fallback_source`), and `fatal`.
- Durations: `set_end_of_speech_timeout()`, `set_speech_event_timeout()` and
  `hold()`'s timeout take strings such as `"1.5s"`, `"500ms"` or `"2m"`, as
  the AI params counted in milliseconds and `hard_stop_time` do.
- `CallSimulator(request_fields=...)` adds fields such as `caller_id_num` to
  every tool request, as the platform sends them for a call.

### Deprecated
- `ConciergeAgent`, whose availability check answers yes for any listed
  service with no calendar behind it; use `FrontDeskAgent` with
  `Appointments` and `InfoBotKnowledge`. `ReceptionistAgent`; use
  `FrontDeskAgent`. `FAQBotAgent`; use `InfoBotKnowledge`. Each still works,
  and warns when it's made.

### Changed
- A vouched tool's `data_supplied_by_user` argument now asks the model
  whether the user gave the details the call needs themselves. It asked
  whether every other argument was what the user said, and a model answered
  that honestly with false for a tool whose arguments include an id it had
  looked up, such as an order's, so the tool was refused again and again.

## [3.12.2] - 2026-11-18

### Fixed
- After one refused yes, an agent built on `Proposal` couldn't chain tool
  calls for the rest of the call. The confirm gates' refusal sets
  `back_to_back_functions(False)`, so the model answers in words, and the
  platform keeps that setting for the call. Every later tool result then had
  to be followed by words, a lookup included. `Proposal.propose()`,
  `ask_again()` and `complete()` now turn chaining back on (`"forever"`, the
  call's default). An agent that sets `back_to_back_functions` itself should
  know they do. The `back_to_back_functions()` docs say an `on_fail` setting
  lasts for the call. Found by the benchmark runs.


## [3.12.1] - 2026-11-18

### Fixed
- `Proposal.propose()` and `ask_again()` record the proposal's
  `semantic_state` before the read-back, in an action object of its own. They
  put both in one object, `say` first. When the caller talked over the
  read-back, the platform skipped the rest of the result's actions, the state
  was never recorded, and the confirm gates judged the caller's yes against
  the previous read-back. The read-back is still the proposal's first turn:
  the platform dates a proposal from the start of the result's action list,
  and older releases from the start of the state's own object. The docs for
  `set_semantic_state()` give the same rule. Found by the benchmark runs.

## [3.12.0] - 2026-11-16

### Added
- `Call.ring()` sends 180 Ringing on an inbound RELAY call without answering
  it, so an upstream carrier's post-dial-delay timer is satisfied while the
  application decides what to do. No media, no answer, no billing. Ringing
  takes control of the call, as answering does, so it can't be passed to
  another consumer afterwards (#93 by jakubkarolczyk).

### Fixed
- REST retries honour a `Retry-After` header in its HTTP-date form, such as
  `Wed, 21 Oct 2015 07:28:30 GMT`. Only the seconds form was read, so a date
  fell back to exponential backoff and could retry before the time the server
  asked for. A date in the past retries at once, and a delay that isn't a
  finite non-negative number falls back to backoff (#125 by Kayvan-Zahiri).
- `set_dynamic_config_callback()`'s docstring says it also discards callbacks
  registered with `add_per_call_config()` before it, so a subclass calling it
  silently drops what a base class registered (#177 by Len-PGH).

### Changed
- Dependencies updated: fastapi, lxml, pydantic, pytz, uvicorn, ruff 0.17,
  setuptools 84, and for the API reference mkdocs-material, mkdocstrings,
  mkdocstrings-python and pymdown-extensions 13. CI uses actions/setup-python
  v7, and its single-version jobs run Python 3.15 (#192-#195).
- The package declares its license as the SPDX expression `MIT` with its
  license file, in place of the license table and classifier that setuptools
  deprecates.

## [3.11.0] - 2026-11-16

### Added
- SWML verbs that take a string, number or array body work everywhere a verb
  is added. Before, `add_verb` and `add_verb_to_section` dropped such a body
  with only a log line, unless it was an integer `sleep` (#141). Affected
  verbs: `cond`'s conditions, `label`'s name, `unset`'s names, `sleep`'s
  duration or SWML variable, and `return`'s value.
- The verb methods on `SWMLService` and `SWMLBuilder` take the body
  positionally, as their generated declarations say: `label("start")`,
  `connect({"to": ...})`. They also take it as `config=`/`value=`, and still
  take an object's options as keywords (#142).
- `return_()` adds the `return` verb, since `return` is a Python keyword
  (#143).
- `SWMLBuilder.answer()` takes `username` and `password` (#144), and
  `SWMLBuilder.play()` takes `status_url` (#145).
- `RelayClient` reads `SIGNALWIRE_RELAY_HOST`, before `SIGNALWIRE_SPACE`,
  which it still reads for compatibility (#101).
- `AIChatClient`, and with it `ChatGateway`, accepts the space as its name or
  its hostname. Before, the hostname that `SIGNALWIRE_SPACE` holds for REST
  made it request `example.signalwire.com.signalwire.com` (#101).
- `sw-agent-init` and `sw-agent-dokku` write `SIGNALWIRE_SPACE` as the space's
  hostname, so `RestClient()` works in a scaffolded project. They also write
  `SIGNALWIRE_RELAY_HOST=relay.signalwire.com`, so RELAY doesn't take the
  space hostname (#101).

### Changed
- A verb body that doesn't fit its schema raises `SchemaValidationError`
  wherever it's added. The integer `sleep` shortcut used to skip validation;
  now a `sleep` duration must be a positive number of milliseconds or `-1`,
  and not a boolean (#149). A body that isn't a JSON value raises
  `TypeError`. `add_verb` and `add_verb_to_section` return True or raise,
  and never return False.
- `add_pre_answer_verb()`, `add_answer_verb()`, `add_post_answer_verb()` and
  `add_post_ai_verb()` check the verb when it's added, so a bad config fails
  there instead of when the SWML is rendered (#148). They take the same bodies
  `add_verb` does.
- An explicit `schema_path` that's missing or isn't valid JSON raises
  `ValueError` when the service is created, naming the path and the cause.
  Before, the service started with no SWML methods and every verb failed
  later (#146).

### Fixed
- Without jsonschema-rs or jsonschema, the fallback validator found a verb's
  required fields only when they were declared inline. It now follows `$ref`s
  and union branches, so an empty `send_sms` is refused (#150).
- SQLite search indexes score every chunk. Vector search read only the first
  10,000 rows, with no ordering, so chunks past them were never found by
  meaning. Each batch of 4,096 embeddings is now one matrix product: on
  10,000 chunks a query went from 781 ms to 7 ms (#168, PR #115 by mjerris).
- `RelayClient.dial()` and `Call.connect()` document `max_duration` in
  seconds, as the platform applies it, not minutes (#98).
- The Fabric subscriber example mints its token with the subscriber's email.
  A reference that matches no subscriber creates a new one, so minting with
  the subscriber's id left a stray subscriber on every run (#188).
- `add_post_answer_verb()`'s docstring example passed `sleep` an object the
  schema refuses; it now passes a duration.

## [3.10.3] - 2026-11-16

### Fixed
- `RelayClient` couldn't connect without `SIGNALWIRE_RELAY_CA_FILE`: it passed
  `ssl=None` to `websockets.connect()`, which websockets 15 refuses for a
  `wss://` URI, so every connection failed and retried forever. It now leaves
  the argument out unless a CA file is set, and the system trust store is
  used (#122, PR #123 by niravcodes).
- `FunctionResult.pay()` set `ai_response` before the `pay` verb ran. SWML's
  `set` expands `${pay_result}` when it runs, so the model got an empty or
  stale payment status. The inline SWML now runs `pay` first, then `set`
  (#176, PR #186 by Prasad-178). Ports that mirror the Python emission need
  the same order.

## [3.10.2] - 2026-11-16

### Fixed
- `CallSimulator` puts an end step's text after its context's prompt, as for
  every other step. The platform once joined them the other way, with a
  stray slash.

## [3.10.1] - 2026-11-15

### Fixed
- The docs for `refresh_step()`, `Step.set_text()` and `RequestList` still
  said a step's text is expanded only once, on entry, which 3.10.0's own
  history section contradicts. Current platform releases
  expand it again before a request when a value it reads changes;
  `refresh_step()` is for earlier releases and realtime models, which keep
  the values from entry. Reported by the TypeScript port.
- `CallSimulator` against the platform, found by the TypeScript port's
  differential test:
  - An end step took its history mode's pass. The platform runs none there,
    since steps end, so `hide` on an end step no longer takes the caller's
    earlier words. The end step's text goes in ahead of its context's prompt,
    as the platform builds it.
  - A step with a reset showed its text. The platform runs the reset in its
    place: a new context, or a consolidation into a summary. The simulator
    doesn't model either, so `model_view()` and `gate_conversation()` raise
    `NotImplementedError` once the call has entered such a step.
  - Unsetting `semantic_state` (`remove_global_data("semantic_state")`) kept
    the proposal; it now leaves none, so gates judge the window.
  - A change of `semantic_state` is detected as the platform does, on the
    printed JSON: another key order, or `true` in place of `1`, is a new
    proposal.
- `Step.set_history()` said a `post_process` change keeps nothing; it keeps
  its call and everything stored from it on. It also says an end step takes
  no history pass, as the Contexts and Steps Guide does.

## [3.10.0] - 2026-11-15

### Added
- History mode `"spoken"` for a step or context: earlier step instructions,
  and every earlier tool call, tool result and turn-scoped system note, leave
  the model's context for the rest of the call, while every spoken turn stays.
  Use it at a stage boundary where the caller's earlier requests must stay but
  the finished stage's tool results shouldn't. A platform release without it
  treats the value as `"default"`.
- History modes `"hide"` and `"isolate"`, like `"spoken"`, keep the exchange
  that entered the step: the call whose action changed it, its result, notes
  and say. A step entered from a tool kept nothing of it before, not even the
  read-back the caller just heard. This is the platform's change; the SDK's docs and `CallSimulator` follow it.
- `CallSimulator.model_view()` gives the entries the model gets now, after
  each step's history mode, and `CallSimulator.gate_conversation(gate)` the
  dialogue a semantic gate judges: the same spoken turns, by its window,
  proposal or mark. The simulator now logs each step's injected instructions
  and each result's tool prompt, sets a proposal or mark as of the start of
  the result's action list, and gives the model a result's `say` after the call's
  result and notes, held to the next caller or agent turn, as the platform
  does.
- The Contexts and Steps Guide has a section on history between steps: what
  each mode removes, and which to use at a stage boundary. It also covers the
  platform's other history changes in the same release: a
  consolidation's summary stays under `hide` and `spoken`; consolidation and
  the sliding window keep the current step's instructions; and the step's
  text is expanded again, in place, when a value it reads changes.

### Changed
- `CallSimulator` runs a `post_process` result's actions after the model's
  reply to it, at the next `agent_says()`, as the platform does; a newer such
  result replaces actions still waiting. They ran at once before, so a test
  that checks a `post_process` hangup or step change right after the call now
  needs the reply first. The change keeps the call and everything stored from
  it on, the reply included, under `hide`, `isolate` and `spoken` (it kept
  nothing before).
- `CallSimulator.model_view()` shows the current step's text expanded with
  the global data now, as the platform expands it again before a request;
  `call_log` keeps the text as it went in.
- A function result's proposal (`set_semantic_state`) or mark
  (`set_semantic_gate_mark`) dates from the start of the result's whole
  action list, so a `say` anywhere in the result is in the proposal's or the
  mark's dialogue, and a change anywhere in the list keeps what the list
  added, before the change too. Before it, each dated
  from its own action object, and `result.say(read_back)` followed by
  `set_semantic_state(...)` left the read-back out of the proposal's
  dialogue. The docs say so, and `CallSimulator` follows the new rule.
  `Proposal` writes both in one action object, which works on either.
- `update_settings()` documents that the platform merges the keys named into
  the current settings (before, every key not named went back to the model's default). The API reference's example no longer
  uses `end_of_speech_timeout`, which isn't a model setting.

### Fixed
- The render-time design warnings were logged again on every request when the
  agent had a per-request configuration callback: each request's copy
  deep-copied the contexts builder and with it the record of what had been
  reported. The record is now on the agent, which the copies share.

## [3.9.1] - 2026-11-14

### Fixed
- The render-time design warnings (`tool_offered_by_no_step`,
  `tool_named_but_not_offered`, `step_reset_is_terminal`,
  `context_reset_without_system_prompt`) are also raised as Python warnings.
  They went only to the SDK's logger, which is silent until logging is set up,
  so a developer rendering an agent in a script or a test never saw them. Python
  prints each once, and pytest lists them in its summary;
  `warnings.filterwarnings("ignore", message="SignalWire ")` silences them.

## [3.9.0] - 2026-11-13

### Added
- Rendering logs `tool_named_but_not_offered`, once each, when a step that lists
  its functions names a registered tool it doesn't offer: in its text, its
  criteria, its context's prompt, a gather question, or a gate's output on one
  of its tools. The model reads the name and may call a tool it doesn't have.
  `signalwire.core.contexts.named_tools()` finds the names; a one-word name
  counts only in backticks or before "(".
- `FunctionResult.no_barge_next_response()` has the next spoken reply play
  whole, with what the caller says during it held until after it.
- Rendering logs `step_reset_is_terminal` for a step with a reset, whose text
  the platform never runs, and `context_reset_without_system_prompt` for a
  context's consolidate, full_reset or user_prompt, which act only with a
  system_prompt.
- `CallSimulator(agent, check_tool_mentions=True)` raises `ToolMentionError`
  when a call's result names a tool the step it leaves the call in doesn't
  offer.

### Fixed
- The docs said a slow tool can run more than once on a retry; since 3.8.0 the
  agent answers a retry with the first attempt's result. They now say the
  record is kept per process, so with several replicas a retry that reaches
  another one runs the tool again.
- `Context.set_isolated` says what the platform does: it drops every entry but
  the base prompt, rather than the whole conversation.
- The Contexts and Steps Guide's gather question table lists
  `expected_answer`.
- The step reset methods say what the platform does (a step with a reset is
  terminal), and the guide shows their arguments. The gather preamble is sent
  with every question, not once. The `next_step` schema is rewritten when a
  step loads, not every turn.

## [3.8.0] - 2026-11-13

### Added
- Semantic gates take the platform's newer gate keys. `SemanticGate(...,
  dialogue=, history=)` sets the dialogue one gate judges, `"window"` or
  `"proposal"` and 1 to 100 entries, in place of the agent's; every gate of a
  function must set the same ones, as the platform requires, and the SDK raises
  `ValueError` when they differ. `unclear=True` asks yes, no or unclear, and
  `on_unclear` is what the model gets for an unclear answer.
  `set_semantic_gates(dialogue=)` sets the agent's `semantic_gate_dialogue`.
  `since=` anchors a gate's dialogue at a mark your code sets with the new
  `FunctionResult.set_semantic_gate_mark(name)` action. These keys need a
  platform release that has them: one with gates but without a key refuses
  the function, as it treats an unknown gate key as an error.
- `set_unavailable_function_response(text)` sets what the model is told when
  it calls a tool it can't use now, with `${function}`, `${tools}` and
  `${steps}` (the `unavailable_function_response` param).
- `define_tool(..., vouched=True)` adds a required boolean argument,
  `data_supplied_by_user`, in which the model says every argument came from
  the caller. Unless it's true, the handler doesn't run, and the model is told
  to get the answer from the caller first.
- `ToolRefusal(tool_result, tool_prompt)`: raise it from a handler to decline a
  call with an outcome the handler knows.
- `FunctionResult.back_to_back_functions()` sets whether the model may call
  another function right after a result. The action was in the generated
  action types but `FunctionResult` couldn't send it.
- `FunctionResult.refresh_step(name)` enters the current step again, so step
  text that shows `${global_data.*}` values, which are expanded once on entry,
  shows the new ones. `Step.set_text()` documents the expansion.
- `Step.set_expected_answer(digits=)` (or `min_digits=`/`max_digits=`) and a
  gather question's `expected_answer` tell the recognizer how many digits the
  caller's answer has, so it ends its wait once they're said.
- `define_tool(..., nullable_optional=True)` and
  `set_nullable_optional_parameters()` let the model send null for optional
  arguments, as strict provider schemas require; a null reaches the handler as
  an argument not given.
- `define_native_tool()` defines a function the platform implements itself,
  sent with `web_hook_url: "native"`, under your own description. A tool from
  `define_tool()` always got the agent's webhook URL, so it couldn't be one.
- Tool middleware: `add_tool_middleware(fn)` and `define_tool(...,
  middleware=[...])` run `fn(name, args, raw_data, call_next)` around tool
  calls.
- A transport retry of a tool request no longer runs the tool twice. SignalWire
  sends a request again, with the same `tool_call_id`, after a timeout, a
  failed connection or a 5xx; the agent answers the retry with the first
  attempt's result, and one that arrives while the first is still running
  waits for it. A call the model makes again has a new `tool_call_id` and runs.
  On by default; `set_tool_resend_dedupe(False)` turns it off.
- The caller's own words in a handler: `caller_turns(raw_data)`
  (`signalwire.core.post_prompt`) reads what the caller said from the request's
  conversation, and `define_tool(..., needs_conversation=True)` turns on
  `swaig_post_conversation` so requests carry it. `record_speech_finals()` and
  `speech_finals(call_id)` keep the recognizer's finals with their word
  confidences, from the platform's `ai.speech_detect` events, and
  `on_ai_event(handler)` receives every AI event; the agent sets
  `event_webhook_url` to its new `/ai_events` endpoint for them.
- `signalwire.speech`: `say_digits`, `say_last_digits`, `say_money` and
  `number_words` give the words a voice should say for digits and amounts,
  which `add_pronunciation` can't fix, since the platform normalizes text
  before its pronunciation rules run.
- `signalwire.patterns.Proposal` is the platform's confirm pattern: `propose()`
  reads a change back and records it in `semantic_state` in one action object,
  and `confirm_gates()` gives the confirm tool the three gates (answered,
  agreed, read back) judged on the proposal's dialogue, with an `on_fail` that
  quotes the proposal. `ask_again()` and `complete()` round it out.
- `signalwire.patterns.RequestList` keeps what the caller asked for while the
  agent was busy, in the call's `global_data`, with step text that lists it,
  to take up when the current task is done.
- `signalwire.speech.spelling`: `read_spelled` reads what a caller spelled
  (letters, letter names, "S as in Sam", NATO words, "double l", digits),
  `spoken_email` reads an address said aloud, and `spelling_variants` expands
  letters the recognizer confuses, with groups you supply.
- `signalwire.testing.CallSimulator` runs an agent's tools through a simulated
  call, checked as the platform checks them: the step's function list (with
  the platform's reply for a tool it won't run), the semantic gates from a
  callback, and each result's actions on the call's state. `RequestRecorder`
  middleware records tool requests for `CallSimulator.replay()`.
- [Conversation Patterns](docs/conversation_patterns.md), a new guide: the
  confirm pattern, read-backs callers can interrupt, recording what was done,
  questions that carry content, the caller's own words, numbers to say,
  requests to come back to, spelled input, and testing a call flow.
- `ContextBuilder.steps_offering(name)` lists the steps whose function lists
  name a tool. Rendering logs `tool_offered_by_no_step` once for a registered
  tool that no step offers, when every step lists its functions.

### Changed
- A semantic gate's `on_fail` is documented as the platform now treats it:
  its `${...}` variables are expanded once from the call's data.
- A tool handler that raises now tells the model the function failed before
  it finished, so whether it took effect is unknown, with a tool prompt not to
  tell the caller it worked or that it didn't. It used to return "Error
  executing function '<name>': <exception text>" (and `SWAIGFunction.execute()`
  "Sorry, I couldn't complete that action. Please try again..."), which sent
  internals to the model and let it guess the outcome. The exception is logged.
- A handler that returns a dict with neither `response` nor `action` gives the
  model the dict as JSON, and an empty dict says the outcome is unknown.
  `SWAIGFunction.execute()` used to answer any dict without a `response`
  "Function completed successfully", dropping its actions, and the webhook
  path sent such a dict to the platform without a response.

## [3.7.7] - 2026-11-11

### Added
- A step's or context's history mode can be `"isolate"`:
  `step.set_history("isolate")`. While the agent is in the step, the model sees
  none of the earlier dialogue and none of the earlier step instructions, as
  with `"hide"`. When the agent leaves the step, the earlier dialogue comes
  back, and the step's own turns stay; the earlier instructions stay cleared,
  and what an earlier `"hide"` step hid stays hidden. Entering the step again
  isolates it again. A confirmation step that reads back an order sees only
  the order, and the caller's other requests return after it. On a context,
  it applies to every step that doesn't set its own mode. A platform without
  isolate treats it as `"default"`.

## [3.7.6] - 2026-11-08

### Fixed
- `AgentServer` hosts a plain `SWMLService` next to its agents. `register()`
  raised `AttributeError` on the service's missing `get_name()`, after it had
  already stored the route, so registering again said the route was in use.
  Its route without a trailing slash, which is where SIP routing redirects a
  call, answered with a 500, because the catch-all route called handlers only
  `AgentBase` has; so did its routing-callback paths, and `server.run()`
  failed the same way. The service now answers at its route with or without
  the slash, under its own basic auth, and serves its `/swaig` endpoint and
  routing callbacks. The agent endpoints (`/post_prompt`, `/check_for_input`
  and `/debug`) return 404 for it, and AgentServer's CGI and Lambda modes
  still need agents.

## [3.7.5] - 2026-10-25

### Fixed
- Rendering SWML no longer walks the call stack for every webhook URL.
  `_get_base_url` named its caller in a debug event with `inspect.stack()`,
  whose arguments are built even when debug logging is off, and that reads
  source context for every frame, so the cost grows with the stack's depth:
  1.1 ms a URL from a shallow stack, 4.7 ms with 40 more frames, and in a
  load-tested agent server 93% of SWML rendering. It now reads only the
  calling frame, and a call takes about 30 µs at any depth.

## [3.7.4] - 2026-10-21

### Fixed
- In a chat session, the post-prompt summary is accepted. The chat service
  fetches an agent's SWML under the conversation's id, so its tokens carry
  that id, and posts the summary under its own runtime call id, with the
  conversation's id as `conversation_id`. The SDK checked the token against
  `call_id` only, so it refused every chat summary, retried until the service
  gave up. A token is now accepted when it names the request's `call_id` or
  its `conversation_id`, for the post-prompt and for secure functions alike;
  a voice call, where the two are the same, is unchanged.

## [3.7.3] - 2026-10-19

### Added
- `sw-search --query-stopwords` (and `IndexBuilder(query_stopwords=...)`)
  records terms every document in the index is about, such as the product's
  name. The search service and the native_vector_search skill drop them from
  queries before embedding and keyword search, unless fewer than two content
  words would remain, so "what is SignalWire" still searches for SignalWire.
  In a corpus about one product, the name only favours the chunks that spell
  it out: "SignalWire call pricing" ranked phone-number fees above call rates.
  On SignalWire's corpus (58 labelled questions) hit@5 went from 0.88 to 0.95
  and MRR@10 from 0.678 to 0.745; without the guard, a bare "SignalWire" fell
  out of the top 10.
- Chunks can carry a `rank_weight` between 0 and 1 in their metadata. Search
  multiplies it into the chunk's score, so an index can mark secondary sources,
  such as commentary indexed next to reference material, and the reference
  ranks first when both match. It only demotes: values outside that range are
  ignored.

### Fixed
- Search's same-file penalty now applies per document. It used to key on the
  file a chunk was read from, so in a JSON file holding many documents every
  chunk counted as one document and pushed the others down: in a pricing
  collection, 50 rate cards shared one file, and the per-minute card for
  "outbound call pricing" fell from 9th by relevance to below the top 20. A
  chunk's document is its `document` metadata, else `url`, else `source`, else
  its file, the same key the JSON loader already uses to tell documents apart.
  Indexes with one document per file rank as before.
- The penalty's diversity pass no longer raises `KeyError` on a result
  without `filename` metadata.

## [3.7.2] - 2026-10-14

### Added
- `AgentBase.on_call_start()` registers handlers that run when the call
  starts, before the AI's first turn: the counterpart of `on_call_end()`. It
  wraps the platform's reserved `startup_hook` function. A handler receives
  the SWAIG request and may return a `FunctionResult`: its actions run at
  once, and its response text is added to the conversation as a system
  message the model reads before it speaks, except on an OpenAI Realtime
  agent, which drops the text. Handlers run in registration order, and an
  exception is logged, not raised.

### Documentation
- How to reject a call from the per-call configuration callback
  (`add_per_call_config()`): build the agent with `play` and `hangup`
  post-answer verbs and no tools, and have the callback add the tools and
  call `clear_post_answer_verbs()` only for a call it accepts. A callback
  that fails leaves the call rejected. See "Rejecting a Call" in
  `docs/agent_guide.md`.
- The SWAIG function webhook timeout: the platform waits up to 30 seconds to
  connect and 120 seconds for a tool's reply, and sends the request again, up
  to 3 times, after a failed or timed-out request or a 5xx. The caller hears
  nothing meanwhile, so tools should answer quickly and send late results into the call with
  `rest.calling.ai_message()`. See "Slow tools and the webhook timeout" in
  `docs/agent_guide.md`.
### Fixed
- The SDK loads on WebAssembly (Pyodide, as on Cloudflare Workers).
  jsonschema-rs has no WebAssembly build, and `schema_utils` imported it
  unconditionally. The dependency now skips WebAssembly
  (`sys_platform != 'emscripten'`), and SWML validation falls back to
  `jsonschema` when it's installed, or to checking verb names and required
  fields when it isn't.

## [3.7.1] - 2026-10-13

### Added
- Semantic gates take `visual_input`: how many of the caller's newest video
  frames the decision model sees with the gate, true for 1 or a whole number
  up to 5. `SemanticGate(visual_input=...)` sets it, and gate dicts are
  checked by the platform's rule. 3.7.0 refused the key, so a gate that
  looks at the caller's video could only be written in raw SWML.

## [3.7.0] - 2026-10-12

### Fixed
- Search indexes embed each chunk's text as written. They used to embed the
  keyword-search text with the chunk's tags appended, which drops numbers and
  repeated words: a rate-card row `| Local (10DLC) | $0.00660 | $0.00800 |`
  was embedded as `local (10dlc)`, with every price gone. Keyword search
  still uses the processed text, unchanged. On one corpus (23,126 chunks,
  all-MiniLM-L6-v2, 39 labelled questions, vector ranking), MRR@10 went from
  0.563 to 0.615. Yours may differ.

### Notes for upgraders
- Existing `.swsearch` files and pgvector collections keep working: the query
  side is unchanged, and each index stays internally consistent. Results
  change only after you rebuild an index.
- To build the old way, pass `--embed-text processed` to `sw-search`, or
  `IndexBuilder(embed_text="processed")`. New SQLite indexes record which was
  used in their `config` table (`embed_text`), and pgvector collections in
  their config metadata.

## [3.6.0] - 2026-10-05

### Added
- Semantic gates: `SemanticGate`, and `gates=` and `gate_fillers=` on
  `define_tool()`, `@AgentBase.tool` and DataMap (`gate()`,
  `gate_fillers()`). A gate is a yes/no question a decision model answers
  about the call before the platform runs the function; when one fails, the
  function doesn't run and the model gets the gate's `on_fail` output. Gates
  are checked by the platform's rules when the tool is defined, since the
  platform refuses a function with an invalid gate. They need a platform
  release with semantic gates: one without them runs the function ungated.
- `AgentBase.set_semantic_gates()` sets `semantic_gates_enabled`,
  `semantic_gate_timeout_ms` and `semantic_gate_history`, and
  `FunctionResult.set_semantic_state()` sets the state gates judge.
- `FunctionResult.change_voice()` changes the AI's voice for the rest of the
  call.
- Function fillers are documented with the `auto` key, translated into the
  call's language on first use, and wait scripts, lists of phrases spoken one
  at a time while the call waits. `gate_fillers` is typed for both; `fillers`
  keeps its annotation, so a wait script there needs a cast.

### Fixed
- The Penny tutorial's requirements install `httpx2`, the HTTP client behind
  starlette's `TestClient`. Since starlette 1.7.0, a fresh install failed 3
  of Penny's tests. The SDK's dev requirements add it too.

## [3.5.1] - 2026-09-29

Fixes from a review of 3.5.0 made while porting it to the TypeScript SDK:
security fixes in the web service, the per-request copy, three skills and the AI
Chat routers; DataMap tools, the swaig-test simulator and their docs now follow
the platform's rules; and fixes for Cloud Run, LiveWire, BedrockAgent, `pay()`
and `join_conference()`.

### Security
- WebService refuses any path component that starts with a dot, so a mounted
  repository's `.git/config` and `.env.*` files are no longer served;
  `.well-known` is still served. An `index.html` that's a link to a file
  outside the mount is refused. With no credentials configured, `start()`
  raises `RuntimeError` instead of generating a password nobody could see;
  an empty password counts as none. The page at `/`, which lists each mount's
  local directory, needs the credentials and escapes what it shows.
- The per-request copy of an agent copies every tool. A configuration callback
  that changed a tool, such as turning off `secure`, adding a parameter or
  setting a DataMap webhook's header, changed it for every later call.
- The mcp_gateway skill, and the native_vector_search skill in remote mode,
  send every request through the session that refuses redirects and
  connections to private addresses, as web_search and spider do. The
  mcp_gateway skill's health check sends the configured credentials, as its
  other requests do.
- ChatGateway and HandoffRouter cap the request body at 64 KiB and a message at
  8 KiB, and answer 413 over either.
- HandoffRouter keeps a nonce's first registration until its `nonce_ttl`
  passes. Registering it again no longer resets its typing cap or moves it to
  another call, and a redeemed nonce can't be registered again before then.
  Within one router, registration, redemption and the typing count are
  atomic, so overlapping requests can't redeem a nonce twice or pass the
  typing cap. Routers that share a `registry` can't be made atomic this way;
  the module documentation says what to do instead.
- swml_transfer lists its destinations in the prompt without the credentials
  a URL carries. A transfer to another agent's URL holds that agent's basic
  auth, which the model could repeat to a caller. The transfer still uses the
  full URL.

### Fixed
- DataMap: `body()` sets `params`, the only field the platform sends as the
  request body. Before, `body()` and `create_simple_api_tool(body=)` sent a
  POST with no body.
- swaig-test's DataMap simulator follows the platform: the template data for
  each stage (a webhook's output reads the arguments as `${input.args.x}`),
  the `lc:`, `enc:` and `fmt_ph:` helpers in the platform's fixed order and
  encoding, one webhook request with no fallback to the next webhook,
  `error_keys` by presence, non-2xx responses, GET and POST only, unexpanded
  headers, `require_args` as any-of, `input_args_as_params`, expression
  patterns and `nomatch-output`, and `foreach`. An unresolved template expands
  to an empty string, as on the platform, with a note on stderr.
  `execute_datamap_function()` takes the call's data as `call_data`, and
  swaig-test's `--custom-data` supplies it; without its `global_data`, the
  agent's global data applies. As on the platform, a function's `meta_data`
  is merged over the global data, a redirect is followed from any 3xx
  response, a failed request reports the last status received, and, with
  the `phonenumbers` package installed, `fmt_ph` gives `INVALID NUMBER` for
  a number it can't validate.
- The DataMap guide, the API reference, the CLI guide, sw-pydocs and the
  DataMap examples describe DataMap as the platform runs it. They no longer
  show `${enc:url:x}`, helpers applied left to right, fallback webhook chains,
  templated headers, `${response.x}`, `${match.N}`, `${args.x || default}` or
  `@{strftime}`, and a webhook's output reads `${input.args.x}`.
- datasphere_serverless results name the query. They said
  `I found results for ""`.
- `run()` on Cloud Run, or anywhere `GOOGLE_CLOUD_PROJECT` is set, serves
  instead of handling one request and exiting: Google Cloud Functions mode
  needs `FUNCTION_TARGET`, which the Functions Framework sets.
- LiveWire: `run_app()` serves the agent a session starts; it logged "no agent
  was started". The model is the plugin's `.model`, not its repr, and
  `allow_interruptions=False` sets `enable_barge`, which the platform reads,
  instead of `barge_confidence`. `session.generate_reply(instructions=...)`
  adds its instructions to the prompt, and `session.say(text)` sets the AI's
  `static_greeting`, which the platform speaks word for word when the call
  starts. Both were added as a POM section that a text prompt leaves out, so
  neither reached the agent.
- WebService: removing a directory stops serving it, adding one doesn't
  register every mount again, and a `/` mount works.
- swaig-test's serverless simulation follows `--aws-function-name`,
  `--aws-region` and the other flags given, and the Azure preset names its
  function. `--azure-function-url` and `--gcp-function-url` work: the SDK reads
  `AZURE_FUNCTION_URL` and `FUNCTION_URL`.
- Skills' `tool_name` schema defaults match the tools they register, such as
  `search_knowledge` for native_vector_search. The schema's `env_var` is
  documented as a hint for configuration tools; the SDK doesn't read it.
- BedrockAgent warns once for each feature it leaves out because Bedrock
  doesn't support it (hints, languages, pronunciations, multilingual settings
  and contexts), and raises `ValueError` for a non-numeric temperature, top_p
  or max_tokens. `set_prompt_llm_params()` ignores `confidence`,
  `presence_penalty` and `frequency_penalty` with a warning, as the platform's
  Bedrock session does; it reads only `temperature` and `top_p`, and uses
  1024 for `max_tokens`.
- `pay()` raises `ValueError` when `timeout`, `max_attempts` or
  `min_postal_code_length` isn't an integer, or `security_code` isn't a
  boolean. It still sends them, and a boolean `postal_code`, as strings: the
  platform's pay verb refuses a `security_code` or `postal_code` that isn't a
  string, and reads all five as strings, whatever the bundled schema says.
  `join_conference()`'s `max_participants` defaults to None, is sent whenever
  given, and accepts any integer of at least 2, as the platform does; it
  refused anything over 250.
- The examples and docs no longer pass `barge_confidence`, which the platform
  accepts but never applies, and `mcp_gateway_demo.py` reads the gateway's URL and credentials from the
  environment.
- The multi-agent tutorial's PC Builder Pro gives its three agents one set of
  credentials. Without `SWML_BASIC_AUTH_PASSWORD`, each generated its own, and
  every transfer between them failed with 401. The lesson no longer says
  AgentServer shares authentication across agents.
- The Fred tutorial's `share_fun_fact` gives a random fact, labelled as one,
  for a category it doesn't have; it labelled the fact with that category's
  name. Its dated or wrong facts are replaced, and Fred's prompt tells it to
  search before saying Wikipedia has nothing on a topic.
- Penny's `locked` step asks the caller before connecting them with a person;
  it let the model call `request_human` without asking.
- A digit such as "²" in a `Content-Length` header, a CGI `CONTENT_LENGTH`, a
  `FunctionResult` integer argument, a handoff conversation id or a config
  value no longer raises `int()`'s `ValueError`. `str.isdigit()` accepts such
  digits, and `int()` refuses them.

### Notes for upgraders
- WebService needs credentials before `start()`: `SWML_BASIC_AUTH_USER` and
  `SWML_BASIC_AUTH_PASSWORD`, `basic_auth=(user, password)`, or the config
  file. Hidden directories other than `.well-known` are no longer served.
- mcp_gateway and remote native_vector_search ignore `HTTP_PROXY` and
  `HTTPS_PROXY` unless `SWML_URL_FETCH_USE_PROXY` is set.
- DataMap: in a webhook's output or expressions, replace `${args.x}` with
  `${input.args.x}`. Replace `${enc:url:x}` with `${enc:x}`, and a chain of
  fallback webhooks with a fallback output.
- `join_conference(max_participants=250)` now sends 250. Before, it sent
  nothing, and the platform's default applied.

## [3.5.0] - 2026-09-24

Webhook signatures and SWAIG tokens are now enforced on every path, including
serverless. Skills that fetch URLs no longer reach internal addresses through
redirects, the agent's `/mcp` endpoint requires basic auth, and `async def`
tool handlers run. Synchronous handlers and callbacks run in worker threads,
so a slow one no longer holds up every other call. The package now installs
its documentation, and `sw-pydocs` prints it.

### Added
- `sw-pydocs`: the SDK's documentation for the installed version, for people
  and coding agents. With no arguments it prints an index; `sw-pydocs <topic>`
  covers an area, with the installed docs to read, examples and API names;
  `sw-pydocs api <name>` prints a signature, docstring and members from the
  installed code; and `examples`, `grep`, `show` and `path` find the installed
  files. `python -m signalwire` runs it too.
- The wheel installs the docs, examples and tutorials, under
  `signalwire/_docs/`, so it's about twice as large (1.7 MB).
- `sw-pydocs init` adds a section to a project's `AGENTS.md` that tells coding
  agents to use `sw-pydocs`, and `sw-agent-init` writes it into new projects.
- The package's `llms.txt` lists the installed docs.

### Changed
- The web server runs synchronous user code in a worker thread, from AnyIO's
  thread pool (40 threads by default), instead of on its event loop: `def`
  tool handlers, the per-request configuration callback and the render of the
  copy it configures, routing callbacks, `on_summary`, the debug event handler
  and tools called through `/mcp`. Before, a handler that waited on an API or
  a database held up every other request on the server, including other
  calls' SWML. The context variables that code sets are applied to the
  request's context when it returns, so they still reach the request's later
  steps, such as the configuration callback's to the tool. `async def`
  handlers are still awaited directly on the event loop, without a worker
  thread.
  An `on_swml_request` override (including `InfoGathererAgent`'s question
  callback) and the render of the agent's own document stay on the event
  loop too, as do a plain `SWMLService`'s `on_request` and render. Set
  `SWML_SYNC_HANDLERS_INLINE=true` to run everything on the event loop, as
  before.
- With a per-request configuration callback set, a tool handler that's a
  method of the agent (an `@AgentBase.tool` method, or `self.method` passed to
  `define_tool()`, or a partial of one) runs with `self` as that request's
  configured copy, as `on_summary` already did. It used to run on the
  original agent, so it couldn't see what the callback configured. Tools
  called through `/mcp` don't use the callback and still run on the agent.
- The per-request copy starts with the skills the agent loaded, instead of
  loading each one again, which ran every skill's `setup()` on every
  request and left the copy's skill list empty.
- Importing `signalwire.cli` no longer imports `swaig-test`, so the SDK's other
  commands start about 0.8 seconds sooner.

### Fixed
- Security: `serve()` (and so `run()`) registered its catch-all route before the
  agent's router, so every request reached the handlers without the webhook
  signature check. With a `signing_key` set, an unsigned `POST` to the SWML,
  SWAIG or post-prompt endpoint was accepted. The router now comes first, and
  the catch-alls in `serve()`, `mount()` and `AgentServer` run the same check
  before dispatching, so the agent's bare route and slash variants such as
  `/agent//swaig` are covered too.
- Security: a `secure=True` SWAIG function ran when the request carried no
  token at all, or a token but no `call_id`; only a wrong token was refused.
  Now a secure function runs only with a valid token for that function and
  call. The token is checked against the agent that runs the function, so a
  secure tool registered by per-call configuration needs its token too.
- Security: routing-callback paths (`register_routing_callback`) render SWML
  like the root, and now need a signature like the root when a `signing_key`
  is set.
- Tokens for a call whose id contains a dot (composed conversation ids such as
  `root.2`) never validated, so that call's secure functions were refused.
- Security: a `POST` to the post-prompt endpoint now needs the token minted
  into the post-prompt URL. It was validated only when present, and processed
  either way. A request whose URL and body name different calls is refused,
  so one call's token can't deliver another call's summary.
- Security: serverless requests (Lambda, CGI, Cloud Functions, Azure Functions,
  and `AgentServer`'s CGI and Lambda modes) never checked signatures or SWAIG
  tokens, and `AgentServer`'s serverless modes didn't check basic auth. They now
  share one request path with the web server's rules: running a function or
  delivering a summary takes a POST, and every POST needs a valid signature
  when a `signing_key` is set, whatever its path.
- Serverless: post-prompt summaries reach `on_summary`, with the same token
  check as on the web server; before, the post-prompt URL was treated as a
  function name and the summary was lost.
- Serverless: SWML is rendered for the call the request names, with per-call
  configuration applied (it sees the request's query and headers), so its
  tokens validate when the call's functions run. Function calls get the same
  per-call configuration, so a tool it registers can run.
  Tool calls on a route other than `/` now reach the function (they failed with
  "Function 'agent/swaig' not found"), as do CGI calls to `/swaig` and Azure
  calls whose URL has a query string. CGI responses now carry a status and
  headers, `AgentServer` passes a function its arguments rather than the whole
  request body, and `AgentServer` serves an agent registered at `/`.
- Serverless signature checks rebuild the public URL the way the web server
  does. Behind trusted forwarded headers the platform's path prefix (a CGI
  script, an Azure function app) is kept, and for API Gateway REST events,
  which lose the query's original encoding, both encodings are tried.
- `get_app()` serves the agent's route without a trailing slash (it answered
  204), and `/agentswaig` is no longer treated as `/agent/swaig`.
- Logging: until something configures logging, SDK loggers printed every
  level, debug included, to stdout. They now write through stdlib logging and
  are silent until `configure_logging()` runs (as `serve()` and `run()` do) or
  the host app configures logging. `swaig-test --verbose` turns them on, and
  `swaig-test --dump-swml --raw` prints clean JSON. Every SDK logger now lives
  under the `signalwire` namespace (`agent_base` is `signalwire.agent_base`),
  so the SDK no longer shares, or reconfigures, a host app's logger that
  happens to have the same name.
- `wikipedia_search` sends a User-Agent; Wikipedia answered 403 without one.
- Security: the spider and web_search skills checked a URL before fetching it,
  then followed redirects, so a public page that redirected to an internal
  address, such as a cloud metadata service, was fetched and returned. A
  hostname whose DNS answer changed between the check and the connection had
  the same effect. They now check every request, redirects included, and
  refuse a connection to a private or internal address. `validate_url()` also
  blocks IPv4-mapped IPv6 addresses such as `::ffff:169.254.169.254`, and the
  unspecified address.
- Security: the agent's `/mcp` endpoint (`enable_mcp_server()`) had no
  authentication, and found none of the agent's tools: `tools/list` was empty
  and `tools/call` answered "Unknown tool". It now requires the agent's basic
  auth credentials, lists and calls the tools the agent runs itself (not
  DataMap or external webhook tools), and awaits `async def` handlers.
- Security: the MCP gateway's sample and generated configurations listen on
  `0.0.0.0` with the published password `changeme`. While that password is in
  use, the gateway now listens on `127.0.0.1` only, and logs a warning.
- Tool handlers defined with `async def` never ran. The SDK returned their
  coroutine, and `/swaig` answered with its repr. `/swaig` now awaits them on
  the request's event loop, and serverless, `swaig-test` and
  `SWAIGFunction.execute()` run them to completion.
- Constructor arguments take precedence over an agent's config file, as
  documented. The file's `service.name` always replaced the `name` passed to
  `AgentBase`, and its route and host replaced a `route="/"` or
  `host="0.0.0.0"` passed on purpose.
- `get_basic_auth_credentials(include_source=True)` reports where the
  credentials came from, recorded when they were resolved. It guessed from
  their values, and credentials passed to the constructor could show as
  generated.
- native_vector_search: logs no longer include the password in `remote_url`,
  and log the caller's query, the tool arguments, and error details that can
  echo the query at DEBUG only. The SWAIG request isn't logged.
- native_vector_search: the pgvector auto-build appended another full copy of
  every chunk on each start, and ignored `overwrite`. It now builds a
  collection only when it doesn't exist, or rebuilds it when `overwrite` is
  set. If it can't tell whether the collection exists, it logs an error and
  doesn't build. `IndexBuilder.build_index()` accepts `overwrite`.
- pgvector: `overwrite` failed on a database with no collections yet.
- A context step that lists a tool the agent doesn't have made rendering fail
  with "Missing required field 'prompt'", and the reason was only logged,
  which `swaig-test` suppresses by default. Rendering now raises the reason:
  the step, the missing tool and the tools that exist.
- Search service: the query cache ignored `similarity_threshold` and
  `language`, so a repeated query with a stricter threshold got the earlier
  results, and it cached the empty results of a failed search. It no longer
  logs the caller's query at INFO on a cache hit.
- Search: both markdown chunkers recorded sibling headings as parent and
  child in a document that starts at `##` or skips a level. Section paths now
  follow each heading's real level. This changes the `section`, `h1`/`h2`,
  `depth:N` tags and `metadata_text` of affected chunks in indexes built from
  now on.
- Search: `SearchIndexMigrator.migrate_pgvector_to_sqlite()` deleted the
  output index, wrote one with no chunks, and reported success. Chunk export
  was never implemented, so it now raises `NotImplementedError` before it
  connects or touches the output path.
- Search: importing `signalwire.search` no longer imports the model stack, so
  `sw-search` starts in about a second instead of 15. `openpyxl` is imported
  only to read an Excel file.
- `sw-search --help` lists every option; it omitted `--backend`,
  `--connection-string`, `--overwrite`, `--output-dir` and `--output-format`.
- `sw-search remote` accepts `--user` and `--password`, and no longer prints
  the endpoint's password in verbose output or errors. Its threshold option is
  `--similarity-threshold`, since higher is stricter; `--distance-threshold`
  still works.
- `swaig-test`: the DataMap simulator accepts a webhook that returns a JSON
  array, arguments the function doesn't declare get a warning, and
  `--aws-api-gateway-id` and `--aws-stage` now simulate an API Gateway URL.
  The DataMap simulator read a webhook's object response under `response.`,
  where the platform reads it from the root, and it didn't expand the `lc`
  and `enc` helpers or nested templates; it now does, and it points out a
  `${response.…}` that doesn't resolve.
  `--dump-swml` showed whatever a per-call configuration callback adds twice;
  it shows it once, as the server sends it. It can also dump a plain
  `SWMLService`, and `--help` lists `--call-id`.
- `BedrockAgent` renders `max_tokens`, `presence_penalty` and
  `frequency_penalty`, and `set_prompt_llm_params()` accepts the settings the
  Bedrock prompt defines. The examples use voices Bedrock offers.
- spider: `follow_robots_txt` is enforced, redirects included. The parameter
  schema's defaults and `extract_type` values now match what the skill does.
- Five skills declared parameter ranges as `minimum`/`maximum`; every built-in
  skill now uses `min`/`max`.
- The SWML schema search MCP server in `mcp/swml-schema-search/` finds
  `schema.json` without `SWML_SCHEMA_PATH`.
- The MCP gateway's Docker image builds and runs, and Compose passes its
  defaults instead of empty strings for unset variables.
- The per-request copy of an agent shared the agent's SWML document until its
  render, so a verb method such as `play()` called on the copy in the
  per-request callback added the verb to the agent's own document. The copy
  now starts with its own.
- `add_mcp_server()` in the per-request callback added the server to the
  agent's own list, so every call added another, and later calls saw them
  all. The copy now has its own list, as it does for SIP usernames.
- The spider skill's page cache could raise `KeyError` when two fetches ran
  at once, which they now can. It's locked.

### Deprecated
- `keyword_weight` (`SearchEngine.search()`, the pgvector backend,
  native_vector_search and `sw-search --keyword-weight`). It never changed
  ranking, and passing it now warns.
- The `large` model alias, which loads the same model as `base`. Use `base`.
- spider's `concurrent_requests`, which was never used, and the `extract_type`
  values `clean_text`, `full_text`, `html` and `custom`, which work as
  `fast_text` with a warning.

### Removed
- The standalone copies of the MCP gateway service in `mcp_gateway/`
  (`gateway_service.py`, `mcp_manager.py`, `session_manager.py` and
  `requirements.txt`). The Docker image runs the packaged `mcp-gateway`
  command.

### Notes for upgraders
- Calling a secure function directly, for example with `curl`, now needs the
  token from the function's `web_hook_url` in the SWML, fetched with
  `?call_id=<id>`. `swaig-test` is unaffected. SignalWire's own requests
  already carry the token.
- A serverless agent with a `signing_key` now validates signatures. If its
  requests start failing with 403, the platform sees a different URL than the
  one SignalWire called; set `SWML_PROXY_URL_BASE` to the public URL.
- An app that embeds an agent (`get_app()`, `as_router()`) no longer gets SDK
  log output on stdout by default. Configure `logging`, or call
  `signalwire.configure_logging()`.
- SDK logger names gained a `signalwire.` prefix. Code that configured a short
  name such as `logging.getLogger("agent_base")` should use
  `signalwire.agent_base`, or the `signalwire` namespace.
- A serverless function call must be a POST; other methods get 405.
- An MCP client that calls an agent's `/mcp` endpoint must send the agent's
  basic auth credentials.
- The MCP gateway, with the published password, listens on `127.0.0.1` only.
  Set `auth_password` (or `MCP_AUTH_PASSWORD`) to accept other connections.
  Compose now requires `MCP_AUTH_PASSWORD`, and the sample configuration,
  Compose file and scripts use port 8080, the code's default, instead of 8100.
- With a per-request configuration callback set, a tool method's `self` is
  the request's copy of the agent. A method that kept state across calls by
  assigning an attribute (`self.count += 1`) now assigns it on the copy, and
  the value is gone after the request. Keep that state in an object the
  agent already holds, or in your own storage.
- Synchronous tool handlers and callbacks can now run at the same time as each
  other. Guard state they share, such as a module-level dictionary, with a
  `threading.Lock`, and don't share one `sqlite3` connection between them.
  A synchronous handler no longer runs on the event loop, so
  `asyncio.create_task()`, `asyncio.get_running_loop()` and similar calls in
  it raise `RuntimeError`; make such a handler `async def`.
  Without a per-request configuration callback, a handler that's a method of
  the agent runs with `self` as the agent every call shares. Setting
  `SWML_SYNC_HANDLERS_INLINE=true` restores the previous behavior while you
  check.
- The MCP gateway's Docker image installs `signalwire-sdk` from PyPI (pin one
  with `--build-arg SDK_VERSION=x.y.z`), so it gets these fixes only from a
  release that includes them.
- The spider and web_search skills fetch pages directly, ignoring
  `HTTP_PROXY` and `HTTPS_PROXY`, because through a proxy the address check
  can't apply. To fetch through a proxy that blocks private destinations
  itself, set `SWML_URL_FETCH_USE_PROXY=true`. web_search's Google API request
  still uses the proxy.
- With `follow_robots_txt` on, the spider skips pages the site's robots.txt
  disallows. It was ignored before.
- A pgvector collection that the auto-build appended to on each start holds
  duplicate chunks. Rebuild it once with `overwrite` set.
- Rebuild markdown indexes to get the corrected section paths; existing
  indexes don't change.
- `migrate_pgvector_to_sqlite()` raises `NotImplementedError`. Rebuild the
  SQLite index from the source documents instead.
- A subclass that passes its own `route="/"` default to `AgentBase` now
  overrides a route set in the config file, even when its caller didn't pass a
  route. Forward only the arguments the caller gave.
- The docs showed DataMap templates reading a webhook's response as
  `${response.field}`, which the platform doesn't resolve: it reads the JSON
  response from the root, as `${field}`, and arguments as `${args.name}`.
  Check DataMap tools written from the old docs.
- Code that reads `minimum`/`maximum` from a skill's parameter schema should
  read `min`/`max`.
- The credential source is `provided`, `environment`, `config file` or
  `generated`. `SWMLService` returned `auto-generated`, and `config file` is
  new.

## [3.4.3] - 2026-09-17

AI Chat gateway: browser-volunteered page context.

### Added
- `ChatGateway` forwards an optional `user_meta_data` object from the browser
  to the chat service, reaching your agent's config endpoint at
  `params.user_meta_data`. It exists so a chat agent can tailor its greeting
  from page context the way a voice agent already does from dial-time
  `userVariables` — send the same structure on both and one parse serves both
  transports. The service reads it only on the call that *creates* the
  conversation, so it is a snapshot taken at the greeting rather than a live
  feed; see `docs/ai_chat_gateway.md`. It is the single field the gateway
  forwards rather than overwrites, so it is bounded (8 KiB serialized, `413`
  past that; `400` if not an object) and stays nested under its own key where
  it cannot displace the conversation id or `config_url`. Browser-authored:
  treat it as a visitor's claim, never as authority.

## [3.4.2] - 2026-09-17

Search-index and webhook-signature fixes.

### Fixed
- Search: the FTS5 keyword index is now populated at build time. `chunks_fts` is
  an external-content table, so nothing filled it and `MATCH` returned nothing on
  a freshly built `.swsearch` — keyword search silently degraded to a LIKE scan.
  Rebuild existing indexes to gain working keyword search.
- Search: the zero-embedding fallback for a chunk that fails to embed now matches
  the loaded model's dimension instead of a hardcoded 768, which corrupted
  indexes built with a 384-dim model (the mini/all-MiniLM default).

### Added
- Webhook signature validation now accepts the stronger
  `X-SignalWire-Sha256-Signature` header (HMAC-SHA256), preferred over the SHA-1
  `X-SignalWire-Signature` when present and falling back to it so existing
  deployments keep working. New `validate_webhook_signature_sha256()` and
  `SIGNALWIRE_SHA256_SIGNATURE_HEADER` are exported from `core/security`.

## [3.4.1] - 2026-09-06

Search correctness and retrieval-quality fixes.

### Fixed
- pgvector: `SET LOCAL ivfflat.probes` was discarded before the query ran, so
  every search scanned a single list — roughly 1% of the table — and silently
  returned whatever happened to live there. Recall looked like a model problem
  and was a transaction-scope bug.
- Search results are no longer served from a stale cache after an index is
  reloaded.
- Non-semantic signals (keyword agreement) now REORDER results rather than
  choosing them: a chunk vector search never found cannot be promoted into the
  answer on keyword agreement alone, and agreement earns a bounded tiebreak
  rather than an unbounded boost.
- `_get_model_name` falls back to the default model when no connection string
  is available, instead of constructing a backend with `None`.
- Optional-dependency shims are tested with `is None` rather than truthiness,
  and `_blend` is annotated — clearing the findings CI reports when the search
  extras are installed.

### Changed
- pgvector indexes build as **HNSW** instead of IVFFlat: better recall at lower
  latency, and reproducible — IVFFlat's list assignment depends on the data
  present at build time, so the same corpus indexed twice could answer
  differently. Existing indexes keep working; rebuild to get the new type.

## [3.4.0] - 2026-08-24

Covers everything landed since 3.2.0. 3.3.0 was never tagged or documented, so
its contents are folded in here.

### New Features
- AI Chat: added `signalwire.ai_chat` — `AIChatClient`, an async client for the
  AI Chat service (`POST https://{space}.signalwire.com/api/ai/chat`). HTTP
  Basic `project:api_token` with the space in the hostname and a JSON-RPC body
  carrying pure payload; identity never rides in the body. Methods:
  `create_conversation`, `chat`, `end`, `delete`, `log`, `summarize`, with
  JSON-RPC error codes mapped to typed exceptions.
- AI Chat: added `ChatGateway`, a back-for-frontend so browser widgets never
  hold a chat-service token. The page talks to your host, your host holds the
  credential, and the conversation id the page carries is an HMAC-signed handle
  it cannot forge or repoint at someone else's conversation. Four methods:
  `start` (creates, and can post the opening turn so the agent greets first),
  `chat`, `log` (tab-scoped resume replays the transcript), `end`.
- AI Chat: `ChatGateway` now reports `conversation_timeout` on create, `start`
  and `log`. A conversation idle past its timeout is ended server-side and the
  next message quietly opens a different one, with the transcript above it
  still reading as continuous; the browser cannot see that coming from the
  JSON-RPC result alone, and the gateway is the only component that knows.
- AI Chat: added `HandoffRouter` (`ai_chat/handoff.py`) for the `/handoff`,
  `/escalate` and `/say` routes the SignalWire address widget already targets
  against a `ChatGateway` URL. Owns the wire contract only — routes, nonce,
  ordering guarantee, spend guards.
- Agent: capability declaration and post-prompt normalization.
- SWML schema: typed `ai_sidecar` verb and `RingbackConfig`, merged to 169
  `$defs` while preserving the SDK-side `x-sdk-*` annotations.

### FunctionResult
- `response` may now be an object separating outcome from instruction:
  `{"tool_result": ..., "tool_prompt": ...}`, via `set_tool_response()` or the
  new `tool_result=` / `tool_prompt=` constructor arguments. `tool_result` is
  what the tool DID, for the model to reason from; `tool_prompt` is what the
  model should SAY. Splitting them stops a status line being read aloud and
  stops an instruction being mistaken for data. The plain string form is
  unchanged.
- `hold()` takes an optional prompt as its first argument and sets `response`
  and `post_process` itself. The hold action carries no prompt of its own, and
  during hold speech detection is paused and the agent will not respond, so
  anything the caller needs to hear has to be said before the action lands.
  An int in that position is still treated as the timeout, so `hold(120)` and
  `hold(timeout=120)` are unchanged.
- `hold()` gained `step` and `timeout_step`, which route the call to a chosen
  step when the hold ends — `step` when it is released early, `timeout_step`
  when it expires. These are deferred: they fire when the hold actually ends,
  unlike `swml_change_step()`, which applies immediately and would move the
  caller before the hold begins. Omitting both emits the bare integer form.
- `rpc_ai_message()` accepts `global_data`, merged into the target call's
  `global_data`, and `message_text` is now optional. Added
  `rpc_ai_global_data()` for the data-only case. A message competes for
  attention with everything else arriving on that turn; data is silent until a
  prompt expands it with `${global_data.key}`, which makes it the better
  channel for content a later step needs to speak.
- Docs: corrected the class docstring's description of `response`. It said
  "Text the AI should say back to the user", which reads as a script; the SWML
  schema defines it as "a static response text or message returned to the AI
  agent's context". It is an instruction the model reads and interprets, not
  speech played to the caller. Documented the second-person form and when
  `post_process` is required.

### Fixes
- Search: `count` truncates results instead of reordering them. The candidate
  pool was `count * 3` and every stage of `_process_candidates` reads the whole
  pool, so a smaller pool could drop a document's keyword hit, cost it the
  agreement boost, and sink it — retrieval quality depended on how many results
  you asked for.
- Search: subsection chunks are retrievable.
- REST/docs: corrected the documented `live_transcribe` call shape. The docs
  showed `live_transcribe(call_id, action="start", lang="en")`, but the
  generated signature takes `action` as a keyword-only TypedDict union and has
  no `lang`/`from_lang`/`to_lang` parameters, so copying the documented call
  raised `TypeError`.

### Notes for upgraders
- `rpc_ai_message()` raises `ValueError` when given neither `message_text` nor
  `global_data`. Positional callers are unaffected; a caller previously passing
  `message_text=None` produced a malformed RPC and now gets an exception.

## [3.2.0] - 2026-07-14

### New Features
- REST: added the `client.messages` resource for the native messaging API
  (`/api/messaging`): `create` sends an SMS/MMS message
  (`POST /api/messaging/messages`) and `update` redacts a previously sent
  message's body (`PATCH /api/messaging/messages/{message_id}`). This is the
  plural send/redact resource, distinct from the singular message *logs*
  reachable via `client.logs.messages`.

## [3.1.0] - 2026-07-14

### New Features
- REST: added the `client.projects` CRUD resource for the project-management
  API (`/api/projects`), including `rotate_signing_key`.

## [3.0.2] - 2026-07-11

- REST: `ReadResource.paginate()` wires the `PaginatedIterator` into every list
  resource so callers can page through all results (follows `links.next`).
- Docs: corrected env-var names and documented previously-undocumented knobs
  (including the proxy/SSRF trust toggles);
  fixed stale skill/namespace counts and phantom method references.

## [3.0.1] - 2026-04-12

- Update install instructions and PyPI URLs to use `signalwire-sdk`

## [3.0.0] - 2026-04-12

- Version bump

## [1.1.0] - 2026-03-17

- Version bump

## [1.0.22] - 2026-03-17

- Version bump

## [1.0.19] - 2026-02-19

### New Features
- Add full JSON Schema validation with `jsonschema-rs`
  - `SchemaValidationError` exception on validation failures
  - Option to disable schema validation
- Add RPC action methods for cross-call communication
- Add gather steps for structured data collection in contexts
- Add `replace` action for step history manipulation
- Add `add_dynamic_hints()` and `clear_dynamic_hints()` to `SwaigFunctionResult`
- Add `Context.get_step()` and `ContextBuilder.get_context()`, deep-copy contexts per call
- Add `remove_step()`, `move_step()`, and `clear_sections()` to Context/Step
- Add inline content kwargs to `Context.add_step()`
- Add `skip_prompt` flag to `SkillBase` for suppressing default POM injection
- Add namespaced `global_data` helpers to `SkillBase`
- Auto-hide SWAIG functions once gather questions are completed

### New Skills
- Add `google_maps` skill for address validation and route computation
- Add `info_gatherer` skill for structured information collection
- Add `claude_skills` skill for loading Claude Code SKILL.md files

### Bug Fixes
- Fix ~60 bugs found in comprehensive security and code audit
- Fix bug with invalid token handling
- Fix spurious error log when SWAIG function is called with empty raw arguments
- Fix `set_global_data` to merge without clobbering existing keys
- Remove deprecated `pkg_resources` usage

### Testing
- Expand test coverage from 52% to 78% with 1,820 new tests
- Fix all 145 pre-existing test failures

## [1.0.18] - 2026-01-26

- Fix `record_call()` default timeouts causing silent recording failures
  - Change `initial_timeout` and `end_silence_timeout` defaults from `0.0` to `None`
  - Timeout parameters now only included in SWML when explicitly set
- Add SWML schema search MCP server (`mcp/swml-schema-search/`)
- Fix bug in vector search scoring for pgvector backend
- Fix `fetch_conversation` response handling in post_prompt endpoint

## [1.0.17] - 2025-12-21

- Add GitHub Actions for automated PyPI publishing
  - `publish-dev.yml`: Publishes dev versions (X.Y.Z.devN) on push to main
  - `publish-release.yml`: Publishes stable releases on version tags (v*)

## [1.0.16] - 2025-12-11

- Support PORT environment variable for server port configuration
- Add Slack notification support to `sw-agent-dokku` deploy workflow template

## [1.0.15] - 2025-12-09

- Fix catch-all handler overshadowing custom routes in `sw-agent-dokku` generated apps
- Fix static files and routes without trailing slash for gunicorn compatibility
- Add tests for AgentServer custom route handling

## [1.0.14] - 2025-12-09

- Add WebRTC calling support to `sw-agent-dokku` generated apps
  - Dynamic token generation via `/get_token` endpoint (24-hour expiration)
  - `/get_credentials` endpoint for curl examples in web UI
  - `/get_resource_info` endpoint for SignalWire dashboard integration
  - Auto-create/update SWML handlers on startup
  - Enhanced web UI with WebRTC calling controls and audio settings
- Add SignalWire credentials to generated `app.json` and `.env.example` templates
- Add `requests` dependency to generated requirements.txt

## [1.0.13] - 2025-12-09

- Add `sw-agent-dokku` CLI for scaffolding Dokku deployments
  - Simple mode: generates Procfile, runtime.txt, requirements.txt, CHECKS
  - CI/CD mode: adds GitHub Actions workflows for auto-deployment
  - Web interface option: `--web` flag for static file serving
- Register `/health` and `/ready` endpoints in `AgentServer.__init__()` for gunicorn compatibility
- Fix static files auth by using `AgentServer.serve_static_files()` in templates

## [1.0.12] - 2025-12-08

- Export `SkillBase` from `signalwire_agents.skills` for convenience imports

## [1.0.11] - 2025-12-06

- Add `mcp-gateway` as installed CLI command (`pip install "signalwire-agents[mcp-gateway]"`)
- Move MCP Gateway core files into `signalwire_agents/mcp_gateway/` package
- Add flask and flask-limiter as optional `[mcp-gateway]` dependencies
- Add cloud function support to `sw-agent-init` CLI tool
- Fix `sw-agent-init` to generate swaig-test compatible app.py
- Add comprehensive test script for `sw-agent-init`

## [1.0.10] - 2025-11-30

- Fix Google Cloud Functions /swaig endpoint to support function name in request body
- Add URL detection for Google Cloud Functions to generate correct webhook URLs in SWML

## [1.0.9] - 2025-11-30

- Add Azure Functions serverless support with proper URL detection for webhook URLs
- Add Google Cloud Functions serverless support
- Fix Flask header iteration bug in Google Cloud Functions auth check (use .get() instead of iteration)
- Fix Azure Functions auth check to use .get() method for headers
- Improve serverless mixin to properly detect base URL from request for correct SWML webhook URLs

## [1.0.8] - 2025-11-29

- Fix tool definitions in docs to include parameters
- Add sw-agent-init CLI tool and man pages for all CLI tools

## [1.0.7] - 2025-11-27

- Version bump

## [1.0.6] - 2025-11-27

- Update documentation for contexts, datamap, API reference, SWAIG actions, and function results
- Add comprehensive example testing suite (tests/test_examples.py)
- Add static file serving example

## [1.0.5] - 2025-11-26

- Add setuptools version upper bound (<81) to fix compatibility issues

## [1.0.4] - 2025-11-26

- Add call flow verb insertion API for customizing SWML call flow
  - `add_pre_answer_verb()` - Add verbs before answering (ringback, screening, routing)
  - `add_post_answer_verb()` - Add verbs after answer, before AI (welcome messages, disclaimers)
  - `add_post_ai_verb()` - Add verbs after AI ends (cleanup, transfers, logging)
  - `add_answer_verb()` - Configure the answer verb (max_duration, etc.)
  - `clear_pre_answer_verbs()`, `clear_post_answer_verbs()`, `clear_post_ai_verbs()`
- Fix `auto_answer=False` constructor parameter to actually skip the answer verb
- Add validation for pre-answer safe verbs with helpful warnings

## [1.0.3] - 2025-11-24

- Version bump

## [1.0.2] - 2025-11-24

- Version bump

## [1.0.1] - 2025-11-23

- Version bump

## [1.0.0] - 2025-11-22

- Version bump

