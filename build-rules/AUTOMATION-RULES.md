# Automation rules

Read CORE-RULES.md first; this file adds to it. Tags and source order: README.md. `ASK → D<n>` = a use-case choice in DECISIONS.md: ask, don't assume.

Read this before you build or change any UnifyApps automation. Each rule is **MUST** (the review blocks it) or
**SHOULD** (fix before go-live unless the user agrees otherwise). LOGIC-RULES.md covers whether it does the right thing. The tag at the end of a rule is the review rule or
product check that enforces it. If this file and the `automation-review` skill disagree, the skill wins: tell the
user.

Numbers are for current builds (2026-11). When a limit is in doubt, check `limits.md` in the review skill.

---

## 0. Before you build

1. **MUST** — Show the user the planned flow in plain words (trigger and runtime, each fetch with its filter, page
   and index, each write, loops, calls, and what Groovy computes) and build only after they agree.
2. **MUST** — For every object you read, name the index that serves the filter and sort. If there is none, plan it
   (§8) and get approval: an index change is live as soon as it is saved.
3. **MUST** — Estimate volume: rows per run, runs per day, the slowest outside call. These numbers decide the
   runtime (§1), paging (§3) and async (§6).

## 1. Runtime and how the automation is called

| Who calls it | Runtime | Rules |
|---|---|---|
| App page data source, AI agent tool, API endpoint | **In-memory** (forced) | **MUST** stay short: aim for 1–2 s (team target). An app or agent call is cut at **120 s** on default environments (error 5012) and at 5 min in any case; an API at its timeout (300 s default); a load balancer in front usually cuts at 30–60 s. No loop over 1,000+ rows, no export, no wait or delay > 2 min, no SQL over big tables. Long work: start a durable run and return at once; the page polls `CALLABLE_LONG_WORK` `LONG_DELAY` CHECK_51/52 |
| Schedule, record trigger, webhook, bulk or export job | **Durable** (record triggers and webhooks always; a schedule can be switched only by **ASK → D1**) | **MUST NOT** switch exports, bulk processing, file work or waiting batch calls to in-memory: a restart cancels the run, and the run shares one server's 1 GiB disk `HEAVY_WORK_IN_MEMORY` |

- **MUST** — Every path of a callable automation ends in a reply step `CALLABLE_PATH_NO_RETURN`.
- **MUST** — Return only the fields the caller uses, never a fetch's whole `objects` or a raw HTTP body
  `RETURNS_WHOLE_RESULT`.
- **MUST** — Take identity from `__USER__`, never from an input (user id or email) `IDOR_USER_INPUT`. An admin
  automation may take a user id only after checking the caller holds the admin role.

## 2. Loops

- **MUST** — Map a list (array) into every For-each loop. The list must not come from a step inside the loop, and
  the body must not change it CHECK_64 `LIST_SOURCE_FROM_BODY` `LIST_SOURCE_MUTATED`.
- **MUST** — Every While loop has a pass cap and a condition that the body advances:
  `hasMore = true AND page < 500`, with `page + 1` and the next cursor set in an Update variables step **in the loop
  body**, not inside an inner loop. While and counted For loops stop silently at 50,000 passes (a For-each over a list has no cap) CHECK_10
  `LOOP_WHILE_NO_CAP` `WHILE_NEVER_ADVANCES` `WHILE_EXIT_IN_INNER_LOOP`. After the loop, check whether the cap
  stopped it.
- **MUST NOT** put any of these **per item** inside a For-each: Fetch/Get/Count records, Create/Update/Delete
  record, an analytics or SQL query, Custom HTTP or a connector call, an LLM call, a notification, a download, or
  Call automation. Exceptions the review accepts: an outside call with no bulk endpoint, cached on the item's key; a
  personal message per recipient; a model call the work truly needs (prefer several items per prompt); and a
  For-each in **Batch items** mode, whose body runs once per chunk. Instead:
  - reads → one fetch before the loop (an `IN` filter on the ids, page set explicitly), then a lookup map in Groovy
    `N_PLUS_ONE_READ` `LOOP_INVARIANT` CHECK_53;
  - writes → one bulk Create / Update / Upsert per page after the loop, mapped straight from the list
    `PER_RECORD_WRITE_IN_LOOP` CHECK_26;
  - child automations → **Call Automation (Batch)** (§5) `SUBFLOW_IN_LOOP`;
  - LLM → several items in one prompt (§7) `LLM_IN_LOOP`;
  - messages → one digest message `NOTIFY_PER_RECORD`.
