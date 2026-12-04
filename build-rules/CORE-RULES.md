# Core rules: every asset type

These apply to every UnifyApps config: automations, objects, apps, agents, APIs, connections, pipelines, graphs,
decision tables and anything else. The asset files add to them; they never relax them. Tags: README.md.

## 1. Security (from `ua-secure-by-default`, the review skills and the app rulebook)

- **C1 MUST — Locked by default.** Apps and pages are private; objects keep the permission filter; APIs and webhooks
  have authentication. Public access, `skipPermissionsFilter`, `skipPermissionCheck`, Global Access or No Auth only
  when the user asks in their own words → **ASK D14, D15**.
- **C2 MUST — Identity from the server.** Who is acting comes from the platform (`__USER__` / `USER.id` /
  the session), never from a page input, request field, tool argument or URL parameter. Those say *which* record, never
  *who* is asking. Check the owner before a read or write of user-owned data.
- **C3 MUST — Check state where it is stored.** Before a step that depends on approved, paid, in stock or under
  quota, read that state again from its record in the same run. A flag the caller sent is a claim, not a check. Prices,
  totals and eligibility are worked out on the server.
- **C4 MUST — Only the fields and rows this request needs.** Writes set named fields, never a whole object the caller
  sent (never owner, status, amount or role from the caller). Reads return only what the screen or caller uses.
- **C5 MUST — No secret is typed into anything**: no token, key, password or signing secret in a step, variable,
  code, agent instruction, record, page, prompt, plan or report. A secret for calling a system lives in a
  **connection** or a **sensitive environment variable**; a credential that must be stored per record goes in a Secure
  field (OBJECT-RULES §4). A step that carries a secret has its logging off, or its key name in the tenant's Masking
  Keys (either clears CHECK_2; a secret **header** needs a sensitive env var plus logging off, since CHECK_2 does not
  see header names). Never log a whole request, response or caught error: each carries its headers.
- **C6 MUST — Outside text stays text.** Record values, user input, file names, AI answers and data from other systems
  never go into HTML, script, CSS, a SQL string, a URL that something opens, or a host to call.
- **C7 MUST — Personal data.** Mark PII fields; mask PII in logs, knowledge and agent queries; no personal
  identifiers typed into configs.
- **C8 MUST — Least privilege.** Roles grant only what the requirement names; the users/teams/roles record types go
  only to admins; a tool, connection or API can read where reading is enough.
- **C8a MUST — Validate every input on the server.** Every API, webhook, tool and callable input declares its type,
  max length, numeric range, allowed values and array cap; invalid input is rejected with a clear error, never
  silently cleaned (OWASP Input Validation Cheat Sheet; OWASP API4:2023).
- **C8b MUST — Log security events.** Authentication failures, permission denials, rejected signatures and privilege
  changes leave a record, without tokens or PII; caller text is truncated and stripped of line breaks before it is
  logged (OWASP Logging Cheat Sheet; OWASP Top 10 2025 A09).

## 2. Bounded data: never load more than the job needs

- **C9 MUST** — Every read is bounded: a filter that narrows on an indexed field (a small fixed object needs no
  index), an explicit page or limit (never the silent default of 20, never above 10,000 rows), and a date window on
  anything that grows every day.
- **C10 MUST** — Filter, sort, count and aggregate at the source (the query), never after loading everything.
- **C11 MUST** — Pass ids or small payloads between steps, automations, agents and pages, never whole pages of
  records, whole files or full tool outputs.
- **C12 MUST** — No unbounded fan-out: batch calls, parallel children, agent tool loops and LLM calls are chunked or
  rate-limited → **ASK D8, D23** for the numbers.

## 3. Time: who waits, and for how long

- **C13 MUST** — Anything a person or a caller waits for (a page, an agent tool, an API) answers in 1–2 s in normal
  use and never runs long work. Callers give up at 5 minutes (an API at 300 s).
- **C14 MUST** — Work that can take ≥ 60 s runs asynchronously (a durable run, async HTTP, start-and-poll) →
  **ASK D18** for how the caller learns the result.
- **C15 MUST** — No delay over 2 minutes in anything a caller waits on; every wait has a timeout.

## 4. Failure: every dependency can fail

- **C16 MUST** — Every call to another system has a timeout, an error path, and a status check (a 200 can carry an
  error).
