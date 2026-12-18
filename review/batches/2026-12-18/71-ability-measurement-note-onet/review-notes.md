# Review notes: ability measurement_note from O*NET 31.0 (2026-12-18)

## Summary

All 52 lines are **needs_evidence**. The data is correct; the wording is the problem.

Every number in every note checks out against my own copy of the pinned archive:

- the descriptor code matches the Element ID;
- 910 occupations have Importance (IM) rows and 910 have Level (LV) rows;
- every row has Domain Source "Analyst";
- the scale ranges are IM 1–5 and LV 0–7;
- the Level anchor points listed match the file.

The proposed text is exactly the template filled in with those values. Each field is still null and `not_researched`.

I am holding the batch because the sentence should be reworded before it is written into 52 records. `apply_reviewed_batch.py` cannot change a value, so the fix needs a regenerated batch, and fixing it later would take another 52-line batch. There are three problems:

1. **"trained job analysts" says more than the source.** The cited files say only Domain Source "Analyst", with N = 8 on every row. "Trained" is not in them. This is the same standard as batch 69, where remarks without a cited source were removed.
2. **The note leaves out the one fact that differs between abilities.** O*NET flags the Level rating "Not Relevant" on 7,572 of 47,320 LV rows. Per ability, the count runs from 0 (21 abilities) to 763 of 910 (Dynamic Flexibility). For 18 abilities it is at least a quarter of occupations, and for 6 it is at least half. "Rates Dynamic Flexibility for each of 910 occupations on two scales" is literally true, since a row exists for each, but it overstates how much usable Level data there is.
3. **A file name sits in the value.** "Level Scale Anchors.txt gives…" belongs in the locator, which already names the file.

A revised template, a convention line and the as_of recommendation follow. As it stands, the template is otherwise identical for all 52 abilities: all have 910 occupations, and 28 have the same anchors (2, 4, 6).

## Independence and source pin

- **Download:** I fetched `https://www.onetcenter.org/dl_files/database/db_31_0_text.zip` with curl and a generic browser User-Agent. It returned HTTP 200 with no redirect, 13,183,034 bytes. The copy is in `<scratch>/reviewer-44/b71/dl/`, and the extracted files are in `…/b71/x/`.
- **Hash:** sha256 `6883548adf5fde64cf6f801b35d15519c9225f2732c3cab0e281c652d16b23a9`.
  - The `onet-31` entry in `dataset/sources.json` has no hash field.
  - The pin lives in `dataset/evidence/onet-31.0/index.json` (`archive_sha256`), and my hash matches it and the proposals' `6883548a…23a9`.
  - The cluster copy I verified for batch 44 has the same hash.
  - You may want to add the hash to the `onet-31` registry entry.
- **What I did not open:** the coordinator's scratchpad copy.
- **What I wrote:** only `verdicts.jsonl` and this file.
- **Checks:** `<scratch>/reviewer-44/scripts/check71.py`, run with `python3 -I`. It rebuilds each expected sentence from the files and compares it with `proposed_value` exactly. Its per-record output is in `…/b71/check71.json`.

## Checks 1–6

1. **Code = Element ID.** All 52 records have `facts.descriptor.value.code` equal to the locator's Element ID. Each Element Name, in both Abilities.txt and Content Model Reference.txt, equals the record's `display_name`. The batch covers every one of the 52 ability elements in Abilities.txt; none is missing.
2. **Occupation counts.** Each element has 910 distinct O*NET-SOC codes with IM rows and 910 with LV rows, for 47,320 rows per scale.
3. **Domain Source.** All 94,640 rows in Abilities.txt say "Analyst". N (the number of raters) is 8 on every IM and LV row.
4. **Scales Reference.txt.** IM "Importance" runs from 1 to 5, and LV "Level" from 0 to 7.
5. **Level Scale Anchors.txt.** For every element, the LV anchor values equal the points in the proposal. The anchor sets vary: 2, 4, 6 for 28 abilities; 1, 4, 6 for 7; 2, 5, 6 for 5; 2, 3, 6 for 4; 2, 4, 7 for 3; and one ability each for five other sets. No element has anchors on any other scale.
6. **Field state.** `facts.measurement_note` is null, with no evidence and a null `review_status`, and `value_status` is `not_researched`, on all 52 records. This holds at `base_commit` `5da8f13` and at HEAD `47d342d`. The only commit in between adds batch 69's sources and touches no ability record. `scripts/check_proposals.py` passes all 52 lines (it checks format only).

## Check 7: is the sentence fair?

