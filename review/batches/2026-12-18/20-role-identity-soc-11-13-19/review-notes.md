# Review notes: batch 20, role identity for SOC major groups 11, 13 and 19

Reviewed 2026-12-18 by an independent reviewer pass that did not write the proposals. No records, git state, issues or remote branches were changed; the only files written here are `verdicts.jsonl` and this note.

## Result

| Verdict | Count |
|---|---|
| accepted | 317 |
| conflict | 5 |
| duplicate | 1 |
| needs_evidence | 0 |
| rejected | 0 |
| **total** | **323** |

`verdicts.jsonl` has one line per proposal line, in the same order.

### Not accepted

| record_id | Verdict | Other codes | Why |
|---|---|---|---|
| learning-and-development-specialist | conflict | 25-9031.00 | "Learning Development Specialist" (no "and") is listed under 25-9031.00 (Instructional Coordinators) in Job Titles.txt and Sample of Reported Titles.txt (My Next Move = N). |
| security-advisor | conflict | 41-3031.00 | "Securities Adviser" is listed under 41-3031.00 in Job Titles.txt. That is a singular/plural plus Adviser/Advisor variant, even though the meaning differs (financial securities, not protection). Held to fail closed; a maintainer may override. |
| fish-and-wildlife-biologist | conflict | 19-1029.04 | "Fisheries and Wildlife Biologist" is listed under 19-1029.04 and is also proposed on line 235 of this batch. |
| fisheries-and-wildlife-biologist | conflict | 19-1023.00 | "Fish and Wildlife Biologist" is listed under 19-1023.00 and is also proposed on line 229 of this batch. The two codes compete for one title. |
| board-certified-neuropsychologist | conflict | 19-3039.00 | Dropping the leading qualifier "Board Certified" leaves "Neuropsychologist", which is listed under 19-3039.00 (Psychologists, All Other) in Job Titles.txt. It also then equals the target occupation's own name. |
| forest-technician | duplicate | – | Near-duplicate (Forest vs Forestry) of "Forestry Technician (Forestry Tech)", which is proposed for the same code 19-4071.00. Keep forestry-technician, which also has O\*NET's short form. |

## Source check

- Archive: `<scratch>/onet31/db_31_0_text.zip`
- sha256 I computed: `6883548adf5fde64cf6f801b35d15519c9225f2732c3cab0e281c652d16b23a9`. This matches `archive_sha256` in `dataset/evidence/onet-31.0/index.json` and the sha quoted in every proposal's `release_or_version`.
- Extracted to a new directory of mine: `<scratch>/reviewer-20/onet/db_31_0_text/` (`Sample of Reported Titles.txt` 8,189 rows; `Job Titles.txt` 54,269 rows; `Occupation Data.txt`).
- My code: `<scratch>/reviewer-20/scripts/` (`review.py`, `loose.py`, `held_check.py`, `verdicts.py`), run with `python3 -I`. I did not read the proposer's `scratchpad/work/` folder or any other reviewer's folder.
- Rights: `dataset/sources.json` → `onet-31` gives the O\*NET 31.0 Database under CC BY 4.0, with required attribution. Every proposal reuses only the title text and the code. Rights check passed for all 323 lines.
- Base: every line has `base_commit` 1def6ef, which is the current HEAD of the local review branch. None of the 323 `record_path` files exist yet.

## Method (per line)

1. **Exact row.** The line `<code>\t<title>` must exist in Sample of Reported Titles.txt with `Shown in My Next Move = Y`, and the locator title must equal `display_name`. All 323 passed.
2. **Uniqueness, broad variants.** I indexed every title under every code from Sample of Reported Titles.txt, plus both the Job Title and Short Title columns of Job Titles.txt. For each proposed title I built forms: the whole title, the part outside the parenthetical, and the parenthetical alone. I then normalised each form with these rules:
   - lowercase, with `&` read as "and", apostrophes dropped and other punctuation treated as spaces;
   - a compact key with all spaces removed, so "Web Site" matches "Website" and "Child Care" matches "Childcare";
   - each word singularised;
   - abbreviations expanded: Tech, VP/SVP/EVP/AVP, HR, Mgr, Admin/Administrative/Administration, Asst, Dir, Coord, Supv, Sr/Jr, Exec, IT, Rep, Spec, Engr, Dept, Mktg, Mgmt, Ops, PR, QA, QC, GM, BD, CEO, CFO, COO, CIO, CTO, Lab, Ag/Agricultural, Svc, Info, Dev, Med, Telecom and others;
   - spelling variants: archaeo/archeo, centre/center, programme/program, licence/license, theatre/theater, counsellor/counselor, labour/labor, adviser/advisor and others;
   - a sorted word bag with stopwords (of, and, the, for, in, to, …) removed, which catches word-order and "X of Y" variants;
   - leading Senior, Licensed, Professional, General, Certified, Registered or Board Certified dropped, on both sides.

   Any key shared with a title under a different O\*NET-SOC code counted as a hit. A second, looser pass (stemming, plus dropping Corporate, Chief, Lead and similar words) found more near-variants, and I judged each by hand (see below).
