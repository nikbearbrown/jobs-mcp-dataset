# Review notes: batch 63, occupation aliases from compound-name parts (from role batches 34, 35 and 40)

**Summary.** I accepted 31 of the 32 lines and marked 1 as a conflict. The batch proposes 34 aliases, and 33 of them are fine.

The one conflict is line 16, floor-sanders-and-finishers. Keep "Floor Finisher" and drop "Hardwood Floor Sander". The second item is not a part of the name. It is the existing alias "Floor Sander" with a redundant qualifier, since the occupation is defined as sanding wooden floors. Batch 40's reviewer kept it as a specialty role.

Every check in the brief passed for every line:
- Every cited row exists under the record's own code, in Sample of Reported Titles.txt with My Next Move = Y, and in Job Titles.txt.
- No alias, or any variant of it, is filed under another O\*NET-SOC code.
- No occupation, role or alias at HEAD already has the name.
- Every `current_value` matches HEAD.

The three titles you asked about are all fine as aliases:
- "Crane Operator": 39 crane-operator forms under 53-7021.00, and only "Logging Crane Operator" elsewhere.
- "Bus Mechanic": filed only here, and the occupation's description covers buses.
- "Maintenance Painter": filed only here, and the occupation's description covers building and structure painting.

12 accepted lines carry a flag or a note on how the title relates to the name. These are listed below.

**One thing for the applier.**
- `proposed_value` holds only the items to add, on populated and empty records alike. On the 10 populated records, append it to the existing aliases; do not replace them.
- Add `evidence` and `review_status` to each new item, as the existing items have them. Each alias is in both Sample of Reported Titles.txt and Job Titles.txt under its code, so either table works as the evidence locator.

I am an independent reviewer and did not write the proposals; I reviewed them on 2026-12-18. I changed no record, source, receipt, script, git state or branch. The only files I wrote are `verdicts.jsonl` and this note.

## Result

| Verdict | Lines |
|---|---|
| accepted | 31 |
| conflict | 1 |
| duplicate | 0 |
| needs_evidence | 0 |
| rejected | 0 |
| **total** | **32** (34 aliases; 33 fine) |

`verdicts.jsonl` has one line per proposal line, in the same order. Its keys are record_id, record_path, verdict, reason and checked_locator.

### Not accepted

| Line | record_id | Verdict | Why |
|---|---|---|---|
| 16 | floor-sanders-and-finishers | conflict | **Accept "Floor Finisher" only.** It is one exact part of the name and unique to 47-2043.00. "Hardwood Floor Sander" is the existing alias "Floor Sander" plus "Hardwood". The occupation is defined as sanding "wooden floors", so the qualifier is redundant and the item adds nothing. It is not a component; batch 40 kept it as a specialty role. |

## Source check

- **Archive.** I used the same read-only copy as for batches 34 and 35, at `<scratch>/reviewer-3435/archive/db_31_0_text.zip`. I re-hashed it for this review: its sha256 is `6883548adf5fde64cf6f801b35d15519c9225f2732c3cab0e281c652d16b23a9`. That matches the brief and every line's `release_or_version`. The tables were extracted to `<scratch>/reviewer-3435/onet/db_31_0_text/`.
- **Code.** All scripts run with `python3 -I` and are in `<scratch>/reviewer-3435/scripts/`:
  - `batch63.py`: rows, other codes, names at HEAD, current_value and pending proposals.
  - `contain63.py`: other-code titles that contain each alias.
  - `q.py`: grep.
  - `verdicts63.py`: writes the verdicts.

  I did not read the coordinator's scratchpad `work/` folder or any other reviewer's folder.