- **MUST NOT** collect rows with "Add item to list" inside a loop (each add copies the whole list). Map the bulk
  write from the page, or build the list in one Groovy step `ACCUMULATE_ROWS_IN_LOOP` CHECK_27.
- **SHOULD** — A For-each that only reshapes or filters in memory becomes one Groovy step `LOOP_ONLY_RESHAPES`.
- **MUST** — Capture Iterations **off** (turn it on only while testing, and off again before saving) CHECK_37.
- **SHOULD** — At most two levels of data-driven loops CHECK_11. Batch items size: 500–1,000 for chunked **writes**;
  **10–20** (never above 50) when the chunk feeds a batch call, since the chunk size is how many children start at once
  CHECK_48 `BATCH_UNBOUNDED_FANOUT`.

## 3. Reading records

- **MUST** — Filter in the fetch, never fetch everything and filter later in Groovy, a Filter list step or the page
  `FILTER_AFTER_FETCH` `NO_FILTER`.
- **MUST** — Every filter's leading field is covered by an index on the object (§8), except on small fixed objects
  `INDEX_MISSING`. Design the index by OBJECT-RULES §3, not by CHECK_86's proposal (it suggests every field descending).
  Prefer EQUAL and IN. CONTAINS, ICONTAINS, ENDS_WITH, not-equal and OR-with-missing cannot use an index: for
  case-insensitive lookups, store a lower-cased copy, index it and use EQUAL. Never CONTAINS with a value that can
  be empty (a full scan) `UNSELECTIVE_FILTER` `CONTAINS_EMPTY_VALUE` `OR_NULL_FALLBACK`.
- **MUST** — Set the page size explicitly. The default is **20** (an IN fetch, update or delete by filter, and
  analytics included). For bulk reads use **2,000–10,000** (5,000 measured best; big rows **ASK → D9**). **Never above 10,000**: the read
  fails `IN_FILTER_DEFAULT_PAGE` `PAGE_OVER_ROW_CAP` `SMALL_PAGE_IN_LOOP`.
- **MUST** — Read more than one page with **cursor paging** in a While loop: set `page.cursor` from
  `{{ fetch.outputs.cursor.next }}` and loop while `{{ fetch.outputs.hasMore }}` is true; leave Sort empty or end it
  with `id`. Do not use offset paging over large or changing sets. Never decide "last page" from `total` `DEEP_OFFSET_PAGING` `OFFSET_OVER_CHANGING_SET` `CURSOR_SORT_TIE`
  `PAGE_END_ON_TOTAL`.
- **SHOULD** — Project only the fields you use: `fields: ["properties.<key>", "id", "cTm"]` (a dot here; filters and
  exports use `properties_<field>` with an underscore);
  turn "include total count" off unless you read it CHECK_78 `FIELDS_WRONG_NAME` `TOTAL_COUNT_UNUSED`.
- **MUST** — Count with Count records; don't fetch to count CHECK_13. Don't re-fetch a record you just created: use
  the create step's output CHECK_5.
- **MUST** — Filter the primary key as `id = value` (the primary key *is* the record id) `PK_FIELD_NOT_ID`. Get
  records by IDs does not keep order: match by id, not by position `GET_BY_IDS_ORDER`.
- **SHOULD** — Give growing tables (logs, events, runs) a date range `NO_TIME_FILTER`.

## 4. Writing records

- **MUST** — Use bulk Create / Update / Upsert per page (500–1,000 rows per call), not one call per record.
- **MUST** — Update only some fields with **Update record fields by id**. "Update record by id" **replaces the whole
  record** and erases fields you did not send `UPDATE_BY_ID_REPLACES`. Bulk create on an object with a primary key
  also replaces whole rows `BULK_CREATE_PK_PARTIAL`.
- **MUST** — Upsert on a stable natural key (order number, external id), never on a time, uuid or random value. When the
  record id (or a natural key used as the id) is known up front, use upsert instead of "look up, then create or
  update"; upsert returns only `{success}` `UPSERT_ID_VOLATILE` CHECK_29 `IF_CREATE_ELSE_UPDATE`.
- **MUST** — An update or delete by filter has a filter that cannot come out empty, and a page set to the real count
  (default 20) `RESOLVED_FILTER_ON_WRITE` `FILTER_WRITE_DEFAULT_LIMIT`.
