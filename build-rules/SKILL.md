---
name: team-build-rules
description: The team's build rules for UnifyApps configs, so a config comes out optimised, secure and logically correct the first time. Load before you build, change, fix or review an automation, object, app, AI agent, API, webhook, connection or environment variable on UnifyApps, and before planning such work. Holds the core rules for every asset type, the logic rules (contract, acceptance cases, absent values, dates, state), one rules file per asset type with a self-check, generated appendices of every automation-review rule and every P0/P1 app rule, and DECISIONS.md, the use-case choices to ask instead of assuming.
---

# Team build rules

Read `README.md` in this folder first: it says which file covers which asset type, the rule tags (MUST, SHOULD,
ASK → D<n>), which source wins when sources disagree, and when a config counts as done.

Then, for every piece of work:

1. `CORE-RULES.md` and `LOGIC-RULES.md`: always.
2. The asset's rules file: `AUTOMATION-RULES.md`, `OBJECT-RULES.md`, `APP-RULES.md`, `AGENT-RULES.md` or
   `API-AND-INTEGRATION-RULES.md`. Its appendix, where one exists, is a lookup table: check its rows for every kind of
   step or block you use.
3. `DECISIONS.md`: a solution-memory decision that answers an entry is the answer. An open entry that applies is asked
   (by the main session) or, with nobody to ask, taken at its default and reported as assumed.
4. End your report with the self-checks of LOGIC-RULES and the asset's rules file, each item ticked or explained.

A rule here never overrides a safety or security rule of the platform's own skills (`ua-safety`,
`ua-secure-by-default`); where both apply, follow both.
