# Logic rules: the config does what the requirement says

The other files make a config fast and safe. This one makes it **right**: it answers, writes and decides what the
requirement asks, for every input, including the ones nobody mentioned. Applies to every asset type. Sources: the
Headless skills `automation-testing`, `node-inputs-and-pills`, `dates-and-time`, `resiliency`, `data-fetching`; the
SAB checklist (AUT-02, AUT-08, AUT-16, APP-01, APP-03, APP-04); `ua-secure-by-default` rule 3.

## 1. Before building: turn the requirement into cases

- **MUST** — Write the contract first: every input (name, type, required or optional, allowed values), every output,
  every record written or changed, every message sent, and every way it can fail with what the caller then sees.
- **MUST** — Write the acceptance cases as a table before building, one row per observable outcome:
  `input → expected output / records / messages`. Include at least:
  - the normal case;
  - each rejection or business rule (not allowed, not found, over limit, wrong state);
  - **blank and missing** for every optional input (forms send `""` for an unfilled field: blank and missing are
    different cases);
  - empty results (a fetch that finds nothing, an API that returns an empty list);
  - one item, many items, and more items than one page;
  - the same input sent twice (duplicates, retries, double clicks);
  - boundaries: zero, negative, the exact limit, the first and last day of a month, a time across midnight in the
    user's zone.
- **MUST** — Any rule in the requirement that is ambiguous (which date counts, what "active" means, inclusive or
  exclusive, rounding) is asked, not guessed. Record the answer in STATUS.md as a decision.
- **MUST** — Map every requirement line to the step, field or rule that implements it; a line with no home is missing
  logic (AUT-02, APP-01).

## 2. Values that may be absent

- **MUST** — Every value that can be absent (optional input, empty fetch, `[0]` of a list, a field another system may
  omit, an unresolved pill) has a decided behaviour: skip, default, or fail with a clear message. Absence never
  silently becomes "now", "0", "all records" or "the first record" unless that is the stated rule (AUT-08).
- **MUST** — A filter value that can be empty is guarded. Under a negated operator (not equal, not in) or a range, an
  empty value broadens the query; with an empty "contains", it matches everything. Use a guard branch, or a
  type-correct sentinel that matches nothing, never `""` when empty text is valid.
- **MUST** — `EXISTS` / "Is present" tests that a stored property exists, not that a list has items or a text is
  non-empty. Test a list with its length or its first item's field.
- **MUST** — In Groovy, read optional inputs with `binding.hasVariable('x')`; blank inputs are dropped before the code
  runs.

## 3. Types, units and formats

- **MUST** — Platform dates are **epoch milliseconds** (not seconds). An ISO string keeps its offset; a date-only
  string is midnight UTC. Calculate on the raw values, format only for display, and never format before comparing.
- **MUST** — Every date rule names its time zone. Schedules hand UTC text; "today", "this month" and "end of day"
  are computed in the business's zone (`java.time` with an explicit `ZoneId`).
- **MUST** — Money in integer minor units with a currency code; state the rounding rule (half-up, banker's) and
  round once, at the end.
- **MUST** — Convert text to numbers before arithmetic (`as BigDecimal` / `as double`); a pill without `=` is text.
  Compare like with like (a number with a number, an id with an id).
- **MUST** — Enumerations are stored as stable keys and compared as keys; every writer and every reader uses the same
  spelling. A value one automation writes and another compares must match exactly.
- **MUST** — Ranges state inclusive or exclusive ends, and consecutive windows meet without gap or overlap
  (`[from, until)`).

## 4. State and order of effects

- **MUST** — Validate everything before the first write. A run that fails half-way must leave nothing half-done, or
  leave a record that says exactly what was done.
- **MUST** — Re-read state that a decision depends on (approved, paid, in stock, quota) from its owner in the same
  run, just before acting; never trust a value the caller passed or a read from much earlier.
- **MUST** — Set a success marker (status, "synced", "sent") only after the effect it marks succeeded.
- **MUST** — State transitions are explicit: list the allowed from → to moves and refuse the others.
- **MUST** — Two runs at once must not corrupt each other: an upsert on a key, a compare-and-set on status, or
  "Trigger in sequence" for schedules.
- **MUST** — A call to another automation depends on its **deployed** contract: read its inputs, outputs and every
  reply path before wiring it.

## 5. Branches and decisions

- **MUST** — Every condition's arms cover all values: a branch on a field has a default arm that does something
  (records, replies, or fails), never an empty arm that silently drops a new value.
- **MUST** — Read a condition's actual test, not its label; a label and its condition must say the same thing.
- **MUST** — Conditions compare the right types (`"100"` the text is not `100` the number).

## 6. Messages and results tell the truth

- **MUST** — The message or result matches what actually happened: an empty result is "nothing found", not "bad
  input"; a business rejection is not a system error; a partial success says what failed.
- **MUST** — A run that hit an error does not report success. Steps set to continue on error are followed by a check
  of their result before anything says "done".
- **MUST** — Every path of a callable returns a result in the declared output shape, including error paths.

## 7. Syncs and integrations

- **MUST** — A sync handles new, updated and deleted source records, loses nothing between runs (a window with a small
  overlap plus an upsert), and matches on a stable key, never a field users can edit (AUT-16a/b/c).
- **MUST** — Data from another system is validated before it is written: required fields present, types right, an
  answer that is HTTP 200 but carries an error treated as an error.

## 8. Prove it before handover

- **MUST** — Run every acceptance case from §1 as a controlled test run with fixtures the test owns; never depend on a
  record a person made or an exact count in a shared table. Tests that create, send or delete only with the user's yes.
- **MUST** — Read the run's verdict (`COMPLETED` / `FAILED`), not the start call; then read each effect on its own
  surface (the record, the message, the page). A finished run proves the definition returned, not that the data is
  right.
- **MUST** — For a page or agent: exercise it as the real user roles, including one that must be refused.
- **MUST** — Report every case as passed, failed or not run (with why). "Built" is not "works".

## Self-check

- [ ] Contract and acceptance-case table written before building; ambiguities asked and recorded
- [ ] Every requirement line maps to a step or rule
- [ ] Blank, missing and empty handled on purpose for every optional value
- [ ] Dates in epoch ms with named zones; money in minor units; text converted before arithmetic
- [ ] Validate before writing; success markers after effects; state re-read before acting
- [ ] Every branch has a working default arm; labels match conditions
- [ ] Messages match outcomes; no false success
- [ ] Every acceptance case run and its effects read back
