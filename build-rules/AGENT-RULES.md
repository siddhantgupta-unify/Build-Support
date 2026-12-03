# AI agent rules

For AI agents, their tasks, tools, skills, knowledge, MCP and A2A servers, and routines. CORE-RULES apply too. Sources:
`sab-review-build` checklist (AGT, CST), the app rulebook's AGENT area, `ua:agent-builder`, `ua:agent-knowledge`.

## 1. Scope and instructions

- **MUST** — One agent, one job. No two agents own the same job; an agent with many tools across unrelated areas, or
  long multi-step work, is split (AGT-09, AGT-10).
- **MUST** — Instructions are short and specific: role, goals, what to do when unsure (ask or say "not found",
  never invent). No two absolute rules (NEVER / ALWAYS / MUST) that order different actions. Reference data goes in
  knowledge, not instructions (AGT-01).
- **MUST** — No personal names, emails, internal URLs, ticket ids or secrets in instructions, skills or prompts, plus
  a rule against revealing them.

## 2. Tools

- **MUST** — Every tool has a `<verb>_<object>` name and a description that says **when** to call it. Every tool and
  skill the instructions name is attached under that exact name; tools it never needs are removed (AGT-03, AGT-04).
- **MUST** — A tool is enabled, backed by a **deployed** automation with declared inputs, and its connection is
  active.
- **MUST** — Complex operations reach the agent as one automation tool, not a chain of raw tools.
- **MUST** — A tool reads where reading is enough; writes and deletes are separate tools with their own checks.
  Hiding data is done in the tool or the connection's permissions, never by a sentence in a description.
- **MUST** — A tool's automation takes the user from the session, never from a tool argument (CORE C2), and returns
  only the fields the agent needs (no whole records, no raw HTTP bodies). Full tool outputs are not passed from agent to
  agent or re-sent each turn (CST-01).
- **MUST** — A tool's automation answers in seconds (it runs in-memory; the agent waits). Long work starts a durable
  run and returns a reference (AUTOMATION-RULES §1).
- **MUST** — Remove an IngestKnowledge tool unless users are meant to add to shared knowledge.

- **MUST** — Attaching a skill also switches on `loadSkill`; without it the skill is unreachable (AGT-03). A task whose
  only tool is that tool moves the tool up to the agent. Tool descriptions never tell the agent to invent data.
- **MUST** — A tool that takes an id from the model checks it against `USER.id` (or the record's owner) before reading or
  changing anything (AGT-04).
- **MUST** — A tool that sends, deletes, pays or writes in bulk goes through a human-approval step the agent cannot
  approve itself (OWASP LLM06:2025 Excessive Agency) → **ASK D26**.
- **MUST** — Treat model output as untrusted: validate it against the tool's input schema and enums before any write;
  never splice it into SQL, URLs, HTML or code (OWASP LLM05:2025).
- **SHOULD** — A tool's errors say how to fix the input; its results use readable names rather than bare ids, and are
  paged and truncated by default (Anthropic, "Writing effective tools for agents").

## 3. Knowledge

- **MUST** — Knowledge is current, complete for the topics the requirement names, and ready (`check_knowledge_status`)
  (AGT-02). Knowledge is shared no wider than the requirement allows (`accessibleTo`).
- **MUST** — An object past a few thousand records is reached through an automation tool with a filtered, paged query,
  not indexed as knowledge.
- **MUST** — PII is masked when indexing knowledge and in agent queries.
- **MUST** — Retrieval is filtered by the asking user's access to each source, not only by who may use the agent; memory
  is shared no wider than the requirement allows (OWASP LLM08:2025; AGT-06).

## 4. Model, limits and guardrails

- **MUST** — MaxIterations and MaxToolCalls set (CST-03). There is no token-limit field on the agent or its model card
  yet: report it as *not verified*. The model is a model card from `list_models` with `usable: true` (about a third are
  unusable and fail at run time, not at save), and `topicExecutionModel` is set to the intended model: with only
  `answerGenerationModel` set, a different model silently runs (AGT-07) → **ASK D19**. (CORE C22's environment-variable
  rule is for LLM steps inside automations, not the agent record.)
- **MUST** — At least one guardrail on (blocked messaging, denied topics, word filter, PII redaction or content
  filter), denied topics for every subject the requirement says to refuse, and PII Masking where personal data can
  appear (AGT-07). `set_guardrails` with `mode: replace` deletes the existing topics. **If your tools cannot set a
  control** (Headless's agent builder can write only denied topics), report it as a step for a person, never as done.
- **MUST** — Memory keeps personal or sensitive data only when needed and no longer than the requirement allows; a
  task has a clear end and only the tools its job needs (AGT-08).
- **SHOULD** — Requests to the agent are rate limited (AGT-12) where it sits behind the API Platform → **ASK D23**;
  otherwise report it as not verified.
- **MUST** — Deployments are reachable only by the users the requirement allows (AGT-06).
- **SHOULD** — Cache read-only, slowly changing tool results and knowledge searches (CST-02); never writes or approval
  state.
- **MUST** — Treat user text and retrieved text as untrusted (prompt injection): the model never picks ids, URLs,
  recipients or actions that tools then trust without a check.

## 5. Prove it

- **MUST** — An evaluation dataset with the requirement's main questions and edge cases, run before handover.
  **SHOULD** — the smallest model that passes it is the default.
- **MUST** — Read a trace of a real turn: the steps are in the designed order, no tool is called twice with the same
  arguments, no step is slow, every tool the design needs is offered (AGT-05).

## Self-check

- [ ] One job; instructions short, consistent, no reference data or personal data
- [ ] Tools named, described, attached, enabled, deployed; read-only where possible; identity from the session
- [ ] Tool automations answer in seconds and return only needed fields
- [ ] Knowledge ready, scoped, PII-masked; big objects through a tool, not knowledge
- [ ] Iterations and tool calls capped; usable model card and `topicExecutionModel` set; guardrails on (or reported
      for a person); deployment access scoped
- [ ] Ids from the model checked against the user; irreversible tools behind approval; model output validated
- [ ] Evaluation run and passed; one trace read
