# Automation rules: appendix

Every `automation-review` engine rule that AUTOMATION-RULES.md does not name, generated from the skill's `checks.md`
(regenerate with `tools/gen_appendix.py` when the skill changes). Read it as a lookup table while building: before
you add a step of a kind listed here, check its rows. **Applies only if** is the condition under which the rule is
real; outside it, the rule does not apply. Severity: H = wrong results, data loss, security or failure at scale;
M = real cost or a likely bug; L = tidiness.


## 1. Indexes and how a query is built

| Sev | Rule | Problem | Applies only if | Fix |
|---|---|---|---|---|
| H/M | `INDEX_WEAK` | Only the built-in "created time" index narrows the query; the exact-match fields are checked record by record | the object can grow (a 20-row config table needs nothing). HIGH in a loop, an app-callable or a schedule | add the suggested index |
| M | `DEFAULT_ID_SORT` | No sort (so "newest by id") and only a low-variety field narrows: every match is sorted to find the newest | the step reads one record or a small page | index `{field, id:-1}`, or sort by an indexed field |
| M | `UNSUPPORTED_OPERATOR` | WITHIN / MIN_LENGTH / MAX_LENGTH have no Mongo form and fail the step | — | GT/LT, or store the length |
| L | `INDEX_PARTIAL` | The best existing index covers only some of the exact-match fields | the step is hot or the object big | extend that index with the missing fields |
| L | `SORT_NOT_INDEXED` | The filter uses an index but the sort field is not in it, so matches are sorted in memory | the result can be large | add the sort field after the exact-match fields |
| L | `BETWEEN_EXCLUSIVE` | BETWEEN leaves out both ends unless set inclusive | the ends matter (dates, amounts) | set inclusive, or GTE + LTE |
| L | `OR_EQUAL_SAME_FIELD` | An OR of equals on one field | — | one "is one of" (IN) filter; also check spellings (`SPELLING_VARIANTS`) |
| L | `FILTER_WRITE_NO_SORT` | Update/delete by filter with no sort: all matches are sorted by id first | many records match | sort by an indexed field |

## 2. Reading records: pages, limits, fields

| Sev | Rule | Problem | Applies only if | Fix |
|---|---|---|---|---|
| M | `COUNT_VIA_FETCH` | Records fetched only to count them | — | Count records with the same filter |
| M | `REFETCH_AFTER_CREATE` | Get by id of a record the flow just created | — | use the create step's output |
| M | `DISTINCT_NO_PERMISSION` | Fetch distinct values in an app/agent/API-callable automation skips record permissions | users should only see their own records | filtered fetch, then dedupe |
| M | `SPELLING_VARIANTS` | One step matches several spellings of a value (`PUNCH_OUT`/`PunchOut`), another lists fewer for its value: records in the missing spelling are skipped | the spelling exists in the data (say "if the data has it") | add the spelling, or normalise the data once |
| L | `FETCH_NO_PROJECTION` | All fields fetched in a loop or a ≥ 5,000 page | only some fields are used later | `fields: ["properties.<key>", …]` |
| L | `SORT_DIRECTION_TOP1` | A one-record lookup sorted ascending with an upper bound returns the earliest record in the window, not the latest | the latest is what the step means | sort descending, or pair by a shared id |
| L | `LATEST_BY_MTM` | "The latest" record picked by modified time (one row, `mTm` descending) is the one anyone touched last: a refresh job, an import or a liveness check bumps old records. Seen 2026-09-01: a stale connection was bound | other writers touch these records, and you want the newest | sort by `cTm`, or filter on a status |

## 3. Saving records

