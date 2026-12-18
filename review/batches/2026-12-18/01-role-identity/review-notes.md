# Reviewer notes: 2026-12-18 batch 01, role identity

**Result:** 131 proposals → 115 accepted, 13 conflict, 3 duplicate, 0 needs_evidence, 0 rejected. Verdicts are in `verdicts.jsonl`, in the same order as `proposals.jsonl`.

Reviewed 2026-12-18 by an independent reviewer agent that did not write the proposals. No records were edited and no git state was changed.

## Source checked

- Archive: `db_31_0_text.zip` (O*NET 31.0 text database). The sha256 I computed is `6883548adf5fde64cf6f801b35d15519c9225f2732c3cab0e281c652d16b23a9`. It matches `archive_sha256` in `dataset/evidence/onet-31.0/index.json`.
- I extracted it fresh into my own reviewer directory and read `Job Titles.txt` (54,269 rows, including the Short Title column), `Sample of Reported Titles.txt` (8,189 rows) and `Occupation Data.txt` (1,016 rows) with my own code. I did not use any proposer code or output.
- Rights: `dataset/sources.json` → `onet-31` says CC BY 4.0 via USDOL/ETA, and `dataset/README.md` carries the O*NET attribution and the not-endorsed notice. Reusing the title text and codes with attribution is fine. The top-level `README.md` has no O*NET line, so attribution relies on `dataset/README.md`.
- Proposal inputs: `proposals.jsonl` sha256 `ede25f97…7e827`; `held.json` sha256 `ffa489cb…7997b`. The base commit `d19d7e8` equals the branch HEAD, and no records changed in the working tree.

## Method

For each line I checked these things:

1. **Exact source row.** The exact `code\ttitle` row is in Sample of Reported Titles. All 131 are present, all have Shown in My Next Move = Y (as the evidence summary says), and all 131 also have a matching Job Titles row.
2. **Uniqueness against other codes.** I compared each title against every other code in both tables, the Short Titles and the occupation names. The comparison covers the full title, the part before a parenthetical and the parenthetical form, with case, punctuation, spacing and hyphenation ignored and simple plurals reduced (so website = web site).
3. **Near-variant sweep.** I then ran a second sweep for:
   - word-order variants
   - one-word morphological variants (engineer/engineering, optics/optical, survey/surveyor, mine/mining)
   - a gendered vs neutral noun (draftsman/drafter)
   - O*NET's own abbreviation conventions (Tech = Technician, Cyber = Cybersecurity)
   - one-word credential or "General" qualifiers (Professional, Licensed, General)

   I marked other one-word modifiers (Technical, Systems, Solution, Corporate, Chief…) as distinct titles and noted them. I did not treat them as variants.
4. **Target occupation.** The target occupation's `facts.classification.value.code` equals the code. All 131 targets exist and match.
5. **Collisions and duplicates.** `record_id` collides with no `entity_id` or `organization_id` in the 2,249 `record.json` files. No `record_path` exists yet. Neither appears in `records.jsonl`. No title matches the name of an existing occupation or of the 2 existing roles, apart from the duplicates below.
6. **Slugs and paths.** Every slug and path follows the `occupations/<target>/roles/<slug>/record.json` pattern.
7. **Mapping basis.** All 131 use the same text. It says the title is "a documented example, not a universal assignment", so it does not overclaim. It is accurate for the 115 accepted lines and false for the 13 conflicts.

## Not accepted

**Conflict (13).** A variant of the title appears under another code:

| Record | Same or variant title under another code |
|---|---|
| analyst-programmer | Programmer Analyst, 15-1211.00 (also under 15-1251.00) |
| web-designer | Web Site Designer, 15-1254.00 |
| web-site-manager | Website Manager, 15-1254.00 (also under 15-1299.01) |
| gis-tech | GIS Technician (Geographic Information System Technician), 19-4044.00 |
| cyber-systems-engineer | Cybersecurity Systems Engineer, 15-1299.05 |
| it-specialist | General Information Technology Specialist, 15-1299.00 |
| process-controls-engineer | Process Control Engineer, 17-2041.00 |
| professional-fire-protection-engineer | Fire Protection Engineer, 17-2111.00 (also under 17-2111.02) |
| marine-engineer | Licensed Marine Engineer and Maritime Engineer, 53-5031.00 |
| draftsman | Drafter, 17-3012.00 and 17-3013.00 |
| engineer-technician | Engineering Technician under six other 17-30xx codes |
| optics-technician | Optical Technician, 29-2057.00, 29-2081.00 and 51-9083.00 |
| survey-technician | Surveyor Technician, 17-1022.01 |

Four of these conflicts are identical to a title under another code once spacing or plurals are normalised: web-site-manager, gis-tech, process-controls-engineer and analyst-programmer (same words, different order). The other nine rest on my wider variant rules: one-word qualifiers, morphological variants and O*NET's own abbreviations. A maintainer could choose to accept them with a reworded mapping_basis that names the other code. Even then, the current text "under no other occupation" should not ship for them.

**Duplicate (3):**

- `it-project-manager`: its spelled-out form is the occupation name "Information Technology Project Managers".
- `ndt-specialist`: its spelled-out form is the occupation name "Non-Destructive Testing Specialists".
- `mine-engineer`: a word-form variant of `mining-engineer` in this batch under the same code. Use it as an alias.

## Held-list spot check

I drew 15 random entries from `held.json` (seed 20261218; indices 3, 8, 38, 65, 68, 71, 73, 98, 114, 119, 147, 168, 176, 201, 217) and recomputed each one. All 15 holds are justified:

- 2 are the same name as their occupation: Biostatistician, and Business Intelligence Analyst (BI Analyst).
- 13 appear under several codes, and my code sets matched the proposer's exactly. They include Systems Analyst, Network Specialist, Webmaster, Statistical Analyst, Intelligence Analyst, Engineer, Design Engineer (three times), Product Engineer, Project Engineer, Electro-Mechanic and Research Technician.

## Things to watch

- **Hold rules applied unevenly.** The proposer held 27 titles as "same name as its occupation", including Operations Research Analyst (Ops Research Analyst) and Photonics Technician (Photonics Tech). It still proposed IT Project Manager and NDT Specialist, which match the same way. It also held Digital Forensics Examiner as a spelling variant within the batch but missed Mine Engineer and Mining Engineer.
- **Weak uniqueness check.** The proposer did not normalise spacing (website / web site) or singular and plural inside spelled-out forms (System / Systems, Control / Controls). That is how four normalised-identical conflicts got through.
- **Generic titles.** Development Engineer (17-2041.00) and Deployment Engineer (17-2072.01) are accepted because the source supports them, but they are generic. Users may read the single placement as more meaningful than it is. Hardware Engineer and Software Engineer are similar.
- **Compound occupation names.** Cartographer, Photogrammetrist, Ergonomist, Human Factors Engineer, Naval Architect and Mining Engineer are each one half of a compound occupation name. I accepted them as narrower roles. A maintainer may prefer aliases.
- **Related but distinct titles under other codes.** These are noted in the verdict reasons, not blocking:
  - Health Informatics Specialist is under 29-2072.00 (near Health Informaticist).
  - Network Analyst is under four codes (near Network Technical Analyst).
  - Webmaster is under three codes (near Corporate Webmaster).