- **Rights.** `dataset/sources.json` → `onet-31` records the O\*NET 31.0 Database under CC BY 4.0. Every line reuses only the title text, with `reuse_basis` "O\*NET CC BY 4.0; title text only". The url is the official O\*NET download.
- **Base and HEAD.**
  - All 32 lines have `base_commit` 977fee5 (batch 40's roles). HEAD is now 5c1927f, one commit later, which adds IPEDS institution types for 8 universities. It touches no occupation or role, so the base is stale only in name.
  - No role from batches 34, 35 or 40 with any of these titles exists at HEAD. The coordinator's applier did not apply them, which confirms the hand-off.

## Method

1. **Rows.** Each locator `Sample of Reported Titles.txt: <code> | <title>` exists with My Next Move = Y. The code equals the record's `facts.classification.value.code`, and the title equals the alias name. All 34 also appear in Job Titles.txt under the same code.
2. **Other codes.** I ran the same normaliser and index as for batches 34 and 35. It covers plurals, spacing, parentheticals, spelling, expanded abbreviations, fused-word splits, gendered forms and listed leading qualifiers, with keys built as word, compact and sorted-bag forms. I added a stemmed-bag pass and a containment scan, which lists every other-code title that contains the alias. Neither scan found a variant anywhere.

   The containment scan found only domain-qualified or helper titles:
   - Logging Crane Operator (45-4022.00).
   - Bridge and Highway Construction Inspector (17-3022.00).
   - Warehouse Shipping Clerk (53-7121.00).
   - Cement Finisher Helper and Terrazzo Finisher Helper (47-3019.00).
   - Boat Hoist Operator Helper (53-7199.00).
   - Rubber Boots and Shoes Repairer (49-9099.00).

   None changes the bare title's default sense.
3. **Names at HEAD.** I compared each alias, using the same keys and stemmed bags, against every occupation display name, every alias on every occupation, and every role under `roles/`. There were no hits. I also compared against every other proposal in `review/batches/2026-12-18/`. The only matches are the original role lines in batches 34, 35 and 40 that this batch replaces, none of which was applied.
4. **current_value.** For the 10 populated records, the names and kinds in `current_value` equal the HEAD aliases in order: lines 6, 7, 15, 16, 19, 20, 22, 27, 30 and 32. `current_status` equals `value_status.aliases`, which is `populated` for those 10 and `not_researched` for the other 22. No new item is already present. HEAD items also carry `evidence` and `review_status`, which `current_value` omits; that is expected.
5. **Meaning.** I judged each alias as a name for the whole occupation, using the batch-44 rule: a part is fine when the bare title's everyday default is this occupation. I read the descriptions in Occupation Data.txt for the cases in doubt: 47-2043.00, 53-7021.00, 47-2141.00, 49-3031.00, 37-3012.00 and 33-3051.04.
6. **Kind.** `alternate_title` fits every item. Each is an O\*NET reported title, not a spelling or spacing variant of the occupation name.

## Judgment notes

- **The coordinator's three questions.**
  - *Crane Operator → Crane and Tower Operators.* Fine. It is the main job, and a tower operator in this occupation is a tower-crane operator.
  - *Bus Mechanic → Bus and Truck Mechanics and Diesel Engine Specialists.* Fine. The nearest other-code title, "Coach Mechanic" (49-3043.00), means a rail coach.
  - *Maintenance Painter → Painters, Construction and Maintenance.* Fine. It is the head with one of its qualifiers, the same pattern as "Transit Bus Driver" on line 4. "Industrial Painter" is split with 51-9124.00 but is a different title.
- **Not every item is an exact part.** These four are not exact parts, but each still names the occupation and is accepted with a note:
  - 5 Camera Repair Technician: a synonym of the part Camera Repairer.
  - 6 Cement Finisher: it crosses the two existing aliases, Cement Mason and Concrete Finisher.
  - 10 Freezer Operator: a synonym form of Freezing Equipment Operator.
  - 17 Compressor Station Operator: the part with "Gas" dropped.

  The `evidence_summary` sentence "each names one part" is approximate for these four.
- **Scope words dropped.**
  - 26 Pesticide Applicator drops "Vegetation". Structural pest-control workers (37-2021.00) also apply pesticides, but O\*NET files every Pesticide Applicator form under 37-3012.00, so the default holds.
  - 4 Transit Bus Driver keeps "Transit", which is what separates it from the bare "Bus Driver" that batch 44 rejected.

## Accepted lines with flags or notes (12)

- **Other-code titles that are domain-qualified or synonyms, not variants:**
  - 8 construction-and-building-inspectors: Bridge and Highway Construction Inspector, 17-3022.00.
  - 10 cooling-and-freezing-equipment-operators-and-tenders: Freezer Worker, 53-7062.00.
  - 11 crane-and-tower-operators: Logging Crane Operator, 45-4022.00.
  - 12 customs-and-border-protection-officers: Customs Agent and Customs Inspector, 13-2081.00 and 13-1041.08.
  - 28 shipping-receiving-and-inventory-clerks: Warehouse Shipping Clerk, 53-7121.00.
- **Not an exact part, but names the occupation:** 5 camera-and-photographic-equipment-repairers, 6 cement-masons-and-concrete-finishers and 17 gas-compressor-and-gas-pumping-station-operators. Line 10 is listed above.
- **Scope word dropped:** 26 pesticide-handlers-sprayers-and-applicators-vegetation.
- **Short form inside the string:** 20 legal-secretaries-and-administrative-assistants ("Legal Admin Assistant") and 31 water-and-wastewater-treatment-plant-and-system-operators ("WW Operator"). Do not index "WW" on its own. Line 20 is also distinct from the existing role legal-assistant, which sits under 23-2011.00.
- **Scope note:** 3 bus-and-truck-mechanics-and-diesel-engine-specialists. The alias is narrower than the occupation, which also covers diesel engines.

## Limits

- The variant and meaning judgments are mine and rest on the O\*NET 31.0 tables and descriptions alone.
- I checked names against HEAD 5c1927f and against the proposals present in `review/batches/2026-12-18/` at the time of review. A later alias or role batch could still collide.
