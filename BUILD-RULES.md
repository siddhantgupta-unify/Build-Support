# UnifyApps Build Rules

Standing rules for every build on the UnifyApps platform — schemas, objects,
automations, apps, styling and environment variables. Check them before any
build work. They apply in every chat without being re-shared.

Platform quirks found while building live in
[BUILD-GOTCHAS.md](BUILD-GOTCHAS.md).

---

## Process

1. **Live status document per project.** Every project folder keeps its own
   `STATUS.md`, updated as work happens — never one shared file across projects.
2. **Register of everything built.** `STATUS.md` lists every entity created or
   changed: name, id and link.
3. **Publish or deploy only when explicitly told.** By default, make the
   changes and save them only, and ask the user to publish or deploy. When the
   user explicitly says to deploy or publish something, do it — for exactly
   what they named, that time.
4. **Schema changes need a yes.** If a more efficient solution would change an
   object's schema, ask before making the change — ideally raise it before the
   build starts.
5. **Ask and confirm; don't assume.** Ask questions whenever a guess would
   change what gets built.
6. **Parallel agents.** Spin up parallel agents whenever pieces of work don't
   depend on each other.
7. **Environment variables for constants.** Model IDs, static links and similar
   constants go in environment variables — **always ask before creating one.**
8. **Suggest rule updates after every build.** When a build finishes, propose
   additions or changes to this file, `BUILD-GOTCHAS.md` and the
   `unifyapps-build-rules` skill, based on what the build taught. Apply them
   only after the user approves.

## Naming

9. **Readable names** for data sources, variables and functions — never
   defaults like `dataSource12`, `variable20` or `function5`.
10. **A name says what the thing does** — no name that describes something
    else or an old behaviour.
11. **Same field, same name.** When several objects hold the same field, it has
    the same name (and type) in all of them.
12. **camelCase for every variable.** Page variables, automation variables,
    data sources, functions and their parameters are named in camelCase
    (`selectedRegion`, `fetchOpenInvoices`, `formatCurrency`) — never
    snake_case, kebab-case or PascalCase.

## Objects and schemas

13. **Proper input and output schemas** on everything, so fields can be mapped
    properly downstream.
14. **Every field: sorting, filtering and searching on.**
15. **Reporting on for every object** by default.

## Automations

16. **Agree the approach before building.** Before building or changing an
    automation, show the user the flow you plan in plain words — the fetch and
    its filters, each condition, each branch and what it does, each loop and
    what it repeats over, and what Groovy (if any) calculates — and ask whether
    they want it built differently or need anything else. Build only after
    they agree.
17. **Filter at the fetch, not after it.** When a page filters data that an
    automation fetches, the UI filter values (Filters block state, selects,
    dates, search) arrive as automation inputs and go straight into the fetch
    node's own filter conditions (or the SQL `WHERE`), so only matching rows
    come back. Never fetch everything, pass it into Groovy and filter there,
    and never send everything to the page to filter in the UI. A blank filter
    input is handled by a condition, not by a Groovy step that rebuilds the
    list.
18. **Control flow in the builder's nodes, not hidden in Groovy.** Use the
    platform's flow nodes so a person can see the logic on the canvas:
    - **Conditions (if/else)** for every real decision — filter given or not,
      cache hit or miss, record type A or B, found or not found.
    - **Branches.** A branch is one path out of a condition: the steps that
      run only when that condition's answer is true (yes arm) or false (no
      arm). Use branches whenever cases need different work — each arm holds
      only its own steps and ends in its own Stop node with its own result.
      Don't run every step in one long series and let a Groovy step decide
      what to skip or overwrite.
    - **Every condition and branch carries a description**: what it checks,
      and what that path does (e.g. "Region filter given → fetch only that
      region"). Never leave the default name.
    - **Loops (for each) are the default for per-item work** — every list of
      records or items is processed in a loop, with the per-item steps
      (Storage reads and writes, calls to other automations, conditions) as
      nodes in the loop body and results collected in a list variable. Don't
      iterate over records inside a Groovy script.
19. **Groovy for calculation and reshaping only** — never as a substitute for
    a condition, branch, loop or fetch filter. Use it where it is really
    needed, and don't overuse it.
20. **Small Groovy nodes.** About 150 lines at most, one job per node.
21. **No JavaScript or Python** code nodes.
22. **Few nodes.** Keep automations optimized with few nodes, so they are easy
    to understand and debug. Fewer nodes never means folding conditions,
    branches or loops into Groovy (rule 18).
23. **One error path per automation**, not a STOP on every step.
24. **Prompts in one place.** LLM prompts live in one variables node named
    `prompt`, visible and editable in the builder.
25. **Identity from the signed-in user.** Who the user is comes from
    `__USER__`, never from an input.
26. **Capture iteration off** by default.
27. **Manually editable.** Configure every automation so a person can easily
    understand and edit it by hand in the builder.

## Applications

28. **Consistent theme, design and language** within a project.
29. **Theme tokens**, not raw hex colours or odd px values.
30. **No CustomStyles** — use custom CSS where possible.
31. **Page score above 80%** for every page.
32. **Modules for reused components.**
33. **Standard blocks** (Chart, Table, Repeatable) instead of hand-built ones.
34. **Automation as the data source** — never map an object directly as a page
    data source.
35. **One "View" automation per section or page**, returning one ready-made
    object, so page bindings are plain field reads.
36. **Page variables for UI state only**, never for data.
37. **Config visible in the UI.** All configuration must be visible in the
    builder UI so it can be updated manually wherever required.

---

## Pre-build checklist

- [ ] Project `STATUS.md` exists, is current, and registers every id/link
- [ ] Open questions asked; schema changes raised before building
- [ ] Constants identified for env vars — creation approved
- [ ] Names readable and accurate; shared fields named the same across objects; every variable, data source and function in camelCase
- [ ] Object fields: sort / filter / search on; object reporting on
- [ ] Automations: UI filters applied in the fetch node (not Groovy or the UI); approach agreed with the user first; decisions as if/else conditions, separate paths as described branches, per-item work in loops; Groovy only for calculation and reshaping
- [ ] Automations: input + output schemas, small Groovy nodes (no JS/Python), few nodes, one error path, prompt node, `__USER__` identity, capture iteration off
- [ ] Pages: one View automation per section as data source, theme tokens, custom CSS (no CustomStyles), standard blocks, modules for reuse, page vars for UI state only, score > 80%
- [ ] Nothing hidden in code that a person would need to change by hand
- [ ] Nothing published or deployed unless the user explicitly said to
- [ ] Rule-update suggestions given to the user