3. **Target.** `dataset/records/occupations/<target_id>/record.json` exists and `facts.classification.value.code` equals the locator code. All 323 passed.
4. **Collisions and duplicates.** No `record_id` matches any `entity_id` or `organization_id` among the 2,365 records under `dataset/records` (including the 117 roles already there) or in `dataset/records.jsonl`. No `record_id` repeats within the batch, and no role directory already uses the name. Display names were compared, using the same variant keys, against every existing role and occupation and against the other lines of the batch.
5. **Slug and path.** `record_id` equals my own slug of the title (lowercase, hyphenated, parenthetical dropped). `record_path` equals `dataset/records/occupations/<target>/roles/<record_id>/record.json`. All 323 passed.
6. **mapping_basis.** Every line uses the template sentence with the correct code. For every line, the literal claim (that the exact title appears under no other code in either table) is true. For the 5 conflicts, the evidence summary's broader claim that no short or long form appears elsewhere fails under the variant rules.

## Hand judgments from the loose pass

- **Treated as conflicts.** Fish vs Fisheries is not on the listed rule list, but the two titles are the same job in practice, so I treated it as a reasonable variant. Securities/Security matches by the letter of the singular/plural rule.
- **Not treated as conflicts; accepted with a note in the reason.** Here the bare form appears elsewhere only after dropping a qualifier that is not on the list:
  - Corporate Security Manager and Regional Security Manager: the bare "Security Manager" is also under 33-1091.00 and 33-1099.00.
  - Corporate Trainer: "Trainer" is also under 11-9179.01 and 39-2011.00.
  - Corporate Licensed Broker: "Broker" is also under 41-3031.00 and 41-9021.00.
  - Chief Financial Officer (CFO): "Financial Officer" is under 11-3031.00.
- **False positives from the loose stemmer, dismissed:**
  - Training Director vs "Train Director" (53-4099.00)
  - Accountant vs "Accountant Assistant"
  - RA Associate vs bare "RA" acronyms elsewhere; "Regulatory Affairs Associate" itself is unique.
- **Same-code pairs accepted as distinct titles, not duplicates:**
  - Treasurer / Corporate Treasurer
  - Dean / Academic Dean
  - Agent / Theatrical Agent
  - Naturalist / Interpretive Naturalist
  - Meteorologist / Research Meteorologist

## Flags on accepted lines (stated in each reason)

- **Very generic one-word titles (8):** president, treasurer, dean, agent, recruiter, auditor, assessor, forecaster.
- **Generic titles whose only O\*NET placement may surprise a user (21).** Examples: program-officer → Transportation Planners; client-services-administrator → Logisticians; materials-technician and physical-science-technician → Geological Technicians; distribution-operations-manager → Postmasters; meteorologist-liaison → Remote Sensing Technicians. The mapping_basis already says the placement is "a documented example, not a universal assignment".
- **Words a subset of the occupation name (45).** Most are components of compound occupation names, such as accountant and auditor (Accountants and Auditors), tax-collector, biochemist and food-scientist. This matches the precedent of roles already in the dataset (Cartographer, Ergonomist, Naval Architect, Hardware Engineer). Eleven are the closest to the occupation name, differing by one dropped word. A maintainer may prefer to treat these as occupation aliases rather than roles:
  - administrative-manager
  - information-systems-manager
  - regulatory-specialist
  - labor-specialist
  - risk-specialist
  - quantitative-analyst
  - environmental-inspector
  - naturalist
  - ecologist
  - organizational-psychologist
  - social-research-assistant

  I accepted them because none equals the occupation name under the variant rules.

## Held entries: spot-check (15 of 307, `random.seed(20261218)`)

Held indices checked: 7, 17, 77, 102, 130, 137, 142, 147, 197, 198, 211, 228, 239, 248, 295. All 15 holds are justified when checked against my own reading of the source rows and dataset:

- **Same name as an existing occupation (2).** Sales Manager (11-2022.00) matches occupation sales-managers. Logistics Analyst (13-1081.02) matches logistics-analysts.
- **Multiple codes, confirmed (13):**
  - Security Manager: 33-1091.00 and 33-1099.00; it also equals occupation security-managers.
  - Clinical Trial Manager: "Clinical Trials Manager" under 11-9121.00.
  - Buyer: 13-1022.00, 13-1023.00, 41-3031.00, 43-3061.00.
  - Labor Relations Specialist: 13-1199.00; it also equals its occupation.
  - Management Consultant: 19-3032.00.
  - Security Analyst: 15-1212.00, 15-1299.05, 15-1299.06, 33-3021.06, 33-9021.00, plus "Securities Analyst" under 13-2051.00 and 13-2054.00.
  - Research Scientist (three held lines, under 19-1029.02, 19-1029.03 and 19-3032.00): over 20 codes.
  - Scientist: 16 other codes.
  - Environmental Consultant: 17-2081.00, 19-1031.00, 19-2041.00.
  - Pediatric Neuropsychologist: 19-3039.02.
  - Lab Technician (Lab Tech): many codes.

One small inaccuracy, which does not change the hold: for Lab Technician (Lab Tech), the proposer's code list leaves out 17-3029.00, 19-4043.00, 19-4099.00 and 45-2041.00, which carry "Laboratory Technician" in Job Titles.txt. The proposer's variant rules seem not to expand Lab→Laboratory, so other held reasons may also under-list codes.

## Limits

- The variant rules are mechanical. Some semantic variants outside them may remain, such as synonyms ("Planner" vs "Planning") or dropped non-listed modifiers. The loose pass and hand review reduce this risk but do not remove it.
- My review rests on the O\*NET 31.0 tables alone, as the batch claims. I did not consult My Next Move pages online; the `Shown in My Next Move` column was used instead.
