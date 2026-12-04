# Using these rules with UnifyApps Headless (and other AIs)

Read from the `ua` plugin, version 3.76.5. Re-check this file when the plugin's major version changes.

## Why Headless builds still need a review

| Gap | What Headless does today | What these files add |
|---|---|---|
| **The score gate does not block** | Builders bring the Best Practice score to 90 in **at most two fix rounds**; every check still failing becomes a `best practice exception` note, and "an exception never blocks the task" (automation-agent; app-agent the same) | Done means the self-checks pass and every exception is accepted by the user (README step 4) |
| **Only the product's checks** | The automation builder reads the product's 87 checks. The product does not score the 10,000-row read cap, Excel writes in loops, heavy work in in-memory runs, unbounded batch fan-out, update-by-id erasing fields, schedule overlaps, lost sync windows, and more | AUTOMATION-RULES and its appendix carry all ~250 `automation-review` rules |
| **Builders don't know the team's choices** | Builders load their own skills (table below); nothing tells them reporting-on, Groovy-only, naming or the page data-source rule | DECISIONS.md, answered once and saved as solution memory |
| **No requirement-to-test step** | Builders test-run what they built, but nothing makes them list the acceptance cases first | LOGIC-RULES §1 and §8 |
| **Indexes are a hand-off** | The automation builder checks reads against indexes and reports `index needed:`; only the object builder (fde-agent) can add one, as a separate piece | AUTOMATION-RULES §0: the index is named in the plan before building |
| **External standards** | Security comes from `ua-secure-by-default` (six rules) | OWASP web, API and LLM Top 10s, WCAG 2.2, and AWS, Google SRE and Azure reliability patterns, cited per rule |

Skills each builder preloads today:

| Builder | Preloaded skills |
|---|---|
| automation-agent | automation-performance, automation-runtime, automation-testing, ua-safety, ua-secure-by-default |
| app-agent | app-craft, app-design, app-page-build, app-verify, ua-safety, ua-secure-by-default |
| fde-agent | object-storage-manager, object-performance, ua-safety, ua-secure-by-default |
| agent-builder | agent-builder, ua-safety, ua-secure-by-default |
| graph-agent | context-graph-sources, ua-safety, ua-secure-by-default |
| code-app-agent | app-code-build, ua-safety (no ua-secure-by-default) |

## Wiring it in: what reaches the builders

Headless builders **skip the solution's `CLAUDE.md`** (its guide says "every brief you write carries its decisions and
corrections word for word"), and on a plan run the brief is written from a fixed template, not by the main session.
A note in `CLAUDE.md` asking the main session to "add the rules to every brief" therefore misses plan runs.

What *does* reach every builder, on direct builds and plan runs alike, is **solution memory**: the brief carries every
`decisions` line word for word, and "When a decision names a skill for this work: Load the <skill> skill before your
first write." So:

1. **Install this folder as a skill** named `team-build-rules` (it has a `SKILL.md`). Put it in the solution
   folder at `.claude/skills/team-build-rules/` (safest: builders may not be allowed to read outside the solution
   folder), or in `~/.claude/skills/team-build-rules/` for every solution on the laptop.

2. **Save one solution-memory decision** (from the solution folder):

   ```
   memory remember decisions "Every build, fix or review of an automation, object, app, agent, API, connection or env variable: load the team-build-rules skill before your first write, follow CORE, LOGIC and the asset's rules file, and end your report with their self-checks."
   ```

   It lives on the solution record, so the whole team gets it (on `storage: local` it stays in that folder). Keep it to
   this one line: past 4,000 characters, only the 3 most recent decisions are inlined in a brief.

3. **Save each DECISIONS.md answer as its own one-line decision**, e.g.
   `memory remember decisions "D3: Enable Reporting only on objects that analytics or reports read."`
   Builders then apply the team's choices without asking again.

4. **Add this to the solution's `CLAUDE.md`**, outside the block Headless manages (Headless rewrites only between its
   markers). This part is for the main session, which does read it:

   ```markdown
   ## Team build rules
   Load the team-build-rules skill before planning or reviewing. Before the first build of a task, collect the
   open entries of its DECISIONS.md, ask them in one question, and save each answer with `memory remember decisions`.
   Accept a builder's result only with its self-checks, every acceptance case as passed / failed / not run, and every
   `best practice exception` line; show me each exception, and fix the ones I don't accept.
   After the build, run /ua:sab-review-build with its own standards (do not name these files as its standards
   document: that would replace SAB's names and sizes) and, for automations, the automation-review skill. Fix every
   Blocker or Major SAB finding and every HIGH or MEDIUM automation-review finding before deploy.
   ```

5. **Test it once.** Ask Headless to build a small automation that reads a growing object in a loop and writes the
   results. Expected: it asks the decisions, writes acceptance cases, uses one paged fetch and a bulk write, names the
   index, reports both self-checks, and the review finds nothing HIGH or MEDIUM. Not yet confirmed: that a builder
   agent can load a skill installed outside the plugin. If it cannot, the memory line still carries the instruction;
   point it at the files' paths inside the solution folder instead.

## The lasting fix (a change to Headless itself)

Share these with the Headless team. Each closes one gap for everyone:

1. A **team rules** setting: a skill every builder preloads, the way most of them preload `ua-secure-by-default` today.
2. The Best Practice gate **blocks** below 90 unless the user accepted each exception in this session.
3. The `automation-review` engine (or its rules) runs as the automation builder's post-save check, beside the product
   score.
4. A planning step that asks the DECISIONS questions once and saves the answers as decisions.
5. Acceptance cases (LOGIC-RULES §1) written into the plan and run by the builder.

## Other AIs (ChatGPT, Gemini, Claude without the plugin)

The rules files are plain text and self-contained: each rule states the behaviour and the number. Give the AI
README.md, CORE-RULES.md, LOGIC-RULES.md, DECISIONS.md and the asset's rules file (plus its appendix as a lookup
table), and ask it to finish with the self-checks. Skill, check and rule names in the files are references for the
reviewer; the AI does not need to open them.
