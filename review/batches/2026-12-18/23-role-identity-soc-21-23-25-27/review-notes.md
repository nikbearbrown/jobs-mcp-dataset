# Review notes: batch 23, role identity for SOC major groups 21, 23, 25 and 27

**Summary.** Of the 213 proposed role records, I accepted 201, marked 9 as conflict and 3 as duplicate. All 213 source rows exist exactly as cited, with Shown in My Next Move = Y. Every target occupation exists and has the cited code. No id or path collides with an existing record. The 12 lines I did not accept fall into three groups:
- **Same job under another code (7).** The no-other-code claim fails because the same job is listed under another O\*NET-SOC code in a form the proposer's variant rules missed. The forms are a qualifier ("County", "School"), a stem or agent-noun form ("Program" for "Programming", "Educator" for "Education Teacher", "Interventionist"), or a dropped filler word ("Resource Program Teacher" for "Resource Teacher").
- **Misleading meaning (2).** news-editor and requirements-analyst have a single O\*NET placement that would mislead most job seekers.
- **Duplicates (3).** kinder-teacher is the occupation itself, and two lines are same-code near-duplicates of other lines.

66 accepted lines carry a flag in their reason, listed at the end. HEAD moved from 7427480 to 0e88b6d during the review. The four new commits touch no role path or target code, so the base is stale but the accepted lines still apply cleanly (see Source check). Reviewed 2026-12-18 by an independent reviewer who did not write the proposals. I changed no record, source, receipt, script, git state or branch. The only files I wrote here are `verdicts.jsonl` and this note.

## Result

| Verdict | Count |
|---|---|
| accepted | 201 |
| conflict | 9 |
| duplicate | 3 |
| needs_evidence | 0 |
| rejected | 0 |
| **total** | **213** |

`verdicts.jsonl` has one line per proposal line, in the same order.

### Not accepted

| Line | record_id | Verdict | Other codes | Why |
|---|---|---|---|---|
| 105 | early-childhood-special-education-teacher | conflict | 25-2056.00 | "Early Childhood Special Educator" (Educator = Education Teacher) is in Job Titles.txt under 25-2056.00 as well as 25-2051.00. |
| 106 | early-intervention-teacher | conflict | 21-1021.00, 25-2055.00, 25-2056.00 | Stem-form variant "Early Interventionist" is under 21-1021.00, 25-2055.00 and 25-2056.00. "Early Intervention Specialist" is also under 21-1021.00. |
| 107 | resource-program-teacher | conflict | 25-2021.00, 25-2051.00, 25-2055.00, 25-2057.00, 25-2058.00 | "Resource Teacher" (no filler "Program") is under 25-2021.00 and 25-2058.00. The SPED/Special Education Resource Teacher forms, which the proposer held, cover the other levels, and "RSP Specialist (Resource Specialist Program Specialist)" is under 25-2058.00. The title implies no school level. |
| 109 | adapted-physical-educator | conflict | 25-2055.00, 25-2056.00 | "Adapted Physical Education Teacher" and "APE Teacher" are under 25-2055.00 and 25-2056.00; the proposer held APE Teacher for this reason. The title is also nearly the occupation's own name. |
| 122 | library-media-specialist | conflict | 25-4031.00 | "School Library Media Specialist" is under both 25-4022.00 and 25-4031.00 (Library Technicians), and "Elementary Library Media Specialist" is under 25-4031.00. Library media specialists work in schools, so "School" does not change the job. |
| 127 | extension-agent | conflict | 19-4012.00 | "County Extension Agent" is under both 25-9021.00 and 19-4012.00 (Agricultural Technicians). "County" names the employer level, like the listed "Corporate". |
| 159 | programming-director | conflict | 11-1021.00, 21-2021.00 | Stem-form variant "Program Director" is under 11-1021.00 and 21-2021.00, and the proposer held "Program Director (PD)" for these codes. The title is also generic. |
| 196 | requirements-analyst | conflict | – | Meaning. The only placement is Technical Writers, but requirements-analyst work is business or systems analysis. O\*NET lists Software Requirements Engineer under 15-1252.00 and 15-1253.00, Systems Requirements Planner under 15-1299.08, and Business Analyst under 13-1111.00 and 15-2051.01. |
| 212 | news-editor | conflict | – | Meaning. The only placement is Film and Video Editors, but the usual news-editor job edits and assigns copy. O\*NET files that work under 27-3041.00 Editors (Newspaper Copy Editor, Features Editor, Sports Editor) and 43-9081.00 (News Copy Editor). |
| 104 | kinder-teacher | duplicate | – | "Kinder" is a clipped "Kindergarten", so the title is the target occupation itself (Kindergarten Teachers, Except Special Education). It belongs as an alias. The proposer held "Elementary School Teacher" and "MS SPED Teacher" on the same ground. |
| 202 | official-court-reporter | duplicate | – | Line 201 court-reporter (same code) plus the status qualifier "Official", which works like Licensed or Board Certified. Keep court-reporter. |
| 81 | social-work-associate-professor | duplicate | – | Line 82 social-work-professor (same code) plus the rank qualifier "Associate", which works like Senior. Keep social-work-professor. |

