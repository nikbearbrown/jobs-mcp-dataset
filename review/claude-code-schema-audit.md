I have enough to write the audit. Here it is.

---

## Jobs MCP Schema Audit

### What I read
`schema-index.txt`, `review-v02.py`, `public-validator.py`, `mcp.json`, and targeted ranges of both generated schemas. `mcp.json` is empty (`{"mcpServers":{}}`).

---

## Required Before First Population

### 1. No merge-precedence mechanism — CRITICAL
**Path:** neither schema, `review-v02.py:266–278`

`assert_preserved()` guards the one-time `--init` normalize pass but nothing governs subsequent imports. Two sources asserting different values for the same claim field have no resolution path — no `source_priority`, `import_batch_id`, or policy field anywhere.

**Fix (schema change required):** Add `import_sources: [{source_id: ID, priority: int, ingested_at: date}]` to the base record and enforce a "highest-priority-wins, preserve lower as evidence" rule in `normalize()`.

---

### 2. `academic_unit` / `healthcare_organization` unreachable via review pipeline — CRITICAL
**Path:** `public.schema.json` lines 52–53 (index), absent from `review.schema.json`

These two org types appear in the public schema's `oneOf` but not in the review schema. The review pipeline (`compile_schema()`) builds its type list from `reference-families.json` + `KINDS`; these types are not there. Records of these types can never be populated or validated through the review workflow.

**Fix (schema change required):** Either add both types to the review schema's generation (in `KINDS` and `SUBTYPE`) or remove them from the public schema until the review path exists.

---

### 3. `disputed` value_status is unenforced — HIGH
**Path:** `review-v02.py:253–263`

`validate_review()` checks every status except `disputed` — no value-emptiness check, no evidence requirement. A field can be `disputed` with a populated value and zero evidence and pass validation.

**Fix (validator change required before import):** Add to `validate_review()`:
```python
if status == "disputed" and not (isinstance(original, dict) and original.get("evidence")):
    raise ValueError(f"{path} disputed requires cited evidence")
```

---

### 4. `entity_id` / `organization_id` nullable in JSON Schema — HIGH
**Path:** `review.schema.json:80–88`, `public.schema.json:85–94`

Both schemas emit `anyOf: [string_pattern, null]` for all IDs (artifact of `draftify()`). Non-null enforcement exists only in `public-validator.py:59` as a Python assertion. Any consumer validating against the JSON Schema alone can accept ID-less records, breaking alias resolution and referential integrity.

**Fix (schema change required):** Strip the `null` arm from `entity_id` and `organization_id` in both schemas. In the review schema, use a pending-assignment sentinel value or a separate `id_pending: bool` flag rather than null.

---

### 5. No import provenance on evidence items — MEDIUM
**Path:** `review-v02.py:36`

`EVIDENCE = obj(source_id=ID, locator=STR)` — two fields only. No `extracted_at`, `transform_id`, or `agent_id`. When data arrives from automated extraction pipelines, there is no way to audit which pipeline version produced a given evidence pointer.

**Fix (schema change required before first automated import):** Add `extracted_at: date` to `EVIDENCE`. `transform_id` can follow later.

---

## Later Improvements (not blockers for initial population)

### 6. No record-level publication gate — MEDIUM
Publication gating is per-claim (`review_status: candidate → source_checked → reviewed`), but there is no record-level `publication_status` field. A record can be promoted from `visibility: internal` to `visibility: public` with the majority of its claims still at `not_researched`. The public validator only enforces `display_name` has evidence; all other claims may be unreviewed.

**Later fix:** Add `publication_status: enum(draft, review_pending, approved)` to the review schema base and require `approved` before projection to the public schema.

### 7. No conflict quarantine — LOW
`disputed` is a status value, not a staging record. For multi-source integration, conflicting claims have no place to live while awaiting resolution. 

**Later fix:** Add a `conflict_observation` record type (source_a, source_b, field, values, resolution_note) to the review schema.

### 8. `gaps` items allow all-null fields — LOW
**Path:** `review.schema.json:1143–1188` — all three gap sub-fields (`field`, `reason`, `next_source`) use `anyOf: [string, null]`. An all-null gaps entry passes validation.

**Later fix:** Make `field` and `reason` required non-null strings.

### 9. Evidence `source_id` nullable in public schema — LOW
**Path:** `public.schema.json:118–127` — `source_id` allows null in public evidence items. Caught by Python assertion (`e["source_id"] in sources`) but not by the JSON Schema itself.

**Later fix:** Remove the null arm from evidence `source_id` in the public schema.

---

## Conservative Initial Import Path

Use the existing `--init` mode as-is, but only after resolving issues 1–4 above:

1. Validate incoming source JSON against the base record schema
2. `normalize(schema, kind, sub, source)` — initializes unresearched fields, preserves source values
3. `assert_preserved(source, row)` — guards against accidental data mutation
4. Write to `review-data/v0.2/profiles/`
5. `validate_review(schema, row)` as final gate before any claim editing

Restrict first import to a single source per record family. Do not import `academic_unit` or `healthcare_organization` until issue 2 is resolved.

---

## What I Could Not Verify

- `reference-families.json`, `record.json`, `build.py`, `record_templates.py` — not present in this directory; `shape()`, `resolve()`, `collect()`, `dump()`, and `KINDS` are unverified
- `sources.json`, `manifest.json`, any existing record data
- Whether `job_posting_observation.employer_id` is enforced to reference an existing organization record (no cross-record referential integrity check is visible in the schemas)
- The MCP server configuration is empty; tool surface and access controls are unverifiable
