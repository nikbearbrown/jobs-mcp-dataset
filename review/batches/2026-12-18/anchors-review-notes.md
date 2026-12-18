# O*NET level-anchor review notes, 2026-12-18

This is an independent reviewer pass over batches 11, 12 and 13. Each batch proposes `facts.evidence_examples` for ability, knowledge or skill records, taken from the O*NET 31.0 level-scale anchors. I did not write these proposals. I did not read the proposer's working folder or code. I wrote only the three `verdicts.jsonl` files and this note. I did not edit records, sources or git state. Checks ran between 00:44 and 00:47 EST on 2026-12-18.

## Result

| Batch | Lines | Accepted | Needs evidence | Conflict | Rejected | Duplicate |
|---|---|---|---|---|---|---|
| 11-ability-evidence-examples | 52 | 52 | 0 | 0 | 0 | 0 |
| 12-knowledge-evidence-examples | 33 | 33 | 0 | 0 | 0 | 0 |
| 13-skill-evidence-examples | 35 | 35 | 0 | 0 | 0 | 0 |
| **Total** | **120** | **120** | **0** | **0** | **0** | **0** |

I found no mismatches in identity, value, order, scale, locator or current state.

## Source

- **Archive:** `db_31_0_text.zip`, a copy in the session scratchpad. Its sha256 is `6883548adf5fde64cf6f801b35d15519c9225f2732c3cab0e281c652d16b23a9`. This equals `archive_sha256` in `dataset/evidence/onet-31.0/index.json` and the hash quoted in every proposal's `release_or_version`.
- **Edition:** the archive's `Read Me.txt` says "O*NET 31.0 Database, August 2026 Release".
- **Extraction:** I unzipped the archive into a new reviewer-only folder. My scripts lived in a separate folder.
- **Files read with my own parser:**
  - `Level Scale Anchors.txt`: 483 rows, 161 elements, all scale `LV`. The file uses CRLF line endings. No anchor description has leading, trailing or doubled spaces.
  - `Scales Reference.txt`: `LV` Level, minimum 0, maximum 7.
  - `Content Model Reference.txt`: 3,007 rows.

## Method

I checked every line by script, then compared eight lines by hand against the raw anchor rows. The eight covered both comprehension abilities, three abilities with unusual anchor sets (1/2/6, 1/4/7 and 3/4/5), the first and last knowledge lines, and the first and last skill lines. For each line:

1. **Format.** The repo checker `scripts/check_proposals.py` passes all 120 lines (52, 33 and 35). For every line:
   - `field_path` is `facts.evidence_examples` and `kind` is `field_value`.
   - `record_family` matches the batch.
   - The source URL is the pinned 31.0 text archive.
2. **Baseline.** `base_commit` is `1def6ef2cf5bacb7b7dbd06b8511decd4e0cfc86`, which is HEAD of `overnight/2026-12-18-dataset-batches`. None of the 120 record files has a diff against that commit or a working-tree change. I re-ran the whole check at the end and got the same result.
3. **Identity.**
   - In each record, `entity_id` equals `record_id` and `record_type` equals the family.
   - The vocabulary in `facts.descriptor.value` is `O*NET`.
   - The record's `code` appears in `Level Scale Anchors.txt` under exactly one Element Name. That name equals the record's `display_name` and the name in `Content Model Reference.txt`.
   - Each code sits in the right branch: abilities under `1.A` Abilities (52), knowledge under `2.C` Knowledge (33), and skills under `2.A` Essential Skills (10) or `2.B` Transferable Skills (25).
   - Each skill record's `category` agrees with its branch: `essential_skill` for 2.A and `transferable_skill` for 2.B.
   - The comprehension codes are right: `oral-comprehension` is 1.A.1.a.1 Oral Comprehension, and `ability-written-comprehension` is 1.A.1.a.2 Written Comprehension. Reading Comprehension, the skill, is 2.A.1.a.
   - No record ID or descriptor code appears twice across the three batches.