## Source check

- Archive: I copied it with scp, read-only, from `<research-cluster>/onet/31.0/db_31_0_text.zip` to `<scratch>/reviewer-23/archive/db_31_0_text.zip`. Nothing was written on the cluster and no job was submitted.
- The sha256 I computed is `6883548adf5fde64cf6f801b35d15519c9225f2732c3cab0e281c652d16b23a9`. It matches `archive_sha256` in `dataset/evidence/onet-31.0/index.json` and the hash quoted in every proposal's `release_or_version`.
- I extracted the archive to `<scratch>/reviewer-23/onet/db_31_0_text/`:
  - `Sample of Reported Titles.txt`: 8,189 rows
  - `Job Titles.txt`: 54,269 rows (Job Title and Short Title columns both used)
  - `Occupation Data.txt`: 1,016 rows
- My code is in `<scratch>/reviewer-23/scripts/`: `norm.py`, `review.py`, `contain.py`, `ds_contain.py`, `syn.py`, `agent_scan.py`, `q.py`, `held_check.py` and `verdicts.py`, all run with `python3 -I`. I did not read the proposer's `scratchpad/work/` folder or any other reviewer's folder.
- **Rights.** `dataset/sources.json` → `onet-31` records the O\*NET 31.0 Database (USDOL/ETA) under CC BY 4.0, with required attribution and a pointer to the license exceptions. Every proposal reuses only the reported title text and the O\*NET-SOC code, with `reuse_basis` "CC BY 4.0 with O\*NET attribution; title text and code only". The rights check passed for all 213 lines.
- **Base.** All 213 lines have `base_commit` 7427480a44f723471dccfdcd2ea9bf05d3298b94. That was HEAD of `overnight/2026-12-18-dataset-batches` when the review began.
  - **HEAD moved during the review.** It is now 0e88b6dc38a84b418cd99a50af0d040f915f2f20, after four commits: 4e1049a (BLS work experience), cab77a1 (SEC jurisdiction), d2781c1 (lab hosts) and 0e88b6d (MIT courses).
  - **What I re-ran against the new HEAD.** None of the commits touches a `roles/` path, and no target occupation code changed. The id count is now 2,676 (4 new course ids); none collides with a proposed id. None of the 213 `record_path` files or their directories exist.
  - **Effect.** The only change is that `base_commit` is no longer HEAD. The accepted lines still apply cleanly, but an applier should record the new base.

## Method (per line)

1. **Exact row.** The locator must be `<code> | <title>`, and `<code>\t<title>` must exist in Sample of Reported Titles.txt with Shown in My Next Move = Y. `display_name` must equal the locator title. All 213 passed; each row occurs once, with Y.
2. **Target.** `dataset/records/occupations/<target_id>/record.json` must exist with `facts.classification.value.code` equal to the locator code. The proposal must carry exactly one `role_of` relation and `new_record: true`. All 213 passed.
3. **Other codes.** I indexed every title under every code: Reported Job Title, plus Job Title and Short Title from Job Titles.txt, plus occupation titles. For each title I built forms: the whole title, the part outside the parentheses, and each parenthetical. I normalised each form as follows:
   - lowercase; "&" read as "and"; apostrophes dropped
   - abbreviations expanded: Lab, Tech, SpEd, HS, PE, HPE, GED, Prof, Mgr, Dir, Admin, DJ, Math, Ed, TV, MLB, ECSE and others
   - spelling variants unified: Adviser/Advisor, Theatre/Theater, Counsellor/Counselor, Archeo/Archaeo
   - stem pairs unified: Fish/Fisheries, Forest/Forestry
   - plurals singularised

   From these I built three keys: the word string, a compact key with spaces removed, and a sorted word bag without and/of/the and similar words. Each was also computed with leading Senior, Chief, Corporate, Board Certified, Licensed, Certified, Registered, Professional, General, Lead, Head or Principal dropped. Bare acronym forms (PO, VM, LTA, GTA) were matched only against acronym forms. This strict pass found no hit under another code for any line. That is consistent with the proposer having held those lines.

   I then ran four looser scans and judged every hit by hand:
   - a crude stemmer that also handles -ing/-er and doubled consonants, so Programming = Program
   - one-word containment in both directions
   - head-noun synonym swaps (Professor/Instructor/Teacher, Counselor/Therapist, Aide/Assistant)
   - an agent-noun scan (Educator ↔ Education Teacher, Interventionist ↔ Intervention Teacher)

   These scans produced the seven variant conflicts.