**"Trained job analysts."** The pinned data gives only Domain Source "Analyst" and N = 8. The Read Me in the archive is 512 bytes and does not define the domain sources. "Trained" may well be true of O*NET's analysts, but it comes from outside the cited source. Use the source's own word and the rater count instead.

**Level flagged Not Relevant.** This is the material issue. In the 7,572 rows where O*NET flags Level as "Not Relevant":

- the Importance rating for the same occupation is between 1.00 and 1.63;
- the Level value is between 0 and 1.12, and is 0 in 5,865 of them.

These are occupations where the ability hardly matters, and O*NET marks the Level number as not meaningful. A note telling readers how this ability is measured should say how many such occupations there are. That count is also the only per-ability fact that would make 52 notes differ by more than a name. The 55 LV rows marked "Recommend Suppress = Y" are few enough (0 to 3 per ability) to leave out.

**Repetition.** A template is acceptable for a measurement note, as long as every number in it is true for that record. Including the Not Relevant count makes each note carry real per-record information.

**Suggested template.** Every element comes from the pinned files.

> In O*NET 31.0, {name} has an Importance rating (scale 1 to 5) and a Level rating (scale 0 to 7) for each of {n} occupations. These are analyst ratings (Domain Source: Analyst), each from 8 raters. {If k > 0: For {k} of the {n} occupations, O*NET flags the Level rating as Not Relevant.} O*NET's example activities for this ability are at Level {a}, {b} and {c}.

The locator can stay as it is, with the Not Relevant count added: `…, LV rows with Not Relevant "Y": {k}`. The anchor activities themselves are already in `evidence_examples`.

**Suggested convention line** for `facts.measurement_note` on O*NET-rated descriptors (abilities, and later skills, knowledge and work styles):

> One to three plain sentences stating only what the pinned O*NET release shows for this descriptor: the scales and their ranges (Scales Reference), the number of occupations rated, the Domain Source label as written and the rater N, and how many Level ratings are flagged Not Relevant. Describe the raters or method only in the files' own words. Put file names in the locator, not the value. Name the release in the value. Set `as_of` to null and `verification.as_of` to the check date.

## Check 8: as_of

`as_of` should be null. The note describes a versioned dataset, and the value already names "O*NET 31.0", which is what dates it. This matches `evidence_examples` and `task_contexts` on these same records, which have `as_of` null and `verification.as_of` 2026-12-18.

When the batch is applied, pass `--as-of none`; otherwise the applier writes `accessed_on` into `as_of`. When a later O*NET release is loaded, the notes need regenerating, because the release name in the text goes stale.

## Appendix: per-ability values (from my own files)