4. **Exact value.** Each proposed list equals one string per anchor row, `Level <Anchor Value> of 7: <Anchor Description>`, in ascending anchor value, with string equality. Each list covers every anchor row for that element, all on the `LV` scale. Each element has 3 anchors, but the values vary: 2/4/6 for most abilities and all skills, 1/4/7 for all knowledge, and other sets such as 1/3/5 and 3/4/5 for some abilities. Every proposal kept its element's own values. Each `locator` equals `Level Scale Anchors.txt: <code> | LV anchors <values>` for the right values.
5. **Current state.** In every target record, `value_status["facts.evidence_examples"]` is `not_researched`, which equals the proposal's `current_status`. The stored `value` and `evidence` are both empty lists, and `current_value` is `[]`, so nothing would be overwritten.
6. **Coverage.** Proposals plus held items account for every record in each family: 52 of 52 abilities, 33 + 2 of 35 knowledge records, and 35 + 6 of 41 skills. No item is both proposed and held. Every anchored element in branches 1.A, 2.A, 2.B and 2.C has a proposal. The other 41 anchored elements are Work Activities (4.A), which are out of scope here.

## Held items (batches 12 and 13)

I checked all 8 held items:

- **Knowledge:** `software-engineering` and `statistics`.
- **Skills:** `data-visualization`, `database-design`, `design-of-experiments`, `digital-accessibility`, `project-management` and `version-control`.

In each held record, `facts.descriptor.value` has vocabulary, code and category all null, and `value_status["facts.descriptor"]` is `not_researched`. None of the display names is an element name in `Content Model Reference.txt`, ignoring case. The nearest matches are software categories (2.E), interest areas (1.B.3) or detailed work activities (4.A), and none of them has LV anchors. Holding these records is correct. Do not guess a code for them.

## Field meaning

The O*NET data dictionary describes this file as holding "all scale anchors utilized in the data collection survey" for item-specific scales. I read the 30.0 dictionary page; the 31.0 dictionary URL returned 404. So the anchors are example activities that mark points on the 0 to 7 Level scale for one descriptor. They are not requirements of any occupation.

I judge the mapping to `evidence_examples` fair, for three reasons:

- These records describe the descriptor itself, not an occupation, so no requirement is implied.
- The `Level n of 7:` prefix keeps each example tied to its point on the scale, so a reader cannot take a high anchor as the meaning of the whole descriptor.
- "of 7" is the true LV maximum.

The prefix does not say that the scale starts at 0, or that the examples are O*NET survey anchors. The evidence locator carries that provenance. I did not mark any line needs_evidence for this.

**Suggestions for applying (not conditions of acceptance):**

- Write the evidence as `{"source_id": "onet-31", "locator": "<the proposal locator>"}`.
- Keep the exact strings.
- For abilities, a later batch could use `facts.measurement_note` to say that these are O*NET survey anchors on the 0 to 7 Level scale.

## Rights

- The archive's own `Read Me.txt` says the O*NET 31.0 Database is licensed under CC BY 4.0.
- `https://www.onetcenter.org/license_db.html`, read on 2026-12-18, now names 31.1 as current. It lists no exception for the downloadable database files. Its exceptions cover the Career Exploration Tools and other website content.
- `dataset/sources.json` entry `onet-31` records CC BY 4.0 with attribution.
- `dataset/README.md` carries the O*NET attribution, the statement that the data was modified and USDOL/ETA has not endorsed it, and the trademark line.
- Quoting the anchor text with a level prefix is a permitted adaptation under CC BY 4.0 with that attribution.

## Observations

- **Release-specific text.** The anchor text comes from the 31.0 release. For example, the Written Comprehension level 6 anchor in this file is about repairing Artificial Intelligence systems. If the dataset moves to 31.1 or later, re-check these values. Do not assume they carry over.
- **Missing table in the index.** `dataset/evidence/onet-31.0/index.json` does not list `Level Scale Anchors.txt` among its tables. The locators cite the file inside the pinned archive directly, as existing records already do for `Content Model Reference.txt`.