- **MUST** — Read `errors` / `failedCount` of every bulk write; write one failure record per page, never per row
  `BULK_ERRORS_IGNORED`.
- **MUST NOT** retry a plain create or send blindly (it can run twice). Upserts and primary-key objects are safe to
  retry; otherwise retry only on a filter of 429, 502–504 and transport errors, or with an idempotency key the other
  system honours → **ASK → D7** `RETRY_ON_WRITE`.
- **MUST NOT** use cache on a write step `CACHE_ON_WRITE`. Do not create with "batching" on `CREATE_BATCHING`.
- **SHOULD NOT** read through analytics right after writing the same object (the copy lags 10–60 s); read the object
  `READ_AFTER_WRITE_ANALYTICS`.

## 5. Calling other automations

- **MUST** — Run a child over a list with **Call Automation (Batch)**, chunked by an outer For-each in Batch items mode
  (start with 10–20 children per chunk, never above 50). A batch call starts every child at once with no limit; an unchunked fan-out has killed a
  server `BATCH_UNBOUNDED_FANOUT`. Store the step as type `CALL_WORKFLOW` `BATCH_NODE_TYPE`.
- **MUST** — Pass ids or a small payload to children, not whole pages of records `WHOLE_DATA_TO_CHILD`.
- **SHOULD** — With "wait for completion" on, turn on distribute load CHECK_23, except for children that can run
  longer than 30 minutes or must survive a restart (leave it off for those). A child that returns a file uploads
  it first: local files exist only on one server `LOCAL_FILE_ACROSS_WAIT`.
- **MUST** — Wait for a child only when you read its output or a later step needs it finished `SYNC_CALL_UNUSED`.
  Read outputs only from a call that waits `CALL_NOT_WAITING`.
- **MUST NOT** call itself or form a call cycle CHECK_82 `SELF_CALL`.

## 6. External calls (Custom HTTP and connectors)

- **MUST** — Set a timeout on every call (for example 30 s; a blank, 0 or -1 means 300 s). A call that can take
  **≥ 60 s** runs **async** ("Run in async mode") or in a durable run nobody waits on; a waiting call is cut at about
  2 minutes CHECK_6/8 `HTTP_NO_TIMEOUT_WAITED` `HTTP_SYNC_OVER_DEADLINE`.
- **MUST** — Error handling "Follow error path" (`stepError` and `fallbackMode` both `MANUAL`) with an error edge.
  Edges may share one handler. Test the status code and the body: a 200 can carry an error. Never set error handling
  to MANUAL without an error edge (the run ends "Successful") CHECK_25 `MANUAL_WITHOUT_ERROR_EDGE`
  `ERROR_EDGE_NEVER_FIRES` `ERROR_PATH_ANY_STATUS`.
- **SHOULD** — Retry reads and idempotent calls (creates and sends: **ASK → D7**). Set all four retry fields: `count`
  2–3 (≤ 5), `initialDelay` ≤ 1,000 ms, `maxDelay` ≤ 30,000 ms, `backOffFactor` 1–5; retry only 429, 502–504 and
  transport errors, never other 4xx. Retry at one layer only (CORE C16a) CHECK_4/14 `RETRY_NO_DELAY` `RETRY_NO_COUNT`.
- **SHOULD** — Cache repeated calls with the same inputs (a key, whole-second TTL); cache tokens (no login call every
  run). A user-specific result's cache key includes the user CHECK_15 `TOKEN_FETCH_EVERY_RUN` `CACHE_KEY_NO_USER`.
- **MUST** — Base URL = `{{ __ENV__.outputs.<NAME> }}` or a connection, host only; set Content-Type in the Request
  Content-Type field; multipart uses the multipart action CHECK_30/31/40/41.
- **MUST** — Page through APIs that page; never read only page 1 `API_FIRST_PAGE_ONLY`.

## 7. Security

- **MUST NOT** type a secret, token, password or API key into any step, header, query parameter or code. Use a
  **connection**. If a Custom HTTP step must carry a key, reference a sensitive environment variable
  (`Bearer {{ __ENV__.outputs.<NAME> }}`) **and** turn logging off on that step CHECK_39 `HARDCODED_SECRET`
  `LOGGING_SENSITIVE`.
- **MUST** — Add sensitive input key names to the tenant's Masking Keys, or turn logging off on that step CHECK_2.
- **MUST** — Store a credential in an object only in a **Secure** field (readers without Decrypt permission get the
  encrypted text with no error); mark personal fields as PII `SECRET_STORED_PLAIN`.
