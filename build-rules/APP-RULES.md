# App rules

Read CORE-RULES.md first; this file adds to it. Tags and source order: README.md. `ASK → D<n>` = a use-case choice in DECISIONS.md: ask, don't assume.

Read this before you build or change a UnifyApps no-code app page. It is the short version for builders: the rules
that stop a page from loading too much, leaking data or silently losing writes. The full rulebook is the
`app-best-practices` skill (1,537 rules, P0–P3); its `must-fix.md` lists every P0 and P1, and `/ua:app-config-review`
checks a page against it. If this file and the rulebook disagree, the rulebook wins.

**MUST** = P0/P1 in the rulebook, or a team rule; **SHOULD** = P2. Where a rule cites the rulebook, its id is in
`APP-RULES-APPENDIX.md`. One known gap in the rulebook: it allows pages up to 50,000 rows, but a database read is
capped at 10,000 rows on current builds (DECISIONS D9), so keep pages ≤ 10,000.

---

## 1. Data sources: load only what the screen needs

- **MUST** — Filter, search, sort, count and aggregate **in the data source query** (the automation's fetch, or
  `triggerInputCondition` / `searchField` on a Storage source). Never fetch everything and filter in a page function
  or a `{{ }}` binding: it sees one page and hides records.
- **MUST** — Every list source sets `paginateBy` and a limit, bound **exactly** to the Table or Repeatable's
  pagination pills; any expression around them turns paging into one big fetch. No source without a limit.
- **MUST** — Totals and counts come from the source (`data.total`, a count, an aggregate), never from summing the
  fetched page (20 rows by default).
- **MUST** — Tables that grow every day are read with a date filter and a default range when the user picks none
  (**ASK → D24** for the range).
- **MUST** — Resolve related names from one list loaded and mapped by id; never one request per row.
- **MUST** — At most 3 sources run on page load (fewer if synchronous); the rest are manual or wait for their inputs
  (`queryDisabled` until inputs resolve). Under 50 sources per page (100 is the hard cap).
- **MUST** — Search and filter inputs debounce 250–500 ms before refetching. Periodic refresh no more often than every
  5 s, and only the region's own source.
- **MUST** — A data source that calls a writing automation is **manual**, never automatic.
- **MUST** — Refetch dependent sources after a create, update or delete (lists, counts, audit trails).
- **MUST** — `refetchOnWindowFocus` off for mutations, reference data, and sources whose onSuccess sets page
  variables.
- **MUST** — Every source calls a **deployed** automation whose inputs match by name and type (inputs under
  `inputs.parameters`); every bound path exists in its output schema.

## 2. Automations behind a page

- **MUST** — A page's data-source automation runs **in-memory** and the page waits for it. The call is cut at **120 s**
  (error 5012) on default environments and at 5 minutes in any case, within a 256 MiB budget. Aim for 1–2 s: take the
  page's filters and paging as inputs, use an indexed fetch, and return only the fields the page shows. See
  AUTOMATION-RULES §1.
- **MUST** — Work that can take more than a few seconds as data grows (and anything near 60 s) does not run as a
  synchronous page call: start it as a durable run and poll its status (**ASK → D18**).
- **SHOULD** — One "View" automation per section returning one ready-made object, so bindings are plain field reads.
- **ASK → D2** (current rule 34, "never map an object directly as a page data source"): an automation adds a run
  for every page load. A Storage source with a server-side filter, paging and record permissions is lighter for a
  plain list. Keep rule 34 if you want every read reviewable in one place, but then the 1–2 s rule above applies to
  every page.

## 3. Security and access

- **MUST NOT** pass who the user is (`userId`, `employeeId`, email) from the page to an automation or source that reads
  or writes user-owned records. The automation takes the user from `__USER__` / the session.
- **MUST NOT** let a page input, URL parameter or `{{ userContext.roles }}` binding decide access. Use page
  permissions (set on the app record), block permissions (at the block root) **and** the data source's
  `advancedOptions.permissions`. Hiding a block hides only the view.
- **MUST NOT** rely on a data source filter to hide other users' records; use the permission filter or an
  owner-checked callable.
- **MUST** — Writes send named fields only, never a whole form or input object, and never owner, status, amount,
  role or price from the page. The server works out prices, totals and eligibility.
- **MUST NOT** build an update or delete filter from page input alone; every delete or update is constrained by a
  record id or a server-checked filter.
- **MUST NOT** put an API key, token or secret in a page variable, constant, function, head/footer code, HTML
  attribute or URL parameter. Never display `utils.getAuthToken`.
- **MUST NOT** bind user-typed text or an AI answer unescaped into an HTML column, rich text or HTML Typography; no
  `eval`, `innerHTML` or `document.write` with data.
- **MUST** — Set `fileVisibility` explicitly on every FileUpload and upload action (USER / private for identity and
  personal documents). `allowDownload: false` does not protect a file.
- **MUST NOT** put private values in `setUrlParameters` page inputs; they end up in the address bar and history.
- **MUST NOT** ship demo users, fixed verification codes, mock 200 answers or sample data in place of real data.

