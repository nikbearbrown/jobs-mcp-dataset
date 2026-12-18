# Ability task contexts review notes (batch 52), 2026-12-18

## Summary

I accepted all 50 lines in `proposals.jsonl`. Each proposed list is exactly the set of generalized work activities that O*NET 31.0 links to that ability, in Content Model order. Each record's code and name match the source, and the target field is still empty.

I also confirmed both holds in `held.json`. Neither ability has any row in the linkage file.

One thing for the applier to fix: 11 one-row locators say "1 rows" and give a one-item range ("4.A.3.a.1 to 4.A.3.a.1"). The count and the ID are right; only the wording is off. The corrected text is in each line's `checked_locator` and in the override list under "For the applier" below.

I judge the meaning fair for `facts.task_contexts`, with one caveat. No document in this repo defines the field, so this batch will set its meaning in practice. A maintainer should write a one-line definition when this is applied. The O*NET Work Context linkages should stay out of this field.

I am a separate reviewer and did not write these proposals. I did not read the proposer's copies of the archive or their working folder. I wrote only `verdicts.jsonl` and this note. I did not change records, sources, receipts, scripts or git state. Checks ran from 01:44 to 01:50 EST (06:44 to 06:50 UTC) on 2026-12-18.

| Lines | Accepted | Needs more evidence | Conflict | Rejected | Duplicate |
|---|---|---|---|---|---|
| 50 | 50 | 0 | 0 | 0 | 0 |

## Fetches

All fetches used a generic browser User-Agent with no contact details. Times are UTC on 2026-12-18. HTML page hashes depend on site chrome, so they record what I read rather than anything stable.

| URL | Status | Time | Bytes | sha256 |
|---|---|---|---|---|
| https://www.onetcenter.org/dl_files/database/db_31_0_text.zip | 200 | 06:45:04 to 06:45:20 | 13,183,034 | `6883548adf5fde64cf6f801b35d15519c9225f2732c3cab0e281c652d16b23a9` |
| https://www.onetcenter.org/dictionary/31.0/csv/abilities_to_work_activities.html | 200 | 06:45:59 | 40,848 | `e6f3aa40a9d17dde00dcfe97ef2403d24c114293d32be8887f255d2d98f8e897` |
| https://www.onetcenter.org/dictionary/31.0/text/abilities_to_work_activities.html | 404 | 06:45:59 | 29,655 | `b0cb3fb1d6bdaace0efa5f97ba325a24a443a8f69c6794305aff900782d5a07b` |
| https://www.onetcenter.org/dictionary/31.0/csv/abilities_to_work_context.html | 200 | 06:45:59 | 40,883 | `763d77922d8e8f54c2f824183a174e35a94d9b5b8dab5c25bb0395e1cf9de18c` |
| https://www.onetcenter.org/db_releases.html | 200 | 06:45:59 | 133,643 | `f15991e31f1d1aaf5b41781a4bd5a2d7a7a5aaaffa0472bc4b4df68a40c47fa3` |
| https://www.onetcenter.org/dictionary/31.1/csv/abilities_to_work_activities.html | 200 | 06:46:16 | 40,848 | `0ca566f9bda9e924363b1a57fb9828e3b2e524ed1d1f5b0a868a81024ff850c2` |
| https://www.onetcenter.org/license_db.html | 200 | 06:48:06 | 40,675 | `2e58b804926dfa64f53db8f53ed336d0acfda6e6dc58536270857fb93a976715` |

The archive hash equals the one in every proposal's `release_or_version` and `archive_sha256` in `dataset/evidence/onet-31.0/index.json`. The 404 is the text-format path for the dictionary page. The CSV-format page is the one I was pointed to, and it describes the same file.

## Source files

