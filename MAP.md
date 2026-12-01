# Map

Everything in this repository, and when to reach for it.

**Before any build, read [BUILD-RULES.md](BUILD-RULES.md)** — the standing rules for every UnifyApps build — and [BUILD-GOTCHAS.md](BUILD-GOTCHAS.md) for known platform quirks.

---

## Start a new piece of work here

| you are about to… | read first | then copy from |
|---|---|---|
| build an automation that reads an external system | [connectors](knowledge/connectors/connectors.md), [best-practices/scale](knowledge/best-practices/scale-and-batching.md) | [`ar4`](example-automations/ar4/) |
| aggregate across many records | [objects/sql-in-automations](knowledge/objects/sql-in-automations.md) | [`ar6`](example-automations/ar6/) |
| update records already stored | [objects/storage-write-nodes](knowledge/objects/storage-write-nodes.md) | [`ar7`](example-automations/ar7/) |
| load a large dated extract | [best-practices/scale](knowledge/best-practices/scale-and-batching.md) | [`actuals`](example-automations/actuals/) |
| extract more rows than one connector call returns, without a paging child | [best-practices/scale](knowledge/best-practices/scale-and-batching.md), [connectors](knowledge/connectors/connectors.md) | [`ap_bills`](example-automations/ap_bills/) |
| test a writing automation on real data without writing | [objects/storage-write-nodes](knowledge/objects/storage-write-nodes.md) | [`ap_bills`](example-automations/ap_bills/) (`dry_run`) |
| chain several long stages | [best-practices/long-running-work](knowledge/best-practices/long-running-work.md) | [`parent`](example-automations/parent/) + [`run_pipeline.py`](example-automations/run_pipeline.py) |
| answer one question per record, fast | [automations/code-groovy](knowledge/automations/code-groovy.md) | [`dtp`](example-automations/dtp/) |
| run one child many times over a list | [automations/calling-other-automations](knowledge/automations/calling-other-automations.md) | [`addcust`](example-automations/addcust/) |
| create a new application to hold pages | [applications/creating-an-application](knowledge/applications/creating-an-application.md) | [`toolkit/new_page.py`](toolkit/new_page.py) |
| build or edit a page | [applications/applications](knowledge/applications/applications.md) | [`toolkit/page.py`](toolkit/page.py) |
| put a table on a page fed by an automation | [applications/automation-backed-tables](knowledge/applications/automation-backed-tables.md) | [`example-applications/invoices`](example-applications/invoices/) |
| add a drawer, modal or drill-down | [applications/drawers-and-modals](knowledge/applications/drawers-and-modals.md) | — |
| build a list that opens a record beside it | [applications/master-detail](knowledge/applications/master-detail.md) | MSIL `maruti-ticket-management/final-ticket-view` |
| build a kanban board | [applications/kanban](knowledge/applications/kanban.md) | [`example-applications/accruals_prepaids`](example-applications/accruals_prepaids/) |
| put a chart on a page | [applications/charts](knowledge/applications/charts.md) | [`example-applications/accruals_prepaids`](example-applications/accruals_prepaids/) |
| embed an AI agent in a page | [agents/interfaces-in-chat](knowledge/agents/interfaces-in-chat.md), [applications/kanban](knowledge/applications/kanban.md) | [`example-applications/accruals_prepaids`](example-applications/accruals_prepaids/) (`build_agent_page.py`) |
| split a page into tabs | [applications/tabs](knowledge/applications/tabs.md) | [`example-applications/invoices`](example-applications/invoices/) |
| create or change a storage object | [objects/storage-objects](knowledge/objects/storage-objects.md) | — |
| store a file or PDF that came from an external app | [connectors/files-from-connectors](knowledge/connectors/files-from-connectors.md) | — |
| read email, its body or its attachments | [connectors/gmail](knowledge/connectors/gmail.md) | — |
| get an LLM to return fields you can map, not prose | [automations/llm-calls](knowledge/automations/llm-calls.md) | — |
| pull fields out of a PDF or scanned document | [automations/ocr-extraction](knowledge/automations/ocr-extraction.md) | [`example-agents/contract-upload`](example-agents/contract-upload/) |
| build an agent, or add a tool to one | [agents/agents](knowledge/agents/agents.md) | [`example-agents/contract-upload`](example-agents/contract-upload/) |
| show an application page inside an agent chat | [agents/interfaces-in-chat](knowledge/agents/interfaces-in-chat.md) | [`example-agents/contract-upload`](example-agents/contract-upload/) |
| work out what an agent actually did, or what it cost | [agents/observability](knowledge/agents/observability.md) | — |
| work out why something silently did nothing | [general/debugging](knowledge/general/debugging.md), [best-practices/silent-failures](knowledge/best-practices/silent-failures.md) | — |
| run an automation with a slow node (LLM, OCR, big fetch) | [automations/reading-runs](knowledge/automations/reading-runs.md) | — |