## 4. Page weight

- **MUST** — Fewer than 500 blocks per page; remove always-hidden blocks (a hidden subtree still ships).
- **MUST** — No base64 or `data:` images or large blobs in block props or page variables: upload the file and use its
  URL.
- **MUST** — A draft variable holds only edited fields keyed by row id, never a copy of every row.
- **MUST NOT** cache approval state, stock, prices, or a read that feeds a write.
- **MUST** — Keep action delays ≤ 200 ms. **SHOULD** — keep Table columns to what the user needs.

## 5. Writes and forms

- **MUST** — Navigate or show a success toast only in the write's `onSuccess`; handle `onFailure`.
- **MUST** — An entity Form has an action and saves once (don't wire a second save on submit); `initialFormData`
  holds field keys only.
- **MUST** — A Table with editable columns has an identifier and an `onSave` handler, or edits are lost.
- **MUST** — Write a file only after the upload finishes, as the file descriptor (never a `blob:` URL or base64).

## 6. Design and maintainability (team rules 28–37, with their rulebook level)

- **MUST** — Page Best Practice score **90 or more** (a floor), for the page and every automation it calls
  (`get-page-automation-calls-above`, P1).
- **SHOULD** — Theme tokens, not raw hex or odd px values (P2); one consistent theme and language per project; custom
  CSS rather than CustomStyles (team rule).
- **SHOULD** — Standard blocks (Table, Chart, Repeatable) instead of hand-built ones; modules for reused components.
- **SHOULD** — Page variables hold UI state, not fetched data. The one exception is §4's draft variable: only the edited
  fields keyed by row id.
- **SHOULD** — Readable camelCase names for data sources, variables and functions; no defaults like `dataSource12` (P3).
- **SHOULD** — Behaviour visible in the builder, so a person can change it by hand (P2).

## 7. Security rules builders miss most (P0)

- **MUST** — Grant the app's roles VIEW on every standard entity type its sources read.
- **MUST** — Every permission group id and name resolves (an unknown one silently locks everyone out). Only an admin
  role gets the users, teams or roles record types.
- **MUST** — To make a page private, remove it from **both** public lists on the app record; never embed a private
  module in a public page or app.
- **MUST** — No page, source or agent input names who a message goes to; the automation reads the recipient from the
  record.
- **MUST** — Lockouts, rate limits and code checks run on the server, never in a page variable or client counter.
  Never mark something verified, paid or sent from a timer or a click: wait for the server's answer.
- **MUST** — Never bind data into `on*`, `href`, `src` or `style` attributes (only `data-*`). On web, don't wire
  `controlUser` `checkAuth` or `signInWithSSO`: they are stubs that authenticate nobody.
- **MUST** — A FileUpload's `uploadFolderPath` is bound to a record, user or date (a constant path makes each upload
  replace the last).
- **MUST** — An action that must not run after a failure goes in `onSuccessActions`; sibling actions run even after an
  error. Never store both `blockId` and `blockIds` on one block (the next save deletes the children).
- **MUST** — A list source has a silent 200-row cap: set `paginateBy`, a limit and a pager.

## 8. Accessibility and speed (WCAG 2.2 AA; Core Web Vitals)

- **MUST** — Text contrast ≥ 4.5:1 (3:1 for large text), controls and focus indicators ≥ 3:1, and colour is never the
  only sign of a state (WCAG 2.2 1.4.3, 1.4.11, 1.4.1): check the theme tokens once.
- **MUST** — Every input has a visible label; errors are described in text next to the field; images have alt text;
  icon buttons have a label or tooltip (WCAG 2.2 3.3.1, 3.3.2, 1.1.1).
- **SHOULD** — Everything works by keyboard with visible focus; click targets at least 24×24 px (WCAG 2.2 2.1.1, 2.4.7,
  2.5.8).
- **SHOULD** — Pages load their main content within 2.5 s and react to input within 200 ms (Core Web Vitals LCP and
  INP), measured on realistic data volumes.
---

## Self-check before you hand over a page

- [ ] Every list source is paged (limit bound to the pager) and filtered, searched, sorted and counted at the source
- [ ] At most 3 sources run on load; inputs debounce; writing sources are manual; dependents refetch after writes
- [ ] Every data-source automation is deployed, in-memory-fast (1–2 s) and returns only the shown fields
- [ ] No user id, role or access decision taken from the page; permissions set on the page, block and source
- [ ] Writes send named fields only; no secrets anywhere in the page; file visibility set
- [ ] Under 500 blocks; no hidden subtrees, base64 blobs or full-row copies in variables
- [ ] Success and navigation only in onSuccess; forms and editable tables save once
- [ ] The §7 security rules; contrast, labels and alt text (§8)
- [ ] Theme tokens, standard blocks, readable names; page score ≥ 90
- [ ] `/ua:app-config-review` (or the rulebook's `rule-check.mjs`) shows no new P0 or P1
