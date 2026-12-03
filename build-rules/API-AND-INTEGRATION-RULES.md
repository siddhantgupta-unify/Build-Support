# API, webhook and integration rules

For API Platform endpoints, collections, policies, clients and access profiles; inbound webhooks; connections; custom
connectors; environment variables and masking keys. CORE-RULES apply too. Sources: `ua:api-groups`, `ua:api-access`,
`ua:api-policies`, `ua:connection-manager`, `ua:connector-build`, `ua:connector-auth`, `ua:env-variables`, and the
`automation-review` security checks.

## 1. Exposing an API

- **MUST** — Every API has an access profile with authentication. No Auth only when the user asks → **ASK D14**. An
  active No Auth profile on a group lets every call in: adding a keyed profile beside it locks nothing.
- **MUST** — A deployed webhook automation gets an API in the **default webhook group, whose access profile is No
  Auth**. That URL stays open whatever you add, and no tool can close it; a second API in an authenticated group does
  not close the first. So the automation's **first step verifies the caller**: an HMAC signature (SHA-256, compared in
  constant time, with the event timestamp inside a 5-minute window to stop replays) or a shared secret token from a
  sensitive env var, and rejects anything else. Whether the automation can read the raw, unparsed body that a
  signature covers must be checked on your platform version; if it cannot, use the token (Standard Webhooks spec;
  Stripe webhook docs).
- **MUST** — A webhook API answers 200 before its automation runs, and a webhook automation cannot return data (use a
  Trigger-via-API callable when the caller needs an answer). Pausing a webhook automation loses the events sent
  meanwhile.
- **MUST** — Never assume webhook events arrive once or in order: dedupe on the event id, and re-read the record's
  current state before acting (Stripe "Event ordering").
- **MUST** — Webhook automations are idempotent: a duplicate check or an upsert on the event id (resent events repeat
  the work otherwise).
- **MUST** — Every public-facing API gets a rate limit or quota; the numbers are **ASK D23** (Headless builders report it
  as `needs_confirmation` when the task did not name one). A limit on an API or group is one counter shared by every
  caller; a per-caller limit goes on the access profile. Flows open to abuse (sign-up, OTP, orders) get a per-caller
  limit (OWASP API6:2023). A Timeout or Cache policy does nothing unless its switch is on (`customizeTimeout`,
  `cacheResponse`).
- **MUST** — Never cache a per-user answer through a Cache policy: its key is built only from values the caller sends,
  so a per-user key can be spoofed by sending someone else's value.
- **MUST** — An API endpoint takes no user id and no record id it trusts without checking against the caller
  (`IDOR_USER_INPUT`, `RECORD_ID_FROM_CALLER`). Non-success answers are declared and returned with the right status
  (CHECK_21).
- **MUST** — The backing automation answers within the API timeout (300 s default; aim for seconds). Long work returns
  202 with a status link → **ASK D18**.
- **MUST** — CORS lists real origins only; IP allow lists where the caller set is known.
- **MUST** — With no CORS policy every origin is allowed, with credentials: add one for any API a browser calls, and
  turn `originRequired` on so a wrong origin is refused.
- **MUST** — A fallback response never stays at 200: give it a 5xx so failures are visible.
- **MUST** — Admin and destructive endpoints sit in their own API group with a stricter access profile (OWASP API5:2023).
  Test, debug and old-version endpoints are removed before handover (OWASP API9:2023).
- **MUST** — Inputs are validated (CORE C8a) and writes map named fields only, never the whole request body (OWASP
  Mass Assignment Cheat Sheet; API3:2023). Outputs return only the fields this caller may see.
- **SHOULD** — A public API that creates things accepts an `Idempotency-Key` header and stores it with the result: the
  same key and body returns the first result (IETF draft "The Idempotency-Key HTTP Header Field"). Long work answers
  202 with a status link that reports NotStarted / Running / Succeeded / Failed and stays readable at least 24 h
  (Microsoft REST API Guidelines, long-running operations).
- **MUST** — A key is shown once: never copy it into chat, a plan, a file or a log. Rotate a key that leaked.
- **MUST** — Prove the API with a real call on safe test data (`ua:api-insights`).

## 2. Calling out (Custom HTTP, connectors)

- **MUST** — HTTPS only, certificate checks on, authentication on every call to a non-public API (CHECK_75; a public
  API that needs no auth is the only exception).
- **MUST** — Base URL is host only, from an environment variable or the connection (CHECK_30, CHECK_31).
- **MUST NOT** call an internal address (`*-svc`, `cluster.local`, private IPs, `169.254.169.254`, `/internal/`) or a
  host or URL built from caller input (SSRF). When a URL comes from data, check its host against an allow-list in an
  env var, and do not follow redirects to other hosts (OWASP SSRF Prevention Cheat Sheet).
- **MUST** — Timeout, error path, status check and safe retry on every call (CORE C16, C17; AUTOMATION-RULES §6).
- **MUST** — Tokens are cached for their lifetime, not fetched every run (`TOKEN_FETCH_EVERY_RUN`).
- **MUST** — Page through APIs that page; respect the provider's rate limit with a node rate limit or a bulkhead.

## 3. Connections and custom connectors

- **MUST** — Credentials live in the connection; a run never reads them into a variable, a record or a reply.
- **MUST** — One connection per system and environment, referenced by the environment's own connection, never by a
  typed connection id (it breaks after a changeset).
- **MUST** — A custom connector's authentication references connection fields, never literal values; a connector
  holds one authentication per type, and saving a type it has replaces it → ask before replacing.
- **MUST** — Never put a literal secret in a custom connector's authentication: it is stored on the connector and every
  connection then signs in as that one account. `{{systemInputs.__ENV__.X}}` in a connector action's own request is
  sent empty on real runs: put the value in a connection field.
- **MUST** — Scopes are the fewest the actions need.
- **MUST** — Deleting a connection breaks everything that uses it: find the users first, prefer disabling it, and get
  a yes.
- **SHOULD** — Watch a connection that many automations share under heavy load: its pool can run dry and fail every
  automation on it ("Connection is not available, request timed out"). Spread heavy jobs or rate-limit them.

## 4. Environment variables and masking keys

- **MUST** — Use an existing variable before creating one; never overwrite a value unless the task says so (every
  automation that reads it changes).
- **MUST** — Values come from the user, never invented. Secrets are **sensitive** variables. The user gives a secret in
  chat or on the Environment Variables screen; it is saved at once with `sensitive: true` and never repeated in a plan,
  brief, task, file, report or reply. Pages can read only non-sensitive variables (`envVariables['NAME']`).
- **MUST** — Names are UPPER_SNAKE_CASE with the system or area first (`SAP_BASE_URL`); global vs workspace scope is
  chosen at create and cannot change.
- **MUST** — The same name exists in every environment the config moves to (CHECK_36).
- **MUST** — Input key names that carry secrets or personal data (token, apiKey, password, userId…) are in the
  tenant's Masking Keys, or the step's logging is off (CHECK_2).
- **SHOULD** — A changed value reaches the next run (saving clears the cached copy); a run already in progress keeps
  the old value. A misspelled name reads as empty with no error, and names are case-sensitive.

## Self-check

- [ ] Every API and webhook authenticated (or public by recorded decision), rate limited, idempotent
- [ ] No caller-supplied identity or record id trusted; per-user answers never cached by a policy
- [ ] Every outbound call HTTPS, authenticated, host from env/connection, never internal or caller-built
- [ ] Credentials only in connections or sensitive env vars; no key copied anywhere; masking keys set
- [ ] Every referenced connection and env var exists in each target environment
- [ ] A real call made on test data