---

## knowledge/

Documentation, with provenance. Every file states its **Source** and **Status**.

**[knowledge/CONTRIBUTING.md](knowledge/CONTRIBUTING.md)** — the rules for adding
to it: which folder, the provenance header, and how to correct something that
turns out to be wrong. Read it before writing a new file.

### general/
| file | covers |
|---|---|
| [platform-api.md](knowledge/general/platform-api.md) | the universal envelope, entity APIs, the calls everything else is built on |
| [tenants.md](knowledge/general/tenants.md) | which tenants exist, which are client production, the read-only rule |
| [debugging.md](knowledge/general/debugging.md) | symptom → cause index. Start here when something did nothing |
| [ai-fde.md](knowledge/general/ai-fde.md) | the platform's own assistant: what it is good for, and why its claims are unverified |

### applications/
| file | covers |
|---|---|
| [creating-an-application.md](knowledge/applications/creating-an-application.md) | creating the `e_interface` itself — **`navigationBar`, or the canvas mounts zero blocks** |
| [applications.md](knowledge/applications/applications.md) | pages as block trees, data sources, variables, writing pages safely · **fonts load only from page `customCode.header`, never a block's customCSS** |
| [automation-backed-tables.md](knowledge/applications/automation-backed-tables.md) | tables fed by an automation, mapped columns, two-level headers · **a cell icon (`startDecorator`) renders only on a TAG column** |
| [drawers-and-modals.md](knowledge/applications/drawers-and-modals.md) | drawers, drill-downs, breadcrumbs |
| [tabs.md](knowledge/applications/tabs.md) | the Tabs block — **panels link by `items[].blockId`, not `blockIds`**; tab state; manual vs mapped |
| [module-bar.md](knowledge/applications/module-bar.md) | the CFO Suite "tabs": Stacks that set one page variable + conditional views — keeps every data source; migrating a Tabs page |
| [master-detail.md](knowledge/applications/master-detail.md) | list left / record right — one page variable, the detail source's `dpOn`, conditional row styling, **`cP`/`dP` leaf paths** |
| [charts.md](knowledge/applications/charts.md) | the Chart block — **`dP` or "Invalid Data Format"**; colours keyed by series id; axes are off by default |
| [custom-components.md](knowledge/applications/custom-components.md) | the iframe host contract for custom React blocks |
| [repeatable.md](knowledge/applications/repeatable.md) | the Repeatable block |
| [kanban.md](knowledge/applications/kanban.md) | kanban boards — the component contract, the grouping transformer, **and building one over HTTP** |
| [ui-patterns.md](knowledge/applications/ui-patterns.md) | layout and component patterns seen in production apps |
| [cloning-a-page.md](knowledge/applications/cloning-a-page.md) | copying a page without leaving dead references |

### automations/
| file | covers |
|---|---|
| [automations.md](knowledge/automations/automations.md) | the definition format, nodes, edges, validate/deploy, webhooks |
| [code-groovy.md](knowledge/automations/code-groovy.md) | the Groovy node: bindings, output schemas, the traps |
| [loops.md](knowledge/automations/loops.md) | `loop_for_each`, `loop_for`, batch mode, the body `groupId` |
| [calling-other-automations.md](knowledge/automations/calling-other-automations.md) | single and **batch** child calls; why batch children run in parallel |
| [reading-runs.md](knowledge/automations/reading-runs.md) | draft vs deployed runs, **when test mode is not an option** (a 500 from initiate may still run; draft runs die at ~44 s), firing a deployed automation, reading node inputs/outputs |
| [llm-calls.md](knowledge/automations/llm-calls.md) | calling an LLM: the `Simple Call LLM` contract, text vs **structured** output, the JSON-check + deserialise chain |
| [ocr-extraction.md](knowledge/automations/ocr-extraction.md) | OCR as a vision LLM: the `__ua__call_ocr_extraction` contract, PDF merge/split/page routing, the `{value, accuracyRate, sourceText}` envelope |

