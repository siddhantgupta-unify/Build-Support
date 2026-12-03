# Decisions: ask, don't assume

Some choices depend on the use case, the client's policy or a trade-off only the user can weigh. The AI does not make
them alone. Before building, it collects every entry below that applies, asks them **in one batched question**
(recommended option first, one line of trade-off each), and records the answers in the project's `STATUS.md`:

```
## Decisions
| # | Decision | Answer | Who | Date |
| D3 | Reporting on `Purchase Order` | on: monthly spend report reads it | <user> | 2026-12-04 |
```

With nobody to ask, use the **Default** and report it as *assumed*. A MUST rule in CORE-RULES or an asset file can
never be decided away here.

---

| # | Decision | Ask when | Options and trade-off | Default |
|---|---|---|---|---|
| D1 | **Runtime of a schedule** | building a scheduled automation | Durable: survives restarts, waits for days, costs more per run. In-memory: lighter, but cancelled by a restart, ≤ 30 min waits, one server's 1 GiB disk | Durable. In-memory only for a short (seconds), frequent, no-file, no-loop job |
| D2 | **How a page reads data** | a page lists or shows records | An automation per section: one place to review, any logic, but a run per page load and the 1–2 s limit. A direct Storage source with server-side filter, paging and permissions: lighter, no logic | Storage source for plain lists; automation when it joins, computes or calls out (current rule 34 says always automation: team to confirm) |
| D3 | **Enable Reporting on an object** | creating an object | On: analytics, SQL and reports work; every write copies the whole record; switching on later needs a backfill. Off: cheaper writes | On if anything reads it through analytics, SQL or a report; off for staging, logs and queues (current rule 15 says always on: team to confirm) |
| D4 | **Code language** | a code step is needed | Groovy: fastest, shared sandbox. JavaScript/Python: own sandbox, slower and costlier; Python is HIGH on a request path; needed for some libraries (data frames, PDF, ML) | Groovy. Python/JS only for a named library, never on a page/API/agent path (current rule 21 bans them: team to confirm) |
| D5 | **Splitting code steps** | two code steps would sit back to back | SAB: one job per code step. `automation-review`: merge back-to-back code steps (fewer runs and logs per item). They agree when the two steps are parts of one job | Merge steps that are parts of one job. Two different jobs back to back: ask whether one step with two named functions is acceptable |
| D6 | **Object field naming** | creating object fields | SAB: snake_case fields (`is_approved`, `approved_at`). Current rule 12: camelCase for variables (fields not stated). Existing objects in the solution may follow either | Follow the solution's existing objects; for a new solution, SAB snake_case |
| D7 | **Retries on calls that change things** | an HTTP POST/PUT, a create, a send | Retry: survives blips, can duplicate (a second order, a second email). No retry: a blip fails the item. Safe retry: upserts and primary-key objects, a retry filter on 429 / 502–504 / transport errors, or an idempotency key the other system honours | Upserts: retry. Plain creates and sends: retry only with a retry filter or an idempotency key; otherwise none, with the reason recorded (CHECK_14 then stays failing: say why, D20) |
| D8 | **LLM and child fan-out** | many items need an LLM or a child automation | One call per item in a loop: slow. A batch call: fast, but provider rate limits and memory. Several items per prompt: cheapest, longer prompts | Several items per prompt; if fanning out, chunks of 10–20 (never above 50) with a concurrency or rate limit. Ask the provider limit |
| D9 | **Page size for big rows** | reading large records (long text, JSON, files) | 5,000 per page is the measured sweet spot for normal rows; big rows hit the 100 MB response cap and memory sooner | 5,000 normal rows, never above 10,000 (the app rulebook's 50,000 predates the read cap); 500–1,000 with a projection for big rows |
| D10 | **How fresh data must be** | a sync, schedule, poll or cache | Every minute: fresh, more runs, overlap risk. Hourly/daily: cheaper, staler | The slowest the business accepts; ≥ 1 min always; "Trigger in sequence" at ≤ 15 min |
| D11 | **Retention and archiving** | an object or log that grows every day | Delete or archive after N days keeps it fast; it deletes data, and some data must be kept by policy | Ask the policy. Never set retention without a yes |
| D12 | **Logging depth** | a flow needs an audit trail or is being debugged | Full trace: every input/output stored (cost, and secrets/PII exposure). Run summary: failures only | Run summary on; node/variable logging off. Full trace only for low-volume flows that need audit, with sensitive steps excluded |
| D13 | **Caching** | a slow read is repeated | Cache: faster, can be stale for its TTL | Cache reference data with a TTL the user names; never cache approval state, stock, prices, or a read that feeds a write |
| D14 | **Public access** | an app, page, API, webhook or file must be reachable without sign-in | Public: no login, anyone with the link. Private: sign-in or a key | Private. Public only when the user asks; then authenticated webhooks/APIs, no personal data on public pages, uploads treated as public |
| D15 | **Permission bypass** | a system or admin automation needs to read across users | `skipPermissionCheck` / Global Access: works across users, removes record security | Keep permissions; run as the system user from a schedule or trigger. Bypass only for a named admin-only path the user approves |
| D16 | **Keys** | creating an object that is upserted or deduplicated | Which field(s) are the natural key; a wrong key merges different records or duplicates the same one | Ask. Never a time, uuid or editable field |
| D17 | **Partial failure** | a run processes many items | Stop on first error: nothing half-done, nothing processed. Continue and record: most items done, failures listed for replay | Continue per page, record failures, alert if any; stop for money and approvals |
| D18 | **Long work and the caller** | something a person starts takes ≥ 60 s | Start-and-poll: the page shows progress. Notify when done: email or in-app message. Wait: not allowed above 60 s | Start-and-poll for pages; a callback or status API for API callers |
| D19 | **Agent model and limits** | building or changing an AI agent | Model card (cost, speed, quality; must be `usable: true`), `topicExecutionModel`, MaxIterations, MaxToolCalls, memory retention, guardrails | The smallest usable model card that passes the evaluation; iteration and tool-call caps always set (AGENT-RULES §4) |
| D20 | **A product Best Practice finding that is wrong here** | the score is < 90 because of one of these | CHECK_1 on a write or send (the side effect is the point); CHECK_28 (2,000 page threshold; 5,000–10,000 is measured best); CHECK_70/71 ("Is present" is true for an empty list); CHECK_14 on non-idempotent calls; CHECK_18 (see D8); CHECK_23 on a batch that does not wait; CHECK_35 when Python is chosen under D4 | Keep the correct config, write the reason in STATUS.md, tell the reviewer. Do not chase the score |
| D21 | **Splitting a big automation or agent** | above the SAB size bands | Split into child automations or agents: readable, reusable, but a deeper call tree and more runs | Split along jobs, call-tree depth ≤ 4 |
| D22 | **Distribute load on a batch call** | a batch call waits for its children | On: spread over servers; a child that returns a file must upload it first. Off: one server | On, with file outputs uploaded |
| D23 | **Rate limits and quotas** | exposing an API, agent or webhook, or calling a provider | The numbers depend on the caller and the provider's limit | Ask the expected traffic and the provider's limit; always set one |
| D24 | **Default date range** | a list or report over a table that grows daily | Shorter: fast; longer: complete | Ask; last 30 days if no answer |
| D25 | **Primary key on every object?** | creating an object with no obvious natural key | SAB OBJ-01 marks "no primary key" as Major. The object-schema skill sets one only when the domain gives an unambiguous, stable key; an invented key on an editable field breaks upserts | A natural key when one exists; otherwise the record id, and say so in STATUS.md for the SAB review |
| D26 | **Human approval for agent actions** | an agent tool sends, deletes, pays, or writes in bulk | Approval step: safe, slower, needs someone to answer. No approval: fast, the model can act wrongly on injected or misread text (OWASP LLM06:2025 Excessive Agency) | Approval for anything irreversible or external; none for reads and drafts |
