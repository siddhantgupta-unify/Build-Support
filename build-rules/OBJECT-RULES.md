# Object rules

Read CORE-RULES.md first; this file adds to it. Tags and source order: README.md. `ASK → D<n>` = a use-case choice in DECISIONS.md: ask, don't assume.

Read this before you create or change a UnifyApps Storage object (its fields, keys, indexes or settings). **MUST**
= the review blocks it; **SHOULD** = fix before go-live unless the user agrees otherwise. Tags name the review
rule (`automation-review`) or the app rulebook rule (`app-best-practices`, area OBJ) that enforces it.

An object has **no draft**: a schema, key or index change is live the moment it is saved. Creates and additions that
the agreed plan names go ahead. Deleting or removing a field, changing a type, and any index change the plan did not
name need the user's yes (Headless builders report them as `needs_confirmation`).

---

## 0. Before you create an object

1. **MUST** — Write down its purpose, its expected record count now, its daily inflow, and its size at 10× and 100×.
   An unknown count is a finding in itself.
2. **MUST** — List every read it will get, one line each:
   `<who reads it> · filter <field = / in / range> · sort <field> · <how often> · <who waits>`.
   Include the reads you can predict: "my items" by owner, a child by its parent id, a lookup by a typed code, a feed
   by owner + time, a dashboard grouping.
3. **SHOULD** — Choose the store before data lands: JSON (Mongo) for operational objects, analytics only where
   analytics reads it. Changing it later means a migration.

## 1. Fields and schema

- **MUST** — Same field, same name and type in every object that holds it. Field case: follow the solution's existing objects, SAB snake_case for a new one (**ASK → D6**). No two fields that differ
  only by case (`year` / `Year`): the analytics copy cannot hold both `FIELD_CASE_COLLISION`.
- **MUST** — Store a choice from an editable list (status, stage, tag) as a stable machine key or the option's id,
  and show the label. Never filter on display text.
- **MUST** — Store money as integer minor units with a currency code, never a float.
- **MUST** — Store every date and datetime as **epoch milliseconds**: `{type: integer, format: date | date-time,
  dateFormat: epoch}`. Never ISO text: an EQUAL filter on mixed formats matches nothing.
- **MUST** — A file field is `{type: object, format: file-uploader}`; write the file object (descriptor), never base64
  and never a bare URL string (a string is stored as `{}`).
- **SHOULD** — Link two objects many-to-many through a junction object, not an array of ids on one of them.
- **MUST** — Give every input and output schema its full field list so later steps can map them.
- **MUST** — `required` is the object's list of field keys, not a per-field `"required": true` (that is saved, ignored,
  and later loses records).
- **MUST** — A field's type cannot change once the object has rows, and a rename is refused: add a new field (and remove
  the old one with a yes) instead.
- **MUST** — Booleans start `is_` / `has_`, dates end `_at` (time) or `_on` (day), picklist codes are the snake_case of
  the label (SAB). The object's name is unique in the tenant.
- **MUST** — Before you remove or rename a field, find every automation and page that writes or reads it: create and
  update fail on a removed field ("additionalProperties <field>").

## 2. Keys and identity

- **MUST** — Primary key only when the domain gives one unambiguous, stable natural key (which one: **ASK → D16**); it must be in `required`.
  The primary key **is** the record id: reads filter `id = value`, not the field by name `PK_FIELD_NOT_ID`.
- **MUST** — Uniqueness over several fields is **one** unique index over those fields, never `uniqueKey` on each
  field. Unique keys only on required, top-level fields `UNIQUE_ON_OPTIONAL`.
- **MUST** — Before setting a primary or unique key on an object with rows, check the existing rows are unique: a
  collision is a run-time `E11000` on the next write, not a save error. A missing value counts as empty, and empties
  collide.
- **MUST** — A primary key is a string, number or integer field; a record write that sends `id` itself is refused.
- **MUST** — A relationship the requirement names has a `foreignKey` (`{reference: "ENTITY_ID:<objectId>"}`) to an
  object that already exists (or is created in the same batch). Deleting a parent does not cascade: decide what happens
  to children.
- **MUST** — An object with an upsert key or a primary key: bulk create **replaces** whole rows. Writers must send
  every field, or use update-fields `BULK_CREATE_PK_PARTIAL`.
- **MUST** — A user-owned object has an owner field set from `USER.id` at create, by the server; the caller never
  sends it.

## 3. Indexes

The design method (from `automation-review` index-design and `object-performance`):

- **MUST** — Every read a page waits for, every read in a loop or a frequently called automation, and every read of
  an object that grows has an index. A small fixed object (a 20-row config table) needs none `INDEX_MISSING`.
  CHECK_86 may flag a correctly indexed read (it proposes every field descending, in filter order): do not reshape a
  correct index to satisfy it; record why (DECISIONS D20).
- **MUST** — Field order: **equality fields (EQUAL, IN) → sort fields (same order and direction) → one range field
  (LT, GT, BETWEEN)**. For cursor paging, end with `id`. A count's index holds every filter field.
- **SHOULD** — Among the equality fields, order only matters for reuse: put the field most other reads also filter on
  first, so one index serves them all. A rare status value (the few `pending` rows of a queue) can lead.