- **MUST** — HTTPS only, certificate checks on, every call to a non-public API authenticated `HTTP_SSL_VERIFY_OFF` CHECK_75.
- **MUST NOT** build a request URL or host from caller input, or call an internal address (`*-svc`, `cluster.local`,
  private IPs, `/internal/`) `HTTP_INTERNAL_HOST`.
- **MUST NOT** splice values into SQL text; use bound placeholders (`:name` + `record`). Prefer storage steps with
  projections over raw SQL `SQL_TEMPLATE_INJECTION` CHECK_79.
- **MUST** — Enforce permissions in anything an app, agent or API calls: no `skipPermissionCheck`; a record id from
  the caller is checked against `__USER__` before it is read or changed; per-user data does not sit in a Global
  Access object `SKIP_PERMISSION` `RECORD_ID_FROM_CALLER` `GLOBAL_ACCESS_PER_USER_DATA`.
- **MUST** — Webhook flows check for duplicates (upsert on the event id) `WEBHOOK_NOT_IDEMPOTENT`.
- **MUST NOT** return a credential in a reply or result `CHAT_SECRET_IN_REPLY`. Public file links expire in ≤ 12 h.
- **MUST NOT** type connection ids (as text in inputs, code or bodies; a step's own connection picker is fine),
  platform hosts, personal identifiers or dates `HARDCODED_ENV_REFERENCE`
  `HARDCODED_PERSONAL_ID` `HARDCODED_DATE_IN_PAYLOAD`. Every `__ENV__` name must exist in each environment the
  automation moves to CHECK_36.
- **MUST** — Treat user text sent to an LLM, and the model's answer, as untrusted: validate the answer against its
  schema and allowed values before any write, and never splice it into SQL, URLs, HTML or code (OWASP LLM01, LLM05).
- **MUST** — Writes from an API, webhook or agent tool map named fields only, never the whole input object (OWASP Mass
  Assignment; API3:2023).

## 8. Indexes (on the objects the automation reads)

- Order the index fields: equality fields → IN fields → sort fields (same order and direction) → one range field.
  For cursor paging, end with `id`. A count step's index holds every filter field.
- At most **5** custom indexes per object: extend or replace an existing one before adding another. To change an
  index, add the new one, wait for `SUCCESS`, then drop the old (a change is a drop plus a full rebuild).
- No index on `id` alone, none over two list fields, none named like a built-in index.
- Index status must be `SUCCESS`; `ERROR` means it does not exist `INDEX_ERROR`.

## 9. Code steps (Groovy first)

- **MUST** — Groovy by default. JavaScript or Python only for a named library, never on a page, API or agent path (CHECK_35; Python on a request path is HIGH) → **ASK → D4**.
- **MUST** — Back-to-back code steps that are parts of one job are one step `MERGE_CODE_STEPS`; one job per code step
  (SAB). Two different jobs back to back → **ASK → D5**. Size: ≤ 50 lines passes, 51–150 is moderate, never over 150
  (SAB); use named functions inside.
- **MUST** — Groovy computes and reshapes in-memory data. It does no I/O (HTTP, files, reflection) and makes no
  decision about which steps run: that is a Condition or Branch on the canvas `CODE_SANDBOX_BLOCKED`.
- **MUST** — Declare the output schema and return a map of exactly its keys (e.g. `return [rows: rows]`). The step
  adds the `result` wrapper itself, so later steps read `<step>.outputs.result.<key>`; never return
  `[result: ...]` (that becomes `result.result`) CHECK_43
  `CODE_OUTPUT_KEY_UNDECLARED`.
- **MUST** — Read optional inputs with `binding.hasVariable('x')` (blank inputs are dropped) CHECK_42.
- **MUST NOT** sleep (the heaviest check) CHECK_87. **MUST NOT** build strings with `s = "${s}…"` in a loop
  `GSTRING_ACCUMULATION`.
- **SHOULD** — Use a map, not `.find{}` inside a loop; avoid `.unique()` on big lists; use `JsonSlurperClassic`, not
  `JsonSlurper`; `as double` before arithmetic on values that may be text.
- **MUST** — With `log.*` in the script, turn Capture stdout on CHECK_61.

## 10. Analytics and SQL

- **MUST** — Every query narrows with WHERE or LIMIT (a single-row aggregate needs neither); LIMIT ≤ 10,000; page grouped queries (default 20 rows) CHECK_9
  `SQL_LIMIT_HUGE` `ANALYTICS_DEFAULT_PAGE`.
- **MUST** — Exclude deleted records (`deleted = false`; add `OR deleted IS NULL` where the column can be empty); set the group; no comments in the SQL; OFFSET only with
  a stable ORDER BY on a real column `SQL_NO_DELETED_FILTER` `SQL_MISSING_GROUP` `SQL_COMMENT` `SQL_OFFSET_NO_ORDER`.
- **MUST NOT** run TRUNCATE, or DELETE / UPDATE without WHERE `DESTRUCTIVE_SQL`.
- **SHOULD** — Keep joins few CHECK_24; analytics needs Enable Reporting on the object `ANALYTICS_NOT_REPORTING`.

## 11. Files, Excel and LLM

- **MUST NOT** write to Excel or append files inside a loop: write CSV pages and convert or append once after the
  loop (measured 18.6 h → 15 min) CHECK_74 `APPEND_IN_LOOP`. Turn streaming on CHECK_77.
- **MUST** — Export records (and analytics exports): file type in upper case (`XLSX`, `CSV`) and fields as
  `properties_<field>`. Excel write steps take their own `fileType` values (`xlsx`, `xls`).
- **MUST** — Ask the LLM for structured JSON and deserialise it in the next step CHECK_17. Several items per prompt (**ASK → D8** for fan-out);
  a fan-out of LLM calls has a rate or concurrency limit CHECK_18 `LLM_FANOUT_UNLIMITED`. Model id and
  `max_tokens` come from environment variables (team rule: they change per environment and model). Never ask a model for epoch timestamps `LLM_EPOCH_DATES`.
- **SHOULD** — Keep prompts together and visible: in the automation's one Create variables step (CHECK_59 fails a
  second top-level one), under a key named `prompt` (team rule).