4. **Identity and collisions.** No `record_id` equals any of the 2,672 ids under `dataset/records` at the start (2,676 at the new HEAD; 424 of them roles) or any id in `dataset/records.jsonl`, and none matches a role directory name. Display names were compared, using the same keys and a one-word containment scan, against every existing role and occupation (including each occupation name before its first comma) and against the other 212 lines. Within the batch, the only same-code pairs differing by a listed-type qualifier are the two duplicates above.
5. **Slug and path.** `record_id` equals my slug of the base title: the parenthetical is dropped, the title is lowercased, and each run of non-alphanumerics becomes a hyphen, so "Children's" becomes `children-s` and "Women's" becomes `women-s`. `record_path` equals `dataset/records/occupations/<target>/roles/<record_id>/record.json`. All 213 passed.
6. **mapping_basis.** Every line uses the house template sentence with the correct code. Its literal claim is that the exact title appears under no other code in either table, and that is true for all 213 lines. The broader claim in `evidence_summary`, that no short or long form appears elsewhere, fails for the seven variant conflicts.

## Hand-judgment rules I applied

- **Qualifiers.** I treated as variants: the listed rank, status and scope qualifiers, and close analogs. The analogs were "Official" (status), "Associate" in an academic rank, and "County" (employer level, like "Corporate"). I also treated "School" as a variant in "School Library Media Specialist", where it is redundant because the job is school-only. I treated domain qualifiers as distinct titles. Examples: Hospice, Juvenile, Museum, Community, Medical, Television, Administrative in "Administrative Hearings Officer", and Substitute in "Substitute Librarian".
- **Agent-noun paraphrases.** I treated these as stem-form variants only where both titles name the same job: Adapted Physical Educator = APE Teacher, Early Childhood Special Educator = ECSE Teacher, and Early Interventionist = Early Intervention Teacher. I did not treat Health Educator (21-1091.00) and "Health Education Teacher" (25-1071.00, postsecondary classroom teaching) as the same job. Health Educator is accepted with a flag.
- **Synonyms are not variants.** Examples: Instructor/Teacher, Scenic/Set, Aide/Assistant, High School/Secondary School. They appear as flags only.
- **The occupation itself.** I marked a line as the occupation itself only where the occupation name, or its head before a comma, matches under the variant classes. That applied to kinder-teacher only. Near-occupation names that differ by a synonym, or that are one component of a compound name ("Paralegal" in "Paralegals and Legal Assistants"), are accepted with a flag. This follows the precedent of batch 20 and of roles already applied, such as accountant, organizational-psychologist and quantitative-analyst.
- **Meaning conflicts** are limited to the two lines whose single O\*NET placement contradicts the dominant job-market meaning. Lines with mixed meaning are flagged instead: narrative-writer, judicial-assistant, golf-professional, academic-guidance-specialist.

## Held entries: spot-check (16 of 275, `random.seed(2026121823)`)

Indices checked: 14, 20, 26, 39, 40, 62, 107, 177, 190, 194, 203, 206, 237, 249, 252, 258. I recomputed each against my own index. All rows exist with My Next Move = Y. 15 of the 16 holds are justified, and one is overly cautious:

- **Multiple codes, confirmed (12).**
  - Medical Social Worker: "LMSW (Licensed Medical Social Worker)", with "Licensed" dropped, under 21-1021.00.
  - Clinical Instructor: 25-1071.00, 25-1072.00 and 25-1194.00.
  - Legal Clerk: 23-1012.00.
  - Associate Professor: 34 postsecondary codes.
  - English Instructor: 25-2031.00 and 25-3011.00.
  - Tutor: 25-3099.00.
  - Paraprofessional (Para): 25-9042.00.
  - Research Assistant (RA): 15-2031.00, 17-3029.00, 19-4021.00, 19-4061.00, 19-4099.00 and 43-9111.00.
  - Artist: 27-1012.00, 27-1013.00, 27-1024.00 and 51-9071.00.
  - Conductor: 53-4031.00.
  - Public Information Officer: 21-1091.00.
  - Author: 27-3043.05.
  - Novelist: 27-3043.00.