### objects/
| file | covers |
|---|---|
| [storage-objects.md](knowledge/objects/storage-objects.md) | objects, fields, primary keys, reporting, deleting records · **rows written by a webhook run (owner 0) are stored but never listed** |
| [storage-write-nodes.md](knowledge/objects/storage-write-nodes.md) | **measured** behaviour of every write node — merge vs replace, what duplicates |
| [sql-in-automations.md](knowledge/objects/sql-in-automations.md) | querying the reporting store from an automation |
| [analytics-node.md](knowledge/objects/analytics-node.md) | the analytics node reference (partly unverified — FDE-sourced) |
| [../connectors/files-from-connectors.md](knowledge/connectors/files-from-connectors.md) | **file-typed fields** — `format: file-uploader`, and why `additionalProperties` must be true |

### connectors/
| file | covers |
|---|---|
| [connectors.md](knowledge/connectors/connectors.md) | the connector node contract, the 1000-row cap, paging |
| [netsuite.md](knowledge/connectors/netsuite.md) | NetSuite schema and SuiteQL, as used by the AR/AP pipelines |
| [files-from-connectors.md](knowledge/connectors/files-from-connectors.md) | storing a file from an external app: the 6-node chain (MSIL/SES reference), the file-field schema |
| [gmail.md](knowledge/connectors/gmail.md) | the polling trigger (a run is a **batch**), Get message and base64URL bodies, attachments |

### best-practices/
| file | covers |
|---|---|
| [README.md](knowledge/best-practices/README.md) | the ten one-line rules |
| [scale-and-batching.md](knowledge/best-practices/scale-and-batching.md) | paging, delays, batch sizes, bounding the unit of work |
| [silent-failures.md](knowledge/best-practices/silent-failures.md) | ignored inputs, defaults mistaken for limits, emptied values |
| [verifying-your-work.md](knowledge/best-practices/verifying-your-work.md) | what "verified" has to mean |
| [long-running-work.md](knowledge/best-practices/long-running-work.md) | the ~5 minute edge limit, async hand-offs, chaining |

### agents/
| file | covers |
|---|---|
| [README.md](knowledge/agents/README.md) | the ids and lookups, and a **correction** — trace data is not in Storage |
| [agents.md](knowledge/agents/agents.md) | agent/tool/knowledge entities, models, publishing. **A new tool is `enabled: false`** |
| [observability.md](knowledge/agents/observability.md) | sessions → traces → nodes; the full prompt, the tools offered, cost per turn |
| [interfaces-in-chat.md](knowledge/agents/interfaces-in-chat.md) | publishing a page into a chat, `pageInputs`, and the page → agent message round trip |

---

## example-automations/

Automations built and running on ChargePoint production. Each folder holds a
build script, its Groovy, the deployed id, and **`deployed.json`** — the live
definition, which is the ground truth.

| folder | automation | reference it for |
|---|---|---|
| [`ar4`](example-automations/ar4/) | AR Node 4 — open invoices as of a date | a long connector-driven extract; paging a capped connector; FX at a period end; writing 14k rows |
| [`ar6`](example-automations/ar6/) | AR Node 6 — bulk days-to-pay | replacing per-record automation calls with SQL aggregates; chunking an id list into `IN` clauses |
| [`ar7`](example-automations/ar7/) | AR Node 7 — place open invoices | updating stored records in place; binary search against a period table |
| [`ar8`](example-automations/ar8/) | AR Node 8 — balance items | consolidating many near-identical queries into one; both sides of a link table |
| [`dtp`](example-automations/dtp/) | Customer days-to-pay | a small, fast, **callable** child; declared output keys; runs in 6s so test mode works |
| [`parent`](example-automations/parent/) | AR Forecast parent | date validation, a run record, an **async** hand-off to a long child |
| [`actuals`](example-automations/actuals/) | Extract AR Actual Events | a windowed extract that fetches, builds and writes **per window** |
| [`addcust`](example-automations/addcust/) | Add New customers | scope diff against stored records; `callables_call_automation_batch`; paged fetch loops |
| [`ar`](example-automations/ar/) | AR position by customer + **SuiteQL Paginated Fetch** | the reusable paging child every other automation calls |
| [`ocr`](example-automations/ocr/) | OCR \| FX basis PDF | the OCR node's `CALL_INTERFACE_WORKFLOW` type; the `{value, accuracyRate, sourceText}` envelope; firing a slow automation that test mode cannot run |
| [`ap_parent`](example-automations/ap_parent/) | 1 \| DataFetcher \| AP \| Generate Run Id from Date | month-end guard, run row upsert, async hand-off |
| [`ap_bills`](example-automations/ap_bills/) | 2 \| DataFetcher \| AP \| Extract Open Bills as of Date | **COUNT-planned windows** (MOD split for big days) under the 1000-row cap; placement at insert; `dry_run` |
| [`ap_vendors`](example-automations/ap_vendors/) | 3 \| DataFetcher \| AP \| Calculate Vendor Days to Pay | document-grain days-to-pay, upsert on a plain primary key |
| [`ap_balance`](example-automations/ap_balance/) | 4 \| DataFetcher \| AP \| Extract Balance Items as of Date | a refuse-to-write guard (GLAdj nets to 0) |
| [`ap_actuals`](example-automations/ap_actuals/) | 5 \| DataFetcher \| AP \| Extract Actual AP Events | windowed settlement extract, effective-date rule |
| [`run_pipeline.py`](example-automations/run_pipeline.py) | — | driving a multi-stage pipeline and waiting on each stage |
| `_early-experiments/` | — | first attempts on UAT. Kept for history; not references |