## 12. Schedules and triggers

- **MUST** — Run schedules at most once a minute (how often: **ASK → D10**); at ≤ 15 minutes apart, turn "Trigger in sequence" on CHECK_55
  `SCHEDULE_OVERLAP`. Cron schedules hand `scheduleTime` / `lastJobTime` as UTC text: parse them as UTC; interval schedules use
  `inputs.timezone` when set, else UTC; `lastJobTime` is missing on
  the first run after a deploy or unpause, so guard it `SCHEDULE_TIME_ZONE` `LASTJOBTIME_MISSING`.
- **MUST** — An incremental window `[lastJobTime − lag, scheduleTime − lag)` must not pick up the run's own writes
  `SCHEDULE_REQUALIFIES_OWN_WRITES`. It also loses the window of a run that failed (the next `lastJobTime` is still
  its start). When a lost window matters (SAB AUT-16b: a Blocker for syncs), keep your own watermark: the latest
  record read, moved only after the writes succeed, with a small overlap and upsert writes.
- **MUST** — A record-triggered automation that writes its own object has a condition that stops the echo; the
  object has webhooks on CHECK_83 `RECORD_TRIGGER_SELF_LOOP` `RECORD_TRIGGER_WEBHOOK_OFF`.
- **MUST** — Wait for signal always has a timeout CHECK_65.
- **SHOULD** — Durable runs do not hold big outputs (1,000+ rows, file text) across waits: every step output stays in
  Redis until the run ends `BIG_DATA_HELD_ACROSS_WAIT`.

## 13. Logging and settings

- **MUST** — For busy flows (schedules, triggers, webhooks, anything with a data loop or a batch call):
  `enableRunLogging: true`, `enableNodeLevelLogging: false`, `enableVariableLogging: false`. Node logging off also
  removes per-step times from run history, so turn it on to debug or measure, then off again `LOGGING_ON`. Audit
  trail needed → **ASK → D12**. Failed runs are still recorded.
- **MUST** — Logging off on every step that carries a credential `LOGGING_SENSITIVE`.

## 14. Readability (the Best Practice Usability score)

- **SHOULD** — ≤ 40 steps (SAB pass band); never 75+ (CHECK_32). Split into named child automations (**ASK → D21**).
- **SHOULD** — Replace IFs nested in IFs or loops by one Branch step CHECK_22, **only when the arm conditions exclude
  each other**: a Branch runs every arm whose condition is true, in parallel. Every condition has a description, and
  every Branch a default arm that does something `BRANCH_DEFAULT_SILENT`. No empty conditions CHECK_54.