- **Archive.** The archive's `Read Me.txt` says "O*NET 31.0 Database, August 2026 Release" and CC BY 4.0. I extracted the archive into a new, empty reviewer-only folder and kept my scripts in a separate folder. I parsed the files with my own `python3 -I` code. Every entry path in the archive was safe.
- **`Abilities to Work Activities.txt`.**
  - The file has 381 data rows and 4 columns: Abilities Element ID, Abilities Element Name, Work Activities Element ID and Work Activities Element Name. Lines end in CRLF and there is no BOM.
  - No value has leading, trailing or doubled spaces, and no ability and activity pair appears twice.
  - Every ID and name agrees with `Content Model Reference.txt`.
  - 50 distinct abilities appear. Every Work Activities ID is a five-part generalized work activity (GWA) under 4.A, and each of the 41 GWAs is linked at least once.
  - The archive entry is dated 2021-11-03.
  - The 31.0 dictionary gives the same 381 rows. Its file history has one entry, "24.2, File added", and no later change.
- **`Content Model Reference.txt`.** 3,006 data rows, with 52 ability elements under 1.A and 41 GWAs under 4.A.
- **`Abilities to Work Context.txt`.** 139 rows covering 33 abilities. I read it only for check 4.

## Checks

I checked every line by script. Then I compared four lines by eye against raw `grep` output from the linkage file: Written Comprehension (21 rows), Arm-Hand Steadiness (5), Dynamic Strength (1) and Sound Localization (1).

1. **Format.** `scripts/check_proposals.py` passes all 50 lines. Each line has family `ability`, field `facts.task_contexts`, kind `field_value`, and the pinned 31.0 text archive as its source URL. That URL matches exactly one registry entry, `onet-31`.
2. **Baseline.**
   - Every proposal names `base_commit` `9f6cc3c`.
   - The branch moved three commits during my review, to `55fe52a`: `b540bc0` (NECHE accreditation), `39d4280` (Form D headquarters areas) and `55fe52a` (O*NET alternate-title aliases). None of them changes an ability record.
   - All 52 ability record files are identical at `9f6cc3c`, at `55fe52a` and in the working tree.
3. **Identity.**
   - In each record, `entity_id` equals `record_id` and `record_type` is `ability`.
   - The descriptor has vocabulary `O*NET` and category `ability`.
   - The descriptor code is a 1.A element and equals the locator's Abilities Element ID.
   - `display_name` equals the Abilities Element Name in the linkage file and the name in `Content Model Reference.txt`.
   - No record ID or code appears twice.
4. **Value.**
   - Each proposed list equals, by string equality, the Work Activities Element Names of every row for that code. Nothing is missing, extra, duplicated or misspelt.
   - Each name also equals the name for its ID in `Content Model Reference.txt`.
   - The lists range from 1 to 31 items, and together they cover all 381 rows.
5. **Order.** For every ability, three orders agree:
   - the file's row order
   - the order of the IDs in `Content Model Reference.txt`
   - numeric outline order of the IDs

   So "Content Model order" has only one meaning here, and every list follows it.
6. **Locator.**
   - In all 50 locators the row count and the first and last linked IDs are right.
   - 39 multi-row locators match my expected text exactly. In those, "IDs A to B" means the first and last linked IDs. It is not a contiguous range: for example, Written Comprehension links 21 of the 41 GWAs between 4.A.1.a.1 and 4.A.4.c.3. The row count makes this clear, so I asked for no change.
   - 11 one-row locators say "1 rows" and repeat the ID as a range (see "For the applier").
7. **Current state.** In every target record:
   - `facts.task_contexts.value` is `[]`, `evidence` is `[]` and `review_status` is null.
   - `value_status["facts.task_contexts"]` is `not_researched`, which matches each proposal's `current_value` and `current_status`.

   Nothing would be overwritten.
8. **Coverage.** The 50 proposals plus 2 holds account for all 52 ability records. Every ability in the linkage file has a record, and no record is both proposed and held.

## Holds

Both holds are correct:

| Record | Code | Name in source | Rows by ID | Rows by name | Raw text matches |
|---|---|---|---|---|---|
| `dynamic-flexibility` | 1.A.3.c.2 | Dynamic Flexibility | 0 | 0 | 0 |
| `speed-of-limb-movement` | 1.A.2.c.3 | Speed of Limb Movement | 0 | 0 | 0 |

These are the only two of the 52 ability elements in `Content Model Reference.txt` with no linkage row. Both records' codes and names match the Content Model. Both fields are still `[]` with status `not_researched`, and neither record differs from base. Leaving them `not_researched` is right, because no linkage row does not mean the ability has no task context.