| record_id | Element ID | IM / LV occupations | Level flagged Not Relevant | Recommend Suppress (LV) | LV anchors |
|---|---|---|---|---|---|
| dynamic-flexibility | 1.A.3.c.2 | 910 / 910 | 763 | 1 | 2, 5, 6 |
| night-vision | 1.A.4.a.4 | 910 / 910 | 522 | 1 | 2, 4, 6 |
| sound-localization | 1.A.4.b.3 | 910 / 910 | 496 | 3 | 2, 4, 6 |
| peripheral-vision | 1.A.4.a.5 | 910 / 910 | 493 | 0 | 2, 4, 6 |
| glare-sensitivity | 1.A.4.a.7 | 910 / 910 | 480 | 1 | 2, 5, 6 |
| speed-of-limb-movement | 1.A.2.c.3 | 910 / 910 | 467 | 2 | 2, 4, 6 |
| spatial-orientation | 1.A.1.f.1 | 910 / 910 | 415 | 1 | 2, 3, 6 |
| explosive-strength | 1.A.3.a.2 | 910 / 910 | 414 | 1 | 2, 4, 7 |
| rate-control | 1.A.2.b.4 | 910 / 910 | 329 | 3 | 1, 4, 5 |
| response-orientation | 1.A.2.b.3 | 910 / 910 | 324 | 2 | 2, 4, 7 |
| gross-body-equilibrium | 1.A.3.c.4 | 910 / 910 | 320 | 0 | 2, 4, 6 |
| gross-body-coordination | 1.A.3.c.3 | 910 / 910 | 311 | 0 | 2, 4, 6 |
| stamina | 1.A.3.b.1 | 910 / 910 | 305 | 0 | 1, 4, 6 |
| reaction-time | 1.A.2.c.1 | 910 / 910 | 293 | 5 | 2, 4, 6 |
| extent-flexibility | 1.A.3.c.1 | 910 / 910 | 272 | 1 | 2, 4, 6 |
| static-strength | 1.A.3.a.1 | 910 / 910 | 271 | 1 | 1, 4, 6 |
| dynamic-strength | 1.A.3.a.3 | 910 / 910 | 247 | 5 | 2, 5, 6 |
| multilimb-coordination | 1.A.2.b.2 | 910 / 910 | 229 | 3 | 2, 4, 6 |
| control-precision | 1.A.2.b.1 | 910 / 910 | 141 | 0 | 2, 4, 6 |
| manual-dexterity | 1.A.2.a.2 | 910 / 910 | 136 | 1 | 1, 4, 7 |
| arm-hand-steadiness | 1.A.2.a.1 | 910 / 910 | 123 | 2 | 2, 4, 6 |
| wrist-finger-speed | 1.A.2.c.2 | 910 / 910 | 89 | 10 | 2, 3, 6 |
| depth-perception | 1.A.4.a.6 | 910 / 910 | 83 | 1 | 2, 4, 6 |
| finger-dexterity | 1.A.2.a.3 | 910 / 910 | 29 | 2 | 2, 4, 6 |
| trunk-strength | 1.A.3.a.4 | 910 / 910 | 10 | 0 | 2, 4, 6 |
| mathematical-reasoning | 1.A.1.c.1 | 910 / 910 | 3 | 0 | 1, 4, 6 |
| number-facility | 1.A.1.c.2 | 910 / 910 | 3 | 0 | 1, 3, 5 |
| auditory-attention | 1.A.4.b.2 | 910 / 910 | 1 | 4 | 2, 4, 6 |
| fluency-of-ideas | 1.A.1.b.1 | 910 / 910 | 1 | 0 | 2, 4, 6 |
| hearing-sensitivity | 1.A.4.b.1 | 910 / 910 | 1 | 0 | 2, 4, 6 |
| speed-of-closure | 1.A.1.e.1 | 910 / 910 | 1 | 1 | 3, 4, 5 |
| ability-written-comprehension | 1.A.1.a.2 | 910 / 910 | 0 | 0 | 2, 4, 6 |
| category-flexibility | 1.A.1.b.7 | 910 / 910 | 0 | 0 | 2, 3, 6 |
| deductive-reasoning | 1.A.1.b.4 | 910 / 910 | 0 | 0 | 2, 5, 6 |
| far-vision | 1.A.4.a.2 | 910 / 910 | 0 | 1 | 2, 4, 7 |
| flexibility-of-closure | 1.A.1.e.2 | 910 / 910 | 0 | 0 | 2, 4, 6 |
| inductive-reasoning | 1.A.1.b.5 | 910 / 910 | 0 | 0 | 2, 4, 6 |
| information-ordering | 1.A.1.b.6 | 910 / 910 | 0 | 0 | 1, 2, 6 |
| memorization | 1.A.1.d.1 | 910 / 910 | 0 | 0 | 1, 4, 6 |
| near-vision | 1.A.4.a.1 | 910 / 910 | 0 | 0 | 2, 5, 6 |
| oral-comprehension | 1.A.1.a.1 | 910 / 910 | 0 | 0 | 2, 4, 6 |
| oral-expression | 1.A.1.a.3 | 910 / 910 | 0 | 0 | 2, 4, 6 |
| originality | 1.A.1.b.2 | 910 / 910 | 0 | 0 | 2, 4, 6 |
| perceptual-speed | 1.A.1.e.3 | 910 / 910 | 0 | 0 | 2, 4, 6 |
| problem-sensitivity | 1.A.1.b.3 | 910 / 910 | 0 | 0 | 2, 4, 6 |
| selective-attention | 1.A.1.g.1 | 910 / 910 | 0 | 0 | 2, 4, 6 |
| speech-clarity | 1.A.4.b.5 | 910 / 910 | 0 | 1 | 1, 4, 6 |
| speech-recognition | 1.A.4.b.4 | 910 / 910 | 0 | 1 | 2, 4, 6 |
| time-sharing | 1.A.1.g.2 | 910 / 910 | 0 | 0 | 2, 3, 6 |
| visual-color-discrimination | 1.A.4.a.3 | 910 / 910 | 0 | 0 | 1, 4, 6 |
| visualization | 1.A.1.f.2 | 910 / 910 | 0 | 1 | 2, 4, 6 |
| written-expression | 1.A.1.a.4 | 910 / 910 | 0 | 0 | 1, 4, 6 |