## example-agents/

Agents built and running, with the automations that back them.

| folder | reference it for |
|---|---|
| [`contract-upload`](example-agents/contract-upload/) | an advanced agent whose tools render pages in the chat, store an upload against the conversation, then OCR it and read the fields back |

## example-applications/
| folder | reference it for |
|---|---|
| [`invoices`](example-applications/invoices/) | an automation-backed table wired onto a page |
| [`orbit_table`](example-applications/orbit_table/) | the same, on UAT, with mapped headers |
| [`custom_components`](example-applications/custom_components/) | custom React blocks built for the AR dashboard |
| [`accruals_prepaids`](example-applications/accruals_prepaids/) | a designed page ported from a React app — a custom **theme**, a page stylesheet, Tabs, Chart blocks and CSS-driven charts |

---

## toolkit/

Reusable code. Import these; do not copy them.

| module | does |
|---|---|
| [`author.py`](toolkit/author.py) | build an automation definition — `groovy_node`, `edge`, `mapped_array`, `create` |
| [`definition.py`](toolkit/definition.py) | fetch and validate a definition |
| [`run.py`](toolkit/run.py) | run a **draft** automation and collect node outputs (test mode, short runs) |
| [`history.py`](toolkit/history.py) | read **deployed** runs — status, node inputs/outputs, loop iterations |
| [`page.py`](toolkit/page.py) | read and write application pages, with snapshot + verify + rollback |
| [`new_page.py`](toolkit/new_page.py) | `create_app` / `delete_app`, and create a page wired into navigation |
| [`run_script.py`](toolkit/run_script.py) | write `{{ }}` Run Scripts through the builder UI |
| [`snapshot.py`](toolkit/snapshot.py) | capture an app's full component tree |
| [`suiteql.py`](toolkit/suiteql.py) | run one SuiteQL query through the paged-fetch automation — how every NetSuite query here was validated |
| [`analytics.py`](toolkit/analytics.py) | the same for Analytics SQL |
| [`storage_lab.py`](toolkit/storage_lab.py) | snapshot/diff harness for experimenting with storage write nodes |
| [`check_drift.py`](toolkit/check_drift.py) | does each example builder still reproduce what is deployed? |

## core/
Auth, HTTP session, the session-holding browser, traffic capture. Everything
imports this. `authorize_write(base, reason)` is required before writing to a
client production tenant.

## ai-fde/
The platform's own assistant, driven headlessly. A hypothesis generator —
see [general/ai-fde.md](knowledge/general/ai-fde.md).

## Projects/
Client work. Reference Python implementations, project logs, and the specs the
automations were built from.

| folder | |
|---|---|
| `final_ar_pipeline/` | the AR spec and reference implementation — nodes 1–10 |
| `final_ap_pipeline/` | the same for AP. Six nodes identical to AR, four real divergences |
| `AR_Forecasting/`, `AP_Forecasting/` | earlier project logs and data loads |
| `Initializer/` | planning notes for starting a new project |