For the maintainer: Speed of Limb Movement has one Work Context link, 4.C.1.d.3 "Dealing with Violent or Physically Aggressive People". Dynamic Flexibility has no link in either file.

## Field meaning

The O*NET 31.0 data dictionary entry for this file gives its purpose as follows. The quote is from the Abilities to Work Activities page of the O*NET 31.0 Data Dictionary by USDOL/ETA, which is licensed under CC BY 4.0:

> "This file contains linkages between abilities and relevant work activities. Occupation-specific ratings for the listed elements may be found in Abilities and Work Activities. Linkages were developed by a panel of experienced industrial/organizational psychologists, and are used in the development of analyst occupational abilities ratings."

**Judgment: fair and not misleading.** These links are expert judgments about which generalized work activities an ability is relevant to. "Generalized work activities linked to the ability by O*NET's analyst panel" is a fair description of that. It fits an ability's `task_contexts`, meaning the kinds of work in which the ability is exercised. It is also a list of element names only, so it adds no rating or occupation claim to the ability record.

Readers should still be told four things. None of them is a reason to hold a line:

- **Not occupation-specific.** The list is not a rating and does not say that every occupation doing an activity needs the ability.
- **Not exhaustive.** The panel recorded relevance; it did not try to list every activity in which an ability matters. 11 abilities have a single link. For example, Sound Localization, Spatial Orientation, Night Vision and Peripheral Vision link only to "Operating Vehicles, Mechanized Devices, or Equipment", and Wrist-Finger Speed links only to "Documenting/Recording Information". A reader could take a short list as the only place the ability matters. That is the source's view, copied faithfully, but it needs a definition beside it.
- **Not O*NET tasks.** In O*NET, "tasks" are occupation-specific Task Statements. GWAs are 41 generic activity categories. The field name says "task", but the value is work-activity categories.
- **The O*NET use.** O*NET uses these links to help analysts rate abilities for occupations.

**Docs in this repo.** No document defines `facts.task_contexts` or any other ability `facts.*` field:

- `README.md`, `CONTRIBUTING.md`, `review/PASSES.md`, `dataset/README.md`, `dataset/suggesting-sources.md`, `proposals/README.md` and `prompts/` do not mention it.
- `review/PASSES.md` step 3 says only to use the pinned O*NET release and to handle skills, knowledge and abilities separately.
- The field appears only in `dataset/record.schema.json`, `schemas/review-record-v0.2.schema.json` and the two ability templates. Those give its type, an array of non-empty strings, and no description.
- Other families' `facts.*` fields are not defined in those documents either. The batch 11 to 13 `evidence_examples` meaning was set by reviewer notes (`anchors-review-notes.md`), not by a written convention.
- The pinned private review schema (`jobs-mcp-review` at `de1fea4`) does not define it either. Its `docs/field-inventory.md` lists only `facts.descriptor` for abilities.

So this batch would set the field's meaning in practice. I recommend a maintainer add a definition along these lines when this is applied, for example in `dataset/README.md` or as a schema description:

> `task_contexts`: names of O*NET generalized work activities (4.A) linked to the ability by O*NET's analyst panel (`Abilities to Work Activities`). It is not occupation-specific, not a rating, and not exhaustive. It excludes Work Context links.

A batch could also fill `facts.measurement_note` with the same caveat.

**Work Context: keep it out of this field.** I recommend leaving the `Abilities to Work Context.txt` links out, for four reasons:

1. **Different domain.** Work Context elements (4.C) are working conditions, not activities. Examples: "Spend Time Standing", "Exposed to High Places", "Consequence of Error", "Telephone Conversations". Mixing them into one unlabelled string list would blur two Content Model domains.
2. **Different file and history.** The Work Context file's last content update was 29.2. The activities file is unchanged since 24.2. One field would then need evidence from two files with different histories.
3. **Different coverage and depth.** The Work Context file covers 33 of 52 abilities and 36 distinct elements. Its element IDs sit at different outline depths, for example 4.C.1.a.4 "Contact With Others" and 4.C.1.a.2.c "Public Speaking". All 41 GWAs share one depth. 19 abilities have no Work Context link at all.
4. **The name invites confusion.** Because the field is called `task_contexts`, a reader may expect Work Context content. The definition should say that Work Context links are excluded.