- **MUST** — One Create variables step (except inside branches); every variable is set, and declared in the step's
  schema CHECK_59/49 `VAR_NOT_IN_SCHEMA`.
- **MUST** — Remove skipped steps and unused **read** steps before saving CHECK_45/1.
- **MUST** — Names by the SAB standard: automation `<Area> - <Verb> <Object>` (Title Case); each step label starts
  with a verb and says what it does (`Fetch open invoices for the vendor`); variables and callable inputs camelCase.
  Never `dataSource12`, `variable20` or a connector's default step title.

---

## 15. Design (SAB checklist AUT and DES)

- **SHOULD** — Independent slow steps (two outside calls, two reads that don't depend on each other) run in parallel,
  using canvas Branch arms that are always true or exclude each other (AUT-10). A failing arm cancels the others, and
  each durable arm costs a queue message: parallelise only what is slow. Parallel arms never write the same variable or object (CHECK_69/72/73
  `BRANCH_SHARED_WRITES`).
- **MUST** — Every value that can be empty (an optional input, a fetch that can find nothing, `[0]` of a list, a
  field an outside system may omit) is checked before use, with a defined result when it is empty (AUT-08).
- **MUST** — Find single points of failure: one connection, one outside system or one record every run depends on.
  Say what happens when it is down, and make that path explicit (AUT-12).
- **MUST** — A sequence used by two or more automations becomes a shared callable (`Common - <Verb> <Object>`).
  Callables that do the same kind of job share one input/output contract; a callable takes only the inputs it needs
  (≤ 8) and its callers depend on that contract, not on its internal steps (AUT-07, AUT-13, DES-07 to DES-11).
- **MUST** — Data syncs reconcile both new and updated records, lose nothing between runs (the window of §12), and
  match records on a stable key, never on a field users can edit (AUT-16a/b/c).
- **MUST** — Set the automation's log level (AUT-03). **SHOULD** — a circuit breaker on high-volume outside calls only
  (it needs at least 100 calls to trip, so it does nothing on low-volume steps).
- **MUST** — Streams: an Update DLQ step on the error path (CHECK_46); concurrency on for stream-triggered automations
  unless events must be handled in order (CHECK_47).

## 16. Traps that save cleanly and fail at run time

Each of these validates, saves and deploys, then gives wrong results or fails. **MUST** avoid all of them.

| Don't | Because | Do instead |
|---|---|---|
| Filter or sort on `createdTime` / `modifiedTime` on a Mongo object | matches or orders nothing `CREATED_TIME_ALIAS` | use the stored keys (`cTm` / `mTm`) the knowledge files name |
| Use a `.__raw__` field path on a Mongo object | it is a search-store path; matches nothing `RAW_SUFFIX_ON_MONGO` | the plain field |
| Mix a CONTAINS/regex branch with other branches in one OR, on an object with reporting on | the read goes to the lagging analytics copy `PATTERN_OR_MIX` | split into two reads, or an indexed EQUAL on a lower-cased copy |
| Leave a sort field out of `fields` with cursor paging | the next page cannot be built `CURSOR_SORT_NOT_PROJECTED` | project every sort field and `id` |
| Project `a.b` and `a.b.c` together | Mongo fails the read ("Path collision") `PROJECTION_PATH_COLLISION` | project the parent only |
| Use Aggregate records on a Mongo object expecting totals | it returns one row per record `AGGREGATE_NOT_AGGREGATING` | analytics on a reporting-on object, or SQL |
| Read `objects` of a "single record" fetch | that fetch returns the record itself `SINGLE_FETCH_OBJECTS` | read the record's fields directly |
| Read `<list>[0]` inside a loop over that list | always the first item `LOOP_SOURCE_INDEX0` | the loop's current item |
| Wire a path back to an earlier step outside a loop body | an unbounded cycle `FLOW_CYCLE` | a While loop with a cap |
| A While with no condition, BREAK or STOP | runs to the 50,000-pass cap `WHILE_NO_EXIT` | §2 |
| Wait for a signal with no duration | waits forever `WAIT_NO_TIMEOUT` CHECK_65 | always a timeout and its path |
| Write `{{ x }}-1` | it is text (`"5-1-1"`), not a sum `ARITHMETIC_AS_TEXT` | `={{ x }}-1` |
| Two automations whose writes trigger each other | an endless chain `TRIGGER_CYCLE_ACROSS` | a condition on the trigger that stops the echo |
| "Run as user" on a call from a page, agent or API | works only when the run is the system user `RUN_AS_NEEDS_SYSTEM_USER` | run the call from a schedule or trigger, or drop run-as |
| Call an automation whose trigger is not callable | the deploy refuses it `CALL_TARGET_NOT_CALLABLE` | give it a callable trigger |
| "Schedule a callable" with a repeated name and "Cancel existing" on | each schedule cancels the last `SCHEDULE_NAME_COLLISION` | a name that includes the record or job id |
| A literal cache key on a per-item step | every item gets the first answer `CACHE_KEY_CONSTANT` | the item's id in the key |
| "Evict node cache" with no key, or evict all | a SCAN of the shared Redis every run `CACHE_EVICT_SCAN` | evict one key |
| A rate-limit unit that is not a time unit name | every run fails `RATE_LIMIT_BAD_UNIT` | `SECONDS`, `MINUTES`… as the resiliency skill lists |
| A concurrency limit (bulkhead) with no lease time | permits leak when a run dies `BULKHEAD_NO_LEASE` | set the lease |
| `log.*` in code without Capture output, or `log.debug` / `log.trace` | the step fails `CODE_LOG_WITHOUT_CAPTURE` | Capture output on; `log.info` / `log.warn` |
| Name-based UUIDs as ids | the same id every run `UUID_NAME_BASED` | random UUIDs, or the natural key |
| HTTP from code with no timeout | a hung server holds the step `CODE_HTTP_NO_TIMEOUT` | no HTTP in code (§9); if unavoidable, a timeout |
| A time filter in analytics on an object without time-series records | the filter is ignored `ANALYTICS_TIMEFILTER_IGNORED` | filter on a stored date field |
| IREGEX, MIN_LENGTH, MAX_LENGTH or WITHIN in analytics | no SQL form; the step fails `ANALYTICS_UNSUPPORTED_OP` | other operators |
| A SQL `:name` placeholder with no `record` entry | NULL or a syntax error `SQL_PLACEHOLDER_UNBOUND` | bind every placeholder |
| Ask "Call LLM (AI Agent)" for a JSON array | only the first `{…}` is kept `LLM_ARRAY_ANSWER` | ask for an object holding the array |
| "Send notification" with no template id | sends nothing, reports success `NOTIFICATION_NO_TEMPLATE` | set the template |
| Read a Create variables step that has no variables | always empty `EMPTY_VARIABLES_READ` | declare the variables |
| Agent-chat automations: Get session variables with no names; a reply with no Case; implementing the platform's Publish Response / Publish Interface | the step fails, the reply reaches nobody, or the platform picks your automation for its own calls `CHAT_SESSION_GET_EMPTY` `CHAT_NO_CASE` `CHAT_INTERFACE_HIJACK` | see the review skill's chat-and-agent-steps reference |

## Self-check before you hand over (every automation, every change)

Tick each item, or say why it does not apply:

- [ ] Runtime fits the caller (§1); in-memory automations are short, with no long work or delay > 2 min
- [ ] No per-item read, write, HTTP, LLM, analytics or child call inside a For-each; bulk writes per page; children through a chunked batch call
- [ ] Every For-each has a mapped list; every While has a cap and advances; Capture Iterations off
- [ ] Every fetch: indexed filter, explicit page 2,000–10,000 (or the exact small number), cursor paging, projection
- [ ] No "Update record by id" where fields would be lost; upserts on stable keys; bulk `errors` read
- [ ] Every external call: timeout, error path, retry only where safe; ≥ 60 s calls are async
- [ ] No literal secret, URL, host, connection id, model id or limit; every `__ENV__` exists; logging off on sensitive steps
- [ ] No SQL splicing, no internal hosts, no `skipPermissionCheck`, identity from `__USER__`
- [ ] Consecutive Groovy merged; output schema declared; `binding.hasVariable`; no sleep
- [ ] Node and variable logging off on busy flows
- [ ] Saved, Best Practice panel **≥ 90**, every remaining issue fixed or explained
- [ ] `automation-review` on the saved draft: no HIGH or MEDIUM left (or each accepted by the user in writing)
- [ ] LOGIC-RULES self-check: acceptance cases written first, every case run, effects read back
- [ ] Appendix rows checked for every kind of step used
- [ ] Nothing deployed unless the user said so
