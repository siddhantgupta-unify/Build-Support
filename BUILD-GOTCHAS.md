# UnifyApps Build Gotchas

Platform behaviour that a clean save does not reveal, found in real builds
(Shaw Sales Call Plan / SCP Accountability, Shaw CX Pulse). Read before
building; add to it after every build. Rules live in
[BUILD-RULES.md](BUILD-RULES.md).

---

## Pages and blocks

- **Block ids need exactly one underscore** (`b_skAct`, not `b_sk_act`). The
  runtime keys repeated copies as `runTimeBlockKey_<id>_<row>`; with more
  underscores, stateful blocks (Toggle, ProgressBar) inside a Repeatable fail
  with "Parent config missing".
- **Repeatable PAGE paging renders no rows.** Use INFINITE (data source reads
  `b_x['pagination']['offset']` / `['pageSize']`) or `.slice` + Previous/Next.
  `['content']['page']` is the Table path, not the Repeatable one.
- **Repeated blocks share one `data-block-id`** — in UI tests, click/read by
  `.nth()`.
- **Visibility filters take `GT`**, not `GREATER_THAN`.
- **A visibility rule on a Module block makes it never render.** Gate through
  the module's inputs instead. A visibility rule on a data source does not
  hide the block in preview.
- **A Button's loading/disabled filter must be listed in its `cP`**, or it spins
  or stays disabled forever.
- **`dpOn` must point at whole variables** (`var_x`), not nested paths
  (`var_x['value']`) — nested paths don't trigger a refetch.
- **A data key taken from a ButtonGroup selection doesn't re-render.** Filter
  inside the expression instead.
- **A drawer built at click time from two data sources misses the slower one.**
  Use one data source per drawer.
- **Writing a data source with `update_record_fields_by_id` blanks its `{{ }}`
  templates** (evaluated server-side). Use a raw entity write.
- **A page-header data source can 500 when an input is missing**
  ("No such property: …").
- **A synchronous page call can't wait 60 s.** Fire long jobs and poll.
- **In preview, the whole app re-initialises once**, 2–23 s after load.

## Styling

- **Font weight is `semi-bold`**; `semibold` silently renders regular.
- **The Card block ignores borderRadius** (renders 0px) — build cards as a Stack.
  Radius accepts raw px (`{"all": "11px"}`).
- **The Divider block does not draw inside a Drawer** — use a 1px Stack.
- **Typography `truncate` does nothing** — shorten text in the data.
- **TextInput variant is `outlined`**, not `outline`.
- **SingleSelect has only 28px (sm) / 36px (md) heights**; a label clips inside a
  fixed height. A SingleSelect resets with `setValue` (no resetSingleSelect).
- **Button height/padding styles are ignored.**
- **Drawer width takes `{{ }}` but not CSS `min()`**; its `>>` collapse button
  can't be hidden.
- **Tag takes a custom colour object** `{baseColor, backgroundColor, textColor, borderColor}`.
- **Shaw theme: `border-*` tokens are near-transparent** — use
  `var(--palette-gray-200)` for borders.

## Automations

- **if/else arms are grouped by `groupId`, not just edges.** Arm nodes carry
  `<ifNodeId>@<parentGroupId>@y` (yes) or `@n` (no); edges are type `if` with
  name `yes` / `no`. Each arm ends in its own Stop node.
- **A loop needs three edges and a body `groupId` of
  `<loopId>@<parentGroupId>@l`** (`loop` in, `loopback` back, `next` out). A
  wrong groupId still validates, saves, deploys and runs, but the canvas
  splits into two disconnected columns. Current item:
  `{{ <loopId>.outputs.item }}` (Storage fields under `.properties`). A loop
  body can't return anything: append to a list variable created before it.
- **Read a branch's conditions, never its name.** A label said 40 pages while
  the condition tested `"100"` (a string).
- **Blank inputs are dropped before Groovy sees them** — read them with
  `binding.hasVariable('x')`.
- **A Groovy node whose output schema nests under `result` must
  `return [result: [...]]`.**
- **Don't redeclare a name already defined in the same Groovy script.**
- **The test-run start call often returns 504 while the run carries on.**
  Look the run up; don't start it again.
- **Callers use the deployed version** — a saved draft changes nothing for
  pages, agents or parent automations until it is deployed.
- **Removing an object field breaks every automation that still writes it.**
  Create/update record then fails with "Validating entity <object> …
  additionalProperties <field>". Before removing a field, find the automations
  that write it (Shaw np RFP, Nov 2026).
- **Deleting a mapping from a step leaves its sub-fields shown as visible**
  (`additional.visibleOptionalFields`) with nothing mapped to them, so the
  mapping can look like it is still there. Check the step's mapped values, not
  the visible fields.

## Storage, filters and SQL

- **`CONTAINS` is case-sensitive** — use `ICONTAINS`.
- **An empty AND filter matches everything; `EQUAL ""` matches nothing.**
- **An ascending sort puts rows missing the field first.**
- **`bulk_create_records` with `skipUpdate:false` replaces the whole row** for
  that key; `skipUpdate:true` inserts only new keys.
- **`fetch_records`** supports a `fields` projection, 25k+ rows in one page, and
  `NOT_ICONTAINS` / `IN` filters.
- **`/api/aggregation`'s own cursor drops the filter** — page with `id LT <last>`
  added to the filter.
- **Aggregation functions can be ignored** on some objects; SQL is then the only
  way to sum.
- **SQL names:** tables are `ENTITY_<objectId>`, columns `_pr_<field>`; add
  `(deleted IS NULL OR deleted = false)`. Storage filters use `properties_<field>`.
- **The reporting store lags writes** — wait ~60 s before reading fresh rows
  through SQL. SQL only works when the object's reporting is on.
- **An `EQUAL` filter on a month fails when stored dates differ in format**
  (`YYYY-MM` vs `YYYY-MM-01`) — keep one format, or use `STARTS_WITH` / `IN`.

## Tenant and session

- **Object rows have vanished after writes:** one object went to 0 rows after a
  no-op update, another after two by-id deletes (Shaw np, cause unknown). Read
  row counts back after every write or delete.
- **The Shaw np session expires within about an hour** — check sign-in before a
  long run.
