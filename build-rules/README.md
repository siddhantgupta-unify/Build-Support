# Build rules for UnifyApps configs

These files are given to the AI (or the person) that **builds** UnifyApps configs, so a config comes out optimised
and secure the first time. The review tools (`automation-review`, `/ua:app-config-review`, `sab-review-build`) then
confirm the build instead of finding the problems.

**Using UnifyApps Headless?** Read HEADLESS-INTEGRATION.md first: why its builds still need a review, and the
`CLAUDE.md` block that makes its builder agents follow these files.

## Files

| File | What it holds |
|---|---|
| SKILL.md | Lets this folder install as the `team-build-rules` skill (Headless, Claude Code) |
| CORE-RULES.md | Rules for every asset type: security, bounded data, time, failure, repetition, portability, cost, change safety, naming |
| LOGIC-RULES.md | The config does what the requirement says: contract, acceptance cases, absent values, types, state, honest results |
| AUTOMATION-RULES.md, OBJECT-RULES.md, APP-RULES.md, AGENT-RULES.md, API-AND-INTEGRATION-RULES.md | One file per asset type, each ending in a self-check |
| AUTOMATION-RULES-APPENDIX.md, APP-RULES-APPENDIX.md, APP-RULES-MOBILE-APPENDIX.md | Generated lookup tables: every other `automation-review` rule, every P0/P1 app rule |
| DECISIONS.md | Use-case choices to ask, never assume (D1–D26) |
| HEADLESS-INTEGRATION.md | Why Headless builds still need a review, and how to wire these rules into its builders |
| tools/gen_appendix.py | Regenerates the appendices |

## How to use them

1. Read **CORE-RULES.md** (fast and safe) and **LOGIC-RULES.md** (does what the requirement says). Both apply to
   every asset type.
2. Read the **file for the asset type** you are building (table below), and keep its **appendix** open as a lookup
   table where one exists (`AUTOMATION-RULES-APPENDIX.md`, `APP-RULES-APPENDIX.md`, `APP-RULES-MOBILE-APPENDIX.md`). An asset type with no file of its own uses
   CORE-RULES plus the skill named in the table.
3. Go through **DECISIONS.md**. Some choices depend on the use case and must not be made blindly. Ask the user
   **once, before building**: every open decision in one batched question, recommended option first. Record each
   answer in the project's `STATUS.md` under **Decisions**. With nobody to ask (an unattended run), take the
   recommended default and list it in the report as **assumed**.
4. Build. Then run the file's **self-check**, LOGIC-RULES' self-check, and the review tool for that asset. A config is
   done when the self-checks are ticked and nothing above this bar is left, unless the user accepted it in writing:
   - automations: no HIGH or MEDIUM `automation-review` finding, Best Practice score ≥ 90;
   - apps: no P0 or P1 `/ua:app-config-review` finding, page score ≥ 90;
   - everything (`/ua:sab-review-build`, run with its own standards): no Blocker or Major finding.

## Rule tags

| Tag | Meaning | The AI may… |
|---|---|---|
| **MUST** | Always. Breaking it causes wrong data, a leak, an outage or a failure at scale | never skip it. If a requirement seems to need it broken, stop and ask |
| **SHOULD** | The default. Right for almost every case | follow it; deviate only with a reason written in STATUS.md |
| **ASK → D<n>** | Depends on the use case | not choose alone: ask using `DECISIONS.md` entry D<n> |

## Which source wins

The rules come from several places, and they sometimes disagree. In order:

1. **A decision the user made for this project** (recorded in STATUS.md), within what MUST rules allow.
2. **Platform facts and security rules** verified against the code: the `automation-review` skill, `ua-secure-by-default`,
   and the `app-best-practices` rulebook (P0/P1). These decide correctness and safety.
3. **The Solution Architecture Board standards** (`sab-review-build` → `standards.md`, `checklist.md`): names, sizes,
   code-step rules.