If Work Context links are wanted, put them in a separate, clearly named field or a labelled separate batch.

## O*NET 31.1

`db_releases.html` names 31.1, December 2026, as the current production release. The 31.1 dictionary entry for this file still gives 381 rows, the same purpose text, and a file history of only "24.2, File added". This suggests 31.1 did not change the file. I did not download the 31.1 archive or compare bytes. This batch stays pinned to 31.0.

For a future migration: the 31.1 release lists Excel, CSV and JSON tabular formats but no Text format, while 31.0 lists Text. The registered `onet-31` source is the Text archive.

## Rights

- The archive's `Read Me.txt` licenses the 31.0 database under CC BY 4.0.
- `license_db.html`, now titled for 31.1, applies CC BY 4.0 to the downloadable database files on the database and archive pages. Its exceptions cover the Career Exploration Tools and other website content. It also says earlier versions may be used under this license.
- The `onet-31` entry in `dataset/sources.json` records CC BY 4.0 with attribution, and `dataset/README.md` carries the O*NET attribution, modification and trademark lines.
- The values are element names only.

## For the applier

1. **Pass a locator override** (`--locator-override`) for these 11 records, so that each record's evidence matches the verdict's `checked_locator`:

   ```json
   {
    "dynamic-strength": "Abilities to Work Activities.txt: Abilities Element ID 1.A.3.a.3 (Dynamic Strength), 1 row, Work Activities Element ID 4.A.3.a.1",
    "glare-sensitivity": "Abilities to Work Activities.txt: Abilities Element ID 1.A.4.a.7 (Glare Sensitivity), 1 row, Work Activities Element ID 4.A.3.a.4",
    "gross-body-coordination": "Abilities to Work Activities.txt: Abilities Element ID 1.A.3.c.3 (Gross Body Coordination), 1 row, Work Activities Element ID 4.A.3.a.1",
    "gross-body-equilibrium": "Abilities to Work Activities.txt: Abilities Element ID 1.A.3.c.4 (Gross Body Equilibrium), 1 row, Work Activities Element ID 4.A.3.a.1",
    "night-vision": "Abilities to Work Activities.txt: Abilities Element ID 1.A.4.a.4 (Night Vision), 1 row, Work Activities Element ID 4.A.3.a.4",
    "peripheral-vision": "Abilities to Work Activities.txt: Abilities Element ID 1.A.4.a.5 (Peripheral Vision), 1 row, Work Activities Element ID 4.A.3.a.4",
    "response-orientation": "Abilities to Work Activities.txt: Abilities Element ID 1.A.2.b.3 (Response Orientation), 1 row, Work Activities Element ID 4.A.3.a.4",
    "sound-localization": "Abilities to Work Activities.txt: Abilities Element ID 1.A.4.b.3 (Sound Localization), 1 row, Work Activities Element ID 4.A.3.a.4",
    "spatial-orientation": "Abilities to Work Activities.txt: Abilities Element ID 1.A.1.f.1 (Spatial Orientation), 1 row, Work Activities Element ID 4.A.3.a.4",
    "stamina": "Abilities to Work Activities.txt: Abilities Element ID 1.A.3.b.1 (Stamina), 1 row, Work Activities Element ID 4.A.3.a.1",
    "wrist-finger-speed": "Abilities to Work Activities.txt: Abilities Element ID 1.A.2.c.2 (Wrist-Finger Speed), 1 row, Work Activities Element ID 4.A.3.b.6"
   }
   ```

   For the other 39 lines, `checked_locator` equals the proposal locator.
2. **Source.** Use source ID `onet-31`. Keep the exact strings and their order.
3. **Recheck the baseline when applying.** The branch has moved since `9f6cc3c`, and `apply_reviewed_batch.py` does not compare baselines. Confirm that each target is still `[]` and `not_researched` before writing.
4. **Leave the two held records** `not_researched`.
5. **Add a definition** of `task_contexts`, as suggested under "Field meaning", in the same change or soon after. This is a recommendation, not a condition of acceptance.