- **MUST** — An index on `(a, b, c)` serves reads on `a`, `a+b` and `a+b+c`, not on `b` alone. Extend an existing
  index (add fields at its end) before you add a new one. Never extend a unique index.
- **MUST** — At most **5** custom indexes per object. Rank reads by (how often × rows looked at); a read a person
  waits for comes first. When all five are used, report the read left without an index.
- **MUST** — A sort field is `sortable: true`. Sortable, filterable and searchable flags do **not** create indexes:
  the index does that.
- **MUST** — CONTAINS, ICONTAINS, ENDS_WITH, NOT_EQUAL and NOT_IN cannot use an index. For case-insensitive lookups,
  store a lower-cased copy and index it. Only STARTS_WITH can use an index for text.
- **MUST NOT** index `id` alone (it never builds), two list fields in one index (it cannot build), the deleted flag
  `d`, or use a name like a built-in index (saving replaces the built-in one) `INDEX_ID_ONLY`
  `INDEX_PARALLEL_ARRAYS` `INDEX_NAME_COLLISION`.
- **MUST** — To change an index: add the new one, wait for `SUCCESS`, then drop the old one. A change is a drop plus
  a full rebuild (about 12 s per million rows), with no index in between.
- **MUST** — Custom indexes exist only on MONGO-stored objects. Over the API, an index field is `properties.<key>`; the
  filter spelling `properties_<key>` silently indexes a field that does not exist. `cTm` and unique keys are already
  indexed: don't repeat them.
- **MUST** — After saving, read the index status back: `SUCCESS`, not `IN_PROGRESS` or `ERROR`. A failed drop stays
  listed and takes a slot `INDEX_ERROR` `INDEX_ERROR_ON_DELETE`.
- **MUST** — Save the object from a fresh full read. A body without the index list drops every custom index not in it
  `SCHEMA_OVERWRITE_DROPS_INDEXES`. Avoid schema edits to big objects at peak time: every save rebuilds the
  unique-key and retention indexes.
- **SHOULD** — Drop an index whose fields are the start of another index (it costs every write and serves nothing)
  `INDEX_REDUNDANT`.

## 4. Security and access

- **MUST** — Credentials for calling a system live in a connection or a sensitive environment variable (CORE C5). A
  credential that must be stored per record goes in a **Secure** field, set in the field's `format` (`secure: true` or
  `is_secure` is ignored). Users that read it need Decrypt permission: without it they get the encrypted text with no
  error, and every call made with it fails. Never store passwords, password hashes or card data in an app object.
- **MUST NOT** mark a field Secure when a lookup, duplicate check or filter reads it: Secure values match no filter.
- **MUST** — Mark personal fields as PII.
- **MUST** — Per-user data does not live in a Global Access object (every user can read and change every row)
  `GLOBAL_ACCESS_PER_USER_DATA`. Record permissions or an owner check protect it.
- **MUST NOT** set `skipPermissionsFilter: true` or `external: true` on an object an app reads unless the request
  asked for it.
- **MUST** — Grant the users, teams and roles record types only to an admin role.

## 5. Settings

- **MUST** — Turn webhooks on when a record trigger listens to the object; without them no event arrives
  `RECORD_TRIGGER_WEBHOOK_OFF`.
- **ASK → D3** — Enable Reporting only when analytics, SQL or reports read the object. It copies the whole record to
  the analytics store on every write. Decide it at create time: switching on later does not copy existing records.
  Team decision; the current BUILD-RULES rule 15 says "on for every object".
- **MUST NOT** turn on "Skip fetch before update" when the object has webhooks, reporting, audit, versioning or cache
  on `SKIP_FETCH_HOOKS`. Turn on cached reads for automations (`useCachedEntityStoreForAutomations`) only together
  with `cacheable: true` on a read-heavy, write-rare object; without `cacheable`, reads by id can be 5 minutes stale
  `STALE_CACHED_READS`.
- **MUST** — Turn Activity Tracking (`captureActivity`) on when the requirement needs an audit trail (SAB OBJ-04).
- **SHOULD** — An object that takes tens of thousands of rows a day (events, logs, notifications, staging) gets a
  retention rule or a clean-up/archive automation. Both delete data → **ASK → D11**. Retention exists only on MONGO
  and REDIS (units MINUTES, HOURS, DAYS). Count from `cTm` for "N days after creation": a blank `ttlField` or `mTm`
  restarts the clock on every write. Expiry sends no events, so the analytics copy keeps expired rows.
- **MUST** — Never update a JSON-store object through analytics nodes; the real records do not change
  `ANALYTICS_UPDATE_ON_MONGO`.

---

## Self-check before you save an object

- [ ] Purpose, record count, daily inflow and size at 100× written down
- [ ] Every read listed, and each is served by an index (or reported as left without one, with the reason)
- [ ] Index fields in the order equality → sort → range (→ `id`); at most 5; extended rather than added
- [ ] Sort fields `sortable: true`; no index on `id` alone, two lists or `d`
- [ ] Keys: primary key natural and required; multi-field uniqueness as one unique index
- [ ] Owner field set by the server; no per-user data in Global Access
- [ ] Credentials in Secure fields (never filtered); PII marked; no passwords or card data
- [ ] Webhooks on if triggered; reporting only where read; retention for high-inflow objects
- [ ] Saved from a fresh full read; index status read back as `SUCCESS`
- [ ] User approved the change (objects have no draft)