- **Same name as the occupation, confirmed (2).** Judge (Judges, …) and Fine Artist (Fine Artists, …).
- **Not justified on its stated reason (1).** Pastor (21-2011.00) was held as a "generic one-word title … a role link could mislead". Pastor → Clergy is a plain, accurate link, and the exact title appears under no other code. "Youth Pastor" is under 21-2021.00, but that is a domain-qualified title. This hold is conservative, not required. It is a candidate for a later batch.
- **Minor inaccuracy that does not change the hold.** For Research Assistant (RA), the proposer's code list also includes 17-1011.00, 29-2053.00, 31-1121.00 and 31-2022.00. Those match only the bare acronym "RA" in unrelated titles: Registered Architect, Residential Aide, Residential Assistant, Restorative Aide. The proposer's acronym matching is over-inclusive, so other held reasons may over-list codes too.
- **Observation, not a fault in the sample.** The proposer's "same name as its occupation" rule compares only the head before the first comma. So "Judge" and "Arbitrator" were held while other one-component titles were proposed: "Magistrate", "Paralegal", "Interpreter", "Translator", "Musician". I accepted those with a near-occupation flag, following precedent. A maintainer may want one consistent rule.

## Accepted lines carrying flags (66)

The text of each flag is in that line's `reason`.

- **Near the occupation itself, or one component of a compound occupation name (37).** A maintainer may prefer an occupation alias for some of these:
  - Counseling and social work: 1 sa-counselor, 3 career-counselor, 4 guidance-counselor, 6 family-therapist, 7 marriage-and-family-counselor, 11 school-social-worker, 13 health-educator, 17 probation-officer, 20 community-health-outreach-worker, 26 religious-education-director
  - Legal: 31 hearings-officer, 35 magistrate, 37 legal-assistant, 38 paralegal, 40 title-abstractor, 42 title-searcher
  - Education, archives and libraries: 72 nursing-instructor, 108 hs-sped-teacher, 110 ape-consultant, 115 state-archivist, 117 museum-curator, 121 librarian, 135 sped-aide
  - Arts, design, sports and media: 139 sculptor, 140 animator, 141 industrial-designer, 147 florist, 153 exhibit-designer, 155 set-designer, 173 sports-official, 181 music-composer, 182 music-director, 183 musician, 200 translator, 201 court-reporter, 211 film-editor, 213 video-editor
- **Very generic (5).** 22 community-navigator, 113 academic-coach, 118 conservator, 172 referee, 197 interpreter (also a component).
- **Surprising or partial placement, or a bare form under another code via a non-listed qualifier (20):**
  - 8 vocational-placement-specialist, 21 community-health-promoter, 23 community-nutrition-educator
  - 27 attorney-general, 28 judicial-assistant, 32 alternative-dispute-resolution-coordinator, 41 title-officer
  - 99 physical-education-professor, 114 academic-guidance-specialist, 128 extension-educator, 130 curriculum-and-instruction-director, 132 instructional-designer, 134 instructional-assistant
  - 145 floral-clerk, 160 casting-agent, 164 golf-professional, 191 newspaper-copy-editor, 195 narrative-writer, 207 sound-engineer, 210 television-news-photographer
- **Same-code near-synonym pairs, both kept (4).** 29 administrative-hearings-officer (with 31), 39 paralegal-specialist (with 38), 152 visual-merchandising-specialist (with 151), 154 scenic-designer (with 155).

## Other observations

- **The proposer's `ambiguity` notes are sometimes wrong.** These notes do not enter records, but they should not be copied anywhere.
  - "shares no word with the occupation title" is stated for basketball-coach, football-coach and track-and-field-coach (Coach vs Coaches), for agriculture-professor and biology-professor (stem forms), and for ape-consultant and sped-aide, whose long forms share "Adapted Physical Education" and "Special Education".
- **Postsecondary titles.** 58 lines (25-1xxx codes) are "<Subject> Professor/Instructor" titles under "<Subject> Teachers, Postsecondary". Each is a plain-language name of its occupation; I did not flag them one by one. O\*NET lists the same subjects as "Teacher" or "Instructor" titles under secondary and adult codes. Examples are English Instructor (held), Math Instructor and Art Instructor. The exact titles proposed here appear only under postsecondary codes, so they pass. Still, "Instructor" titles are less level-specific than "Professor".

## Limits

- The variant rules are mechanical, and the qualifier and agent-noun judgments above are mine. The looser scans and hand review reduce the risk of missed variants but do not remove it.
- This review rests on the O\*NET 31.0 tables alone, as the batch claims. I did not consult My Next Move or O\*NET OnLine pages; the Shown in My Next Move column was used instead. My meaning judgments for news-editor, requirements-analyst and the flagged lines are about everyday job-market usage. A maintainer may override them.