- **C16a MUST** — Retry at one layer only: when a parent retries a child, the child does not retry the same call too
  (layers multiply: 3 layers × 3 retries = 27 calls). Use exponential backoff, with jitter where the step supports
  it, and honour `Retry-After` on 429/503. Interactive callers retry little and fail fast; background jobs back off
  longer (AWS Builders' Library "Timeouts, retries and backoff with jitter"; Google SRE ch. 21; Azure Retry pattern).
- **C16b MUST** — Fail closed: a failed authentication, permission or signature check denies. Errors shown to a user or
  returned to a caller carry one plain sentence, never a stack trace, a raw downstream body, a query or another
  record's id (OWASP Top 10 2025 A10).
- **C17 MUST** — Anything that can run twice (retries, schedules, webhooks, re-deploys, a user clicking twice) is
  idempotent: upsert on a stable natural key, or a duplicate check. Retry only reads and idempotent calls → **ASK D7**.
- **C18 MUST** — Partial failure is recorded, never silent: rejected rows, failed items and skipped pages leave one
  failure record (per page or per run) that carries enough to **replay** it (the input or its id), and an alert fires
  when any appear. The run does not report success it did not have → **ASK D17** for stop vs continue (AWS Builders'
  Library "Avoiding insurmountable queue backlogs").
- **C18a MUST** — A flow that changes several systems records each completed step and how to undo it; undo steps are
  idempotent; irreversible steps (a payment, an email, an external post) run only after every check has passed
  (Azure Compensating Transaction pattern).
- **C19 MUST** — Every loop and repetition has a cap: while loops, agent iterations and tool calls, retries,
  pagination. The platform's own caps are silent.

## 5. Repetition: no work per item that could be done once

- **C20 MUST** — No database read, write, query, HTTP, LLM or child call per item. Read once (by a list of ids),
  write in bulk, call children in chunked batches.
- **C21 SHOULD** — Cache repeated reads of slowly changing data (with the user in the key when the result is
  per-user). Never cache a write, a send, approval state, stock or prices → **ASK D13**.

## 6. Portability: the same config must work in every environment

- **C22 MUST** — No typed environment-specific values: hosts, base URLs, model ids, model limits (`max_tokens`),
  file paths, emails of real people, record ids. Use environment variables (UPPER_SNAKE_CASE, prefixed by system:
  `SAP_BASE_URL`; secrets end `_TOKEN`, `_KEY`, `_SECRET` or `_PASSWORD`). A step's own **connection binding** is
  normal (SAB AUT-01); a connection id typed as text into an input, code or HTTP body is not, and an automation that
  will be promoted must bind a connection that exists in the target environment (`HARDCODED_ENV_REFERENCE`).
  A misspelled or missing env var name reads as empty with no error: check each name exists before building.
- **C23 MUST** — Every environment variable, connection, object, automation and role a config references exists in
  every environment it moves to (check before a changeset). Callers use the **deployed** version of what they call.
- **C24 MUST** — Standard (platform) assets are not changed on a tenant: their fix is a platform change.

## 7. Running cost

- **C25 MUST** — Logging and capture are for debugging, not the default: Capture Iterations off; node and variable
  logging off on busy flows; failures still recorded → **ASK D12** for flows that need a full audit trail.
- **C26 SHOULD** — The cheapest mechanism that does the job: a native step before code, Groovy before JavaScript or
  Python (**ASK D4**), a smaller model before a larger one, one LLM call for several items.

## 8. Change safety

- **C27 MUST** — Agree the design with the user before building (what it reads, writes, calls, and decides).
- **C28 MUST** — Save as draft; publish or deploy only when the user says so, only what they named. Objects, roles,
  indexes and environment variables have no draft: creates and additions the agreed plan names go ahead; deletes,
  removals, type changes and anything the plan did not name need the user's yes (Headless builders report them as
  `needs_confirmation`).
- **C29 MUST** — Before changing or removing anything that exists, find who uses it (automations, pages, agents,
  APIs). Removing a field or renaming an input breaks every caller.
- **C30 MUST** — Prove every write from the read-back the write returns (`wrote`, the saved version), not from the
  tool's word; read index build status until `SUCCESS` and the deployed version after a deploy. A control your tools
  cannot set is reported as `unverified`, never assumed.

## 9. Maintainability (SAB standards)

- **C31 MUST** — Names say what the thing does, follow `sab-review-build` → `standards.md` (automations
  `<Area> - <Verb> <Object>`, inputs camelCase, env variables UPPER_SNAKE_CASE, agent tools `<verb>_<object>`), and
  never `test`, `copy`, `v2`, `final`, dates or people's names in anything deployed → **ASK D6** for object field
  case.
- **C32 MUST** — Every step, condition, tool and task has a label or description saying what it does and when.
- **C33 SHOULD** — Sizes within the SAB "pass" band (automation ≤ 40 steps, code step ≤ 50 lines, nesting ≤ 3, callable
  inputs ≤ 8, call-tree depth ≤ 4). Above it, split into named parts → **ASK D21**.
- **C34 MUST** — Configuration is visible and editable in the builder; nothing a person would need to change is hidden
  in code.