4. **These files.**
5. **The product's Best Practice score.** It is a floor (keep it ≥ 90), not the truth. A few checks are wrong for some
   cases (DECISIONS.md D20). Do not change a correct config only to raise the score: record why instead.

When two sources disagree and the order above does not settle it, it is a decision: add it to DECISIONS.md.

## Asset types and where their rules live

The platform has about 170 entity types. Most are runtime records (runs, traces, sessions, staging rows, queues) that
nobody builds by hand. The builder-facing ones:

| Asset type (entity types) | Rules file | Deep source (read when building) | Review tool |
|---|---|---|---|
| Automations: `WORKFLOW_DEFINITION`, callables, schedules, record triggers, webhooks | AUTOMATION-RULES.md + APPENDIX | `automation-review` references; `ua:automation-performance`, `ua:resiliency`, `ua:data-fetching`, `ua:automation-runtime`, `ua:files-and-attachments`, `ua:dates-and-time` | `automation-review`, Best Practice panel, `sab-review-build` (AUT) |
| Objects: `ENTITY_TYPE` (fields, keys, indexes, settings) | OBJECT-RULES.md | `ua:object-schema-designer`, `ua:object-performance`, `ua:object-storage-manager` | `sab-review-build` (OBJ), `automation-review` index plan |
| Apps: `e_interface`, pages `e_component`, data sources `e_data_source`, templates, `e_theme`, custom components | APP-RULES.md + APPENDIX (web) + MOBILE APPENDIX | `ua:app-best-practices` (rulebook) | `/ua:app-config-review`, `sab-review-build` (APP) |
| AI agents, tools, tasks, knowledge sources, MCP servers, A2A servers, routines, evaluation | AGENT-RULES.md | `ua:agent-builder`, `ua:agent-knowledge`, `ua:eval-*` | `sab-review-build` (AGT, CST) |
| API Platform: endpoints, collections, policies, clients, access profiles; inbound webhooks | API-AND-INTEGRATION-RULES.md | `ua:api-groups`, `ua:api-access`, `ua:api-policies` | `ua:api-insights` (a real call) |
| Connections, custom connectors, environment variables, masking keys | API-AND-INTEGRATION-RULES.md | `ua:connection-manager`, `ua:connector-build`, `ua:connector-auth`, `ua:env-variables` | — |
| Users, teams, roles, permission groups, identity providers | CORE-RULES.md (Security) | `ua:governance-roles`, `ua:governance-assignment`, `ua:user-auth` | `sab-review-build` (APP-05, AGT-06) |
| Context graph, MDM, data catalog, data quality | CORE-RULES.md | `ua:context-graph-*` | `ua:context-graph-verify` |
| Data pipelines (`DATA_PIPELINE`) | CORE-RULES.md | — (no builder skill yet) | — |
| Decision tables, EDI schemas, OR Tools models, Java archives, streams, web jobs, Python functions and venvs, shared libraries, notification templates | CORE-RULES.md + DECISIONS.md | — | — |
| Moving assets between environments (changesets) | CORE-RULES.md (Portability) | `ua:changeset-manager` | — |

**When to add a file for an asset type:** when the team builds it often, when it caused an incident, or when it has
failure modes CORE-RULES does not cover. One file per asset type, never per feature or per client. Each rule in it
names the check or skill that enforces it, so the rules and the reviews stay in step.

## Keeping these files right

- The three appendices are generated: `python3 -I tools/gen_appendix.py <this folder> <automation-review references>
  <ua skills dir>`. Regenerate them when the review skill or the app rulebook changes; never edit them by hand.

- A new check in a review tool → add the rule here in the same change.
- A review finding these files did not prevent → add the rule, or a DECISIONS entry if it depends on the use case.
- A rule that turns out wrong → fix it here; the review tool (verified against the code) wins until it is fixed.
- No client names, tenant names or record data in these files. A client-specific fact goes in that project's
  STATUS.md.