| Sev | Rule | Problem | Applies only if | Fix |
|---|---|---|---|---|
| M | `WRITE_THROUGH_SESSION` | The write happens in the background; failures appear only in server logs | the data must not be lost | turn it off |
| M | `OUTPUT_FIELD_MISSING` | A later step reads an output the step never returns (`success` of a delete, `object` of update-fields, `objects` of delete-records…) | — | read the real output (`success.t1`, `count`, `result.<k>`) |
| M | `LOOP_UPDATE_SAME_VALUE` | The same constant update for every fetched record, one call each | — | one Update records by filter |
| M/L | `BULK_UPSERT_PER_ROW` | Bulk upsert costs 2 calls and 4 database operations per row | the list is data-driven | bulk create on a primary-key object, or bulk update |
| M | `UPDATE_UNKNOWN_FIELD` | An update names a field the object does not have: it creates a new property | — | fix the field name |
| M | `REPLACE_BY_DELETE_CREATE` | A record is replaced in two writes: delete by a key, then create it again with the same key. If the create fails nothing is left; two runs at once (a double tap, two tools) leave two records, and a single fetch then reads either | one record per key is intended | one Create or update record keyed on that field (make it the object's unique key) |
| M | `REPLACE_FROM_UNCHECKED_API` | The replace above runs on data from an HTTP call nothing checked: a 200 that carries an error, or an answer without the expected list, deletes the saved rows and saves an empty set (the user is then told there is nothing) | the code between them turns a missing list into an empty one (`?: []`) rather than failing | check the answer has the expected list before deleting (a condition, or `throw` in the code step) so the caller's error path runs and the saved rows stay |
| M | `WRITE_NO_PAYLOAD` | A write with nothing to write | — | map the fields |
| M | `BLANK_OVERWRITE_FROM_RESPONSE` | An update writes fields from an HTTP or app call's answer with "skip if blank" off (the default) and nothing checks that the answer has the data: a 200 with an empty body blanks the saved values. Seen 2026-08-05: carrier and status fields wiped by a tracking API's empty answer | the answer can lack the fields (an API that answers 200 when it has nothing) | `skipIfBlank: true`, or stop when the answer lacks the fields |

## 4. Loops, conditions and branches

| Sev | Rule | Problem | Applies only if | Fix |
|---|---|---|---|---|
| M/L | `LIST_RELOGGED_PER_ADD` | With variable logging on, every "add item" re-logs the whole list: log volume grows quadratically | MEDIUM when the list gets long | `options.disableLogging: true` on the Create list step |
| M | `LOOP_NESTED_DEEP` | A loop inside two data-driven loops: work multiplies | — | flatten with a lookup map, or move work out |
| M | `SKIPPED_CONTROL_STEP` | A skipped IF (always takes "no"), loop (body never runs), break, continue or call changes the flow | — | delete it or un-skip it |
| M | `CONTAINS_ON_LIST` | CONTAINS on a list pill tests a substring of the list's text | — | "is one of" (IN), or loop |
| M | `CONDITION_EMPTY` | An IF with no valid condition (nested groups too) always takes "no" | — | add the condition |
| M/L | `COUNT_GATE_SKIPS` | An IF in a loop skips the item unless a count is > 0 (MEDIUM when two counts are ANDed): rows with a valid 0 go missing | 0 is not a legitimate value for that count | gate on what must exist (the paired record) |
| M | `EXISTS_ON_LIST` | EXISTS / MISSING on a list tests only null: an empty list "exists" | the pill is a list | test `{{ …[0].<field> }}` EXISTS |
| M | `CAPTURE_ITERATIONS` | "Capture iterations" on a loop stores every pass's data | testing is done | turn it off |
| M | `DEEP_OFFSET_SQL_IN_LOOP` | SQL OFFSET paging in a loop gets slower per page | — | keyset paging (`WHERE key > :last`) |
| L | `NESTED_CONDITIONS` | IFs nested inside IFs | — | one branch step |
| L | `BATCH_SIZE_BIG` | A for-each batch size above 1,000 | — | ≤ 1,000 |

## 5. Calls between automations

| Sev | Rule | Problem | Applies only if | Fix |
|---|---|---|---|---|
| M | `BATCH_NOT_DISTRIBUTED` | A waiting batch call with in-memory children not spread over servers | — | `distributeWorkflowLoad: true` |
| M/L | `RETURN_IN_NON_CALLABLE` | "Return data" in a scheduled or record-triggered flow: nobody receives it; on an error path it ends the run quietly (MEDIUM) | — | let it fail, or alert |
| M | `SIGNAL_ACROSS_RUNTIMES` | An in-memory run (API endpoint, in-memory schedule) waits for a signal from a child it started without waiting: that child runs durable on any worker, and its signal can land where the waiting run is not. Seen 2026-09-06 | the child emits the signal the run waits for | run the child in memory too ("Trigger Workflow With RunTime Type": IN_MEMORY), or wait for the call |
| M | `SCHEDULED_CALL_FIXED_START` | A recurring or cron "Schedule a callable" with a typed start time: once that time is past, the scheduler's misfire rule fires it at once (seen 2026-07-14: two unexpected sends) | — | leave the start empty, or compute it |

## 6. Schedules, triggers and automation settings

| Sev | Rule | Problem | Applies only if | Fix |
|---|---|---|---|---|
| H | `SCHEDULE_SECONDS` | A schedule more often than once a minute | — | ≥ 1 minute, with "Trigger in sequence" |
| M | `SCHEDULE_LEGACY_SEQ_KEY` | Only the old sequential time key is set: the lock is 30 minutes | — | set "Run Time-Duration Limit" (`maxWaitTime`) |
| M | `POLL_INTERVAL_SHORT` | A connector polling trigger more often than once a minute (`intervalType: seconds`): every poll calls the app's API on the connection; when the app answers 429 the poll is skipped, and every automation on that connection stops getting events. Seen 2026-10: a mail trigger every 10 s hit 429 and no automation on the connection ran for 16 hours | — | every minute or more (the default is 1 minute) |
| M | `RUN_LOG_OFF_SWALLOWED` | Run logging off and a step continues on error: runs that hit an error are not recorded | — | keep run logging on |
| M | `SCHEDULE_DAYS_INTERVAL` | A schedule every N days where N does not divide 30: builds before the 2026-10 fix turn it into a cron that fires every gcd(30, N) days (seen 2026-10-16: a 29-day schedule ran daily) | the environment's build predates the fix | check the next fire times, or a cron expression |
| L | `TRIGGER_CONDITION_RUNS` | A trigger condition still creates a run for every event (it ends at once when false) | the event volume is high | narrow the trigger, or batch |
| L | `SETTING_NO_EFFECT` | Circuit breaker, default route, or a run timeout in a flow with no loop: no effect at run time | — | remove it (or rely on step settings) |
| L/M | `TOO_MANY_STEPS` | 75+ / 175+ steps | — | split into sub-automations |
| L | `MAIL_TRIGGER_EXTRA_EVENTS` | An Outlook new-mail trigger listening to Updated (or Deleted) too: reading, moving or flagging a mail starts another run (two runs per mail seen). Changing it later and redeploying keeps the old subscription | — | Created only; after a change, re-create the subscription |

## 7. Step settings: error handling, retry, cache, limits

| Sev | Rule | Problem | Applies only if | Fix |
|---|---|---|---|---|
| M | `STEP_ERROR_IGNORED` | `fallbackMode` says continue/manual but `options.stepError` does not: the run still stops on an error (only `stepError` counts) | — | set `options.stepError` |
| M | `CONTINUE_DEAD_END` | CONTINUE on a step with nothing after it | — | STOP, or check its outputs after |
| M | `CACHE_KEY_BLANK` | Cache on with no key: never caches | — | a key from every input that changes the answer |
| M | `CACHE_KEY_VOLATILE` | The key holds a per-run value (run id, current time): nothing is ever reused | — | business inputs only |
| M | `CACHE_TTL_INVALID` | Time-to-live not whole seconds: nothing is stored | — | e.g. `"3600"` |
| M | `RETRY_DEAD_FILTER` | The retry condition reads only success fields: retries happen only after a failure, when those fields do not exist, so it never retries | — | test `status` / `status_code` / `exceptionClass` |
| M | `TIMEOUT_CONFIG_IGNORED` | A step timeout on a step type that ignores it (it works only on app connector steps and analytics Execute SQL) | — | `requestTimeoutInSecs` on HTTP, or remove it |
| L | `CACHE_STATIC_READ` | An app-callable reads with constant inputs on every run | the data can be a few minutes old | cache it with a TTL |
| L | `LOG_POLICY_SILENT` | Log policies set, but the automation's log level is unset: they never fire | — | set the log level |

## 8. Code steps, pills and formulas

| Sev | Rule | Problem | Applies only if | Fix |
|---|---|---|---|---|
| H/M | `PYTHON_ON_HOT_PATH` | A Python step on a request path (an API endpoint; HIGH in an API policy, which runs on every API request) or per item: each Python step is a separate process on a shared Python service with a few slots per pod, so callers queue. Seen 2026-10-06: a policy signing a JWT in Python, 20,402 runs averaging 26 s, the service at 95% CPU | — | Groovy for light work (signing, formatting); one Python step over all items |
| M/L | `GROOVY_UNIQUE` | `list.unique()` compares every element with every other (69,875 codes took 28.9 s) | MEDIUM when fed by a ≥ 5,000 page | `new LinkedHashSet(list) as List` |
| M | `CODE_NESTED_LOOKUP` | `.find{}` over one list inside a loop over another: quadratic | — | build a map once |
| M | `CODE_QUADRATIC_STRING` | In a code step, `x = x.substring(k)` / `x = x.drop(k)` / `x = x[k:]` inside a `while` loop: every pass copies the rest of the text, so a long document costs length² (seen 2026-09-12: a document chunker caused 323 full GCs in 5 minutes) | the text can be long (a document, a page, a file) | walk an index over the text, or split it once |
| M | `GSTRING_RESULT` | A `"${…}"` value in the returned map is saved as `{bytes, strings, values}` | — | `.toString()` |
| M | `CODE_UNGUARDED_PARAM` | A parameter that can be empty (optional input, `[0]`, a single fetch) read without a guard: "No such property" | the value can really be missing | `binding.hasVariable('x') ? x : default` |
| M | `SLEEP_IN_CODE` | A sleep in a code step holds a thread | — | a delay step or retry settings |
| M | `TEMPLATE_WHITESPACE_PILL` | A single pill with spaces around it arrives as text, not as its type | — | remove the spaces |
| M | `FORMULA_SUM_TEXT` | SUM/MAX/MIN/AVERAGE over an environment value: env values are text, so they are ignored | — | `+` or `VALUE()` |
| M | `TO_JSON_ON_OBJECT` | "Deserialise" on a value that is already an object returns `{}` | — | drop the step |
| L | `UNUSED_OUTPUT` | A step whose output nothing uses | it is not a deliberate existence check | remove it |
| L | `SKIPPED_STEPS` | Skipped steps left in the flow | — | delete them |

## 9. Analytics and SQL

| Sev | Rule | Problem | Applies only if | Fix |
|---|---|---|---|---|
| H | `ANALYTICS_IN_LOOP` | An analytics query per item | it is per item (for-each) | one query before the loop |
| M | `ANALYTICS_NO_RECORD_PERMISSION` | Analytics on object data in an app/agent/API-callable automation skips record permissions | users should only see their own records | filter by owner, or use storage reads |
| M/H | `SQL_NO_WHERE_LIMIT` | SELECT with neither WHERE nor LIMIT (HIGH in a loop or schedule) | not a single-row aggregate | filter and bound it |

## 10. External calls, files, AI, messages, webhooks

| Sev | Rule | Problem | Applies only if | Fix |
|---|---|---|---|---|
| H | `EXCEL_WRITE_IN_LOOP` | Writing to one Excel file page by page rewrites the whole workbook every time (quadratic) | — | one CSV per page + one merge, or Export records |
| H | `EXPORT_FILETYPE_CASE` | A lower-case export file type fails the export | — | `XLSX` / `CSV` |
| H | `EXPORT_FIELD_NAMES` | Export field names without `properties_` come out empty | — | `properties_<key>` |
| M/L | `HTTP_IN_LOOP` | An HTTP call per item of a for-each, with no cache (a while loop's own page call is its pager and is not flagged) | MEDIUM in a data-driven for-each | a bulk endpoint, or a cache keyed on the item |
| M | `RETRY_AFTER_UNCHECKED_CALL` | On an error path, a waiting call to another automation (a token refresh, a re-login) whose answer nothing reads, then the retry: a called automation that answers a failure ("no sponsor file") instead of failing leaves the retry on stale data, and the real reason is lost | open the called automation: it has a Respond step that reports a failure as a normal answer | a condition after the call: go on only when its result says it worked; otherwise stop with its message |
| M | `HTTP_MULTIPART_ON_REST` | A multipart content type on the plain REST step | — | the multipart variant of the step |
| M/L | `DOWNLOAD_IN_LOOP` | A download per item | it is the same file each time | download once before the loop |
| M | `EXCEL_EXTRACT_WHOLE_SHEET` | A whole incoming sheet extracted into one output | the sheet can be big | bound the end row, or a row loop |
| M | `RESEND_EACH_RUN` | A schedule messages each record a fetch picks, the fetch has no moving window (no range on a pill), and nothing marks the records afterwards: the same people get the message every run (seen 2026-09: reminders kept going out hourly after the acknowledgement) | the fetch's filter does not already drop records once handled (a status a person or another automation changes) | set a sentAt or status on the record and filter on it |
| M/L | `BASE64_INPUT` | A callable takes a file as base64 text (an input named `base64`, `fileB64`, `imageData` …): the bytes, a third bigger, sit in the run's saved data, in every step that maps them and (Full trace, MEDIUM) in the run log. Seen 2026-10-28: photos passed step to step as base64 grew run-log data from 12.5 GB to 54 GB in 30 minutes | the input really carries file content (not a flag or a name) | take a file reference (`fileDetails`, a file id) and read the file where it is needed |
| M/L | `SLACK_RESULT_UNCHECKED` | Slack answers HTTP 200 with `ok: false` (invalid_auth, not_in_channel) and the step still succeeds (only `channel_not_found` is handled): a broken alert goes unnoticed. MEDIUM in an alert or monitor automation. Seen 2026-10-21: a trigger stopped for 10 days and its alert never arrived | the message matters (an alert, a notice someone waits for) | check `outputs.ok`, and fail or alert another way |
| M | `PUBLIC_URL_LONG_EXPIRY` | A public link asked to live more than 12 hours: a signed link dies when the storage service's session ends, often within hours (seen: 72 h links dead in 12 h, 167 h in 5 h) | the link is sent to people or saved to open later | make the link when it is opened, or send a platform file link; inside the platform, pass the file |
| L | `HTTP_RESILIENCE` | An external call without a timeout, retry or error path. A timeout of -1, 0 or blank is no timeout (the 300 s default); in an automation a caller waits for, a missing timeout is `HTTP_NO_TIMEOUT_WAITED` instead | — | timeout, backoff retry on transient errors, an error path |
| L | `HTTP_NO_AUTH` | An unauthenticated call | the API supports authentication | add it |
| L | `EXCEL_NO_STREAMING` | `useStreaming: false` (the platform forces streaming on by default) | — | `true` |

## 11. Security

| Sev | Rule | Problem | Applies only if | Fix |
|---|---|---|---|---|
| M | `IDOR_USER_INPUT_CHECK` | The same input, but a step also reads the signed-in user | — | open that step and confirm it rejects a mismatch |
| M | `CODE_DANGEROUS_CALL` | Code that runs processes, evaluates strings, fetches URLs directly, or unpickles data | — | a platform step |
| M | `RETRY_NESTED` | A retry loop in the code and retry on the step: failures multiply (n × m calls), and nothing tells a 401 from a 503 | — | retry in one place, only for 429/5xx/timeouts |

## 12. Object definitions (reported once per object)

| Sev | Rule | Problem | Applies only if | Fix |
|---|---|---|---|---|
| L | `INDEX_ON_DELETED_FLAG` | An index includes `d`, which no storage query filters on | drop `d` at the next rebuild | index-design.md |

## 13. Chat flows, identities, mappings and journeys (added 2026-10-24, from a real review)

| Sev | Rule | Problem | Applies only if | Fix |
|---|---|---|---|---|
| M | `MAPPING_NAME_MISMATCH` | A field is filled from a sibling field of the same thing (`propertyId` from `propertyType`), or a masked field from raw data | the names really refer to different things | map the matching field |
| M | `VALUE_MISMATCH_ACROSS` | From `crossCheck` over several automations: one writes `'X'`, another compares `'Y'`, which nothing writes and differs only in case or one character ("IBAAN" vs "IBAN") | — | use one spelling, ideally one shared constant |
| M | `CHAT_MULTI_RESPONSE` | Publish Response with several replies: they are language alternatives, only one is ever published | — | one Publish Response per message |
| M | `CHAT_SUCCESS_AFTER_CONTINUE` | A step continues on error and a later reply says it worked, with nothing checking that step in between | — | check the step's result before replying |
| M | `CHAT_ASYNC_MESSAGEID` | An async Publish Response returns no `messageId`, yet a step reads it | — | async off, or do not read it |
| M | `CHAT_SEND_RESULT_PILL` | A step reads `result` of Send message, which returns `sent` | — | read `.sent` |
| M | `CHAT_USERINPUT_EMPTY_CHECK` | A condition tests a card's `userInput` for empty; a card that does not wait returns `"NONE"` | — | compare with `"NONE"` |
| M | `CHAT_REPLY_WRONG_ARM` | A reply reads a step that runs only in another branch arm or an error path: empty or stale here | — | one reply per arm |
| M | `SESSION_VAR_BIG_VALUE` | A whole list or step output stored in a session variable: it is saved with the case and loaded again on every turn (seen 2026-09-30: 6.8M characters, OutOfMemoryError) | — | store an id or the few fields needed |
| L/M | `GET_WITH_BODY` | A GET request with a body (most servers ignore it); MEDIUM when the body holds a secret-named key | — | query parameters, or POST; take the secret out |
