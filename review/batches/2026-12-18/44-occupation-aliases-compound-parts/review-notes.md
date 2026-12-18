# Review notes: batch 44, occupation aliases from compound-name parts

**Summary.** The batch has 179 lines carrying 204 aliases. I accepted 157 lines (177 aliases), marked 16 as conflict and 6 as duplicate.

- **Structural checks passed for every line.** Every `<code> | <title>` row is in Job Titles.txt under the record's own code. Every target has `aliases: []` and `value_status.aliases` = `not_researched`, as the lines state. Every item is `{name, kind: "alternate_title"}`.
- **22 aliases should not be applied:**
  - 7 would mislead on meaning alone: Development Specialist, Space Scientist, Mobility Specialist, Electronic Equipment Installer, Tuner, Bender and Mate.
  - 5 are listed under another O\*NET-SOC code in a form the batch's own rule covers (spacing or a parenthetical): Middle School Teacher, Teaching Assistant (TA), Hairstylist, Pipefitter and Stone Cutter.
  - 4 have a listing under another code, or another occupation's name, that also gives them a misleading sense: Marine Engineer, Education Teacher, Farmworker and Bus Driver.
  - 6 duplicate an existing role under the same occupation. Five of those roles were added after the base commit.
- **Five non-accepted lines also carry a fine alias** that can be split out: Anthropologist, Nutritionist, Low Vision Therapist, Hairdresser and Plumber.
- **Roles versus aliases.** 86 of the 177 accepted aliases are role-shaped. Each names one of the separate jobs joined in a compound title, not the whole occupation. They are accepted with a flag; my view on aliases versus roles is below.

Reviewed 2026-12-18 by an independent reviewer who did not write the proposals. I changed no record, source, receipt, script, git state or branch, opened no issue and pushed nothing. The only files I wrote here are `verdicts.jsonl` and this note.

## Result

| Verdict | Lines | Aliases at issue |
|---|---|---|
| accepted | 157 | 0 (177 aliases fine) |
| conflict | 16 | 16 (plus 3 fine aliases in the same lines) |
| duplicate | 6 | 6 (plus 2 fine aliases in the same lines) |
| needs_evidence | 0 | – |
| rejected | 0 | – |
| **total** | **179** | **22 of 204** |

`verdicts.jsonl` has one line per proposal line, in the same order. Its keys are `record_id`, `record_path`, `verdict`, `reason`, `checked_locator` and `misleading_aliases`.

`misleading_aliases` lists every alias in the line that should **not** be applied, for whatever reason: misleading, under another code, or a duplicate of a role. For a non-accepted line, any alias not in that list is fine. Its `reason` ends with "Fine to apply from this line: …", so the applier can split the line.

### Not accepted

| # | record_id | Verdict | Alias at issue | Why | Fine in the same line |
|---|---|---|---|---|---|
| 6 | training-and-development-specialists | conflict | Development Specialist | Misleading. Splitting "Training and Development" changes the meaning: the bare title mostly means fundraising, business or economic development. O\*NET lists "\<X\> Development Specialist" under 20 other codes. | – |
| 11 | marine-engineers-and-naval-architects | conflict | Marine Engineer | Under another code: "Licensed Marine Engineer" and "Operating Marine Engineer" are under 53-5031.00 (Ship Engineers). The title is ambiguous between design and shipboard engineering; batch 01 conflicted the role on the same evidence. | – |
| 28 | atmospheric-and-space-scientists | conflict | Space Scientist | Misleading. The occupation is meteorology (description; roles Meteorologist, Research Meteorologist). Split off, "Space Scientist" reads as astronomy or space physics. This is a meaning judgement. | – |
| 42 | education-teachers-postsecondary | conflict | Education Teacher | "General Education Teacher" is under 25-2021.00 and 25-3011.00. The bare phrase is the tail of many K-12 titles, and with "Postsecondary" dropped it would not lead to teacher-education faculty. | – |
| 46 | middle-school-teachers-except-special-and-career-technical-education | conflict | Middle School Teacher | Under another code: "MS Teacher (Middle School Teacher)" is under 25-2057.00. A parenthetical form, so the batch's own rule fails. The meaning would otherwise be natural. | – |
| 48 | teaching-assistants-postsecondary | conflict | Teaching Assistant (TA) | Under another code: "TA (Teaching Assistant)" is under 25-9042.00 and 25-9043.00 (JT and SR), and "Teaching Assistants" heads three other occupation names. Batch 23 held it for this reason. | – |
| 61 | low-vision-therapists-orientation-and-mobility-specialists-and-vision-rehabilitation-therapists | conflict | Mobility Specialist | Misleading. The split drops "Orientation". The bare title is HR global mobility or hospital patient mobility; O\*NET's own list for this code includes "Global Mobility Specialist". The COMS role already exists. | Low Vision Therapist |
| 92 | hairdressers-hairstylists-and-cosmetologists | conflict | Hairstylist | Under another code: "Hair Stylist" (a spacing variant) is under 39-5011.00 Barbers (JT and SR). | Hairdresser |
| 115 | farmworkers-and-laborers-crop-nursery-and-greenhouse | conflict | Farmworker | "Farmworkers" heads 45-2093.00 (Farm, Ranch, and Aquacultural Animals), where Livestock, Dairy and Poultry Farmworker are listed. The bare title covers both occupations. | – |
| 122 | plumbers-pipefitters-and-steamfitters | conflict | Pipefitter | Under another code: "Pipe Fitter" (a spacing variant) is under 47-2151.00 Pipelayers. Batch 40 held the role for this reason. | Plumber |
| 134 | electronic-equipment-installers-and-repairers-motor-vehicles | conflict | Electronic Equipment Installer | Misleading. With "Motor Vehicles" dropped it reads as any electronics installer (49-2093.00, 49-2097.00, 49-2098.00, 49-2022.00). | – |
| 142 | musical-instrument-repairers-and-tuners | conflict | Tuner | Misleading, generic one-word title (a device; car tuning; "Wheel Tuner" is under 49-3023.00). The occupation's own titles qualify it (Piano, Organ Tuner). | – |
| 163 | stone-cutters-and-carvers-manufacturing | conflict | Stone Cutter | Under another code: "Stonecutter" (a spacing variant) is under 51-9071.00. Batch 40 held the role for this reason. | – |
| 164 | glass-blowers-molders-benders-and-finishers | conflict | Bender | Misleading, generic one-word title: "\<X\> Bender" is under 13 other codes, and even "Glass Bender" is also under 51-9195.00. | – |
| 168 | bus-drivers-transit-and-intercity | conflict | Bus Driver | "Bus Drivers" heads 53-3051.00 (Bus Drivers, School), where School, Substitute and CDL Bus Driver are listed. The bare title covers school drivers too. Batch 40 held the role. | – |
| 175 | captains-mates-and-pilots-of-water-vessels | conflict | Mate | Misleading, generic one-word title and a single rank. Dredge Mate (53-7031.00), Carpenter Mate (47-3012.00) and Gunner's Mate (55-3014.00) are listed elsewhere. | – |
| 31 | anthropologists-and-archeologists | duplicate | Archeologist | Same title, by archeo/archaeo spelling, as the role `archaeologist` under this occupation. The role was added in 7427480, before the base; the proposer's check missed the spelling. | Anthropologist |
| 59 | oral-and-maxillofacial-surgeons | duplicate | Maxillofacial Surgeon | The role `maxillofacial-surgeon` was added in 7bea346, after the base. | – |
| 60 | dietitians-and-nutritionists | duplicate | Dietitian | The role `dietitian` was added in 7bea346. Nutritionist fits: batch 30's applier held the nutritionist role as "an occupation alias candidate". | Nutritionist |
| 63 | allergists-and-immunologists | duplicate | Allergist | The role `allergist` was added in 7bea346. | – |
| 66 | medical-and-clinical-laboratory-technologists | duplicate | Clinical Laboratory Technologist | The role `clinical-laboratory-technologist` was added in 7bea346. | – |
| 69 | licensed-practical-and-licensed-vocational-nurses | duplicate | Licensed Vocational Nurse (LVN) | The role `licensed-vocational-nurse` was added in 7bea346. | – |

(JT = Job Titles.txt; SR = Sample of Reported Titles.txt.)

## Source check

- **Archive.** I copied it read-only with scp from `<research-cluster>/onet/31.0/db_31_0_text.zip` to `<scratch>/reviewer-44/archive/db_31_0_text.zip`. Nothing was written on the cluster and no job was submitted.
- **Hash.** The sha256 I computed is `6883548adf5fde64cf6f801b35d15519c9225f2732c3cab0e281c652d16b23a9`. It matches the hash given in the task, `archive_sha256` in `dataset/evidence/onet-31.0/index.json`, and the hash in every line's `release_or_version`.
- **Extracted tables.** I extracted three tables to `<scratch>/reviewer-44/onet/db_31_0_text/`:
  - `Job Titles.txt`: 54,269 rows, with columns Job Title, Short Title and Source(s)
  - `Sample of Reported Titles.txt`: 8,189 rows
  - `Occupation Data.txt`: 1,016 rows
- **My code.** It is in `<scratch>/reviewer-44/scripts/` (`norm.py`, `review.py`, `show.py`, `show2.py`, `contain.py`, `held_check.py`, `decisions.py`, `verdicts.py`), all run with `python3 -I`. `verdicts.py` asserts that every other-code row or record path cited in a `checked_locator` exists. I did not read the proposer's `scratchpad/work/`, `scratchpad/onet31/` or any other reviewer's folder.
- **Rights.** `dataset/sources.json` → `onet-31` records the O\*NET 31.0 Database (USDOL/ETA) under CC BY 4.0, with required attribution and a pointer to the license exceptions. Every line reuses only the title text, with `reuse_basis` "O\*NET CC BY 4.0; title text only". The rights check passed for all 179 lines. The archive's own `Read Me.txt` also states CC BY 4.0.
- **Base and HEAD.** All 179 lines have `base_commit` 442c356. HEAD was 92ed0fe when I began and is 9f6cc3c now. Between them are 7bea346 (136 roles for SOC 29 and 31), 38ccdaf, 92ed0fe, 2965a5e, cf0604e and 9f6cc3c.
  - No occupation `record.json` changed between the base and HEAD.
  - All 1,016 occupation records still have `aliases: []`, and all 179 targets still have `value_status.aliases` = `not_researched`.
  - The only effect is that 7bea346 added five roles that are now duplicates (lines 59, 60, 63, 66, 69).
  - The accepted lines apply cleanly at 9f6cc3c, but the applier should record the new base.
  - While I wrote these notes HEAD moved once more, to b540bc0 (NECHE accreditation for universities). That commit touches no path under `dataset/records/occupations/`. The `reason` texts cite 9f6cc3c, where the per-record checks were run.
- **First use of aliases.** No record in `dataset/records.jsonl` has aliases yet, so this batch is the first. The schema requires `evidence` and `review_status` on each alias item, and the proposed items carry only `name` and `kind`. The applier should add `evidence: [{source_id: "onet-31", locator: "Job Titles.txt: <code> | <title>"}]` and a `review_status` to each item, and set `value_status.aliases` to `populated`.

## Method (per line and alias)

1. **Exact row and target.** I parsed the locator into `<code> | <title>` pairs and required each pair to be a Job Titles.txt row. The locator titles had to equal the alias names, and the record's `facts.classification.value.code` and `display_name` had to match Occupation Data.txt. I also checked `aliases == []`, `value_status.aliases == current_status`, `current_value == []` and the item shape. All 179 lines passed.
2. **Other codes.** I indexed every title under every code: Job Titles.txt (Job Title and Short Title), Sample of Reported Titles.txt, every occupation name, its head before the first comma, and its compound parts (split on commas, " and " and "/"). For each title I built these forms:
   - the whole title, the part outside the parentheses, each parenthetical, and the short title
   - each form lowercased, with "&" read as "and", apostrophes dropped, punctuation turned into spaces, and words singularised
   - abbreviations expanded (Tech, Rep, Asst, HR, Lab, Mgr, Admin and others)
   - spellings unified (archeo/archaeo, dietician/dietitian, jailor/jailer, waitress/waiter, electronics/electronic, agriculture/agricultural and others)

   From each form I built three keys: the word string, a compact key with spaces removed (for spacing variants), and a sorted word bag. Bare acronyms (TA, CVT) were compared only with acronyms.

   A second key set dropped leading status and rank words (Licensed, Certified, Registered, Board, Senior, Lead, Head, Chief, Master and similar). Hits on it were judged by hand, as were a crude stem key and a containment scan. The containment scan lists every title under another code that contains the alias as a run of words; I read the ones with at most one extra word.
3. **Dataset names.** I compared the same keys with every occupation and role `display_name` under `dataset/records/occupations` (755 roles), with every occupation's head and compound parts, and with existing aliases (there are none). I also compared them with the role proposals in all other batch folders, pending or applied, and with the held lists of role batches 20, 23, 30, 34, 35 and 40.
4. **Meaning, kind and role model.** I read each alias against its occupation's title, description, its other O\*NET titles and its existing roles. I classed each one as **W** (names the whole occupation) or **R** (role-shaped), and recorded the class in its `reason`.

## Hand-judgment rules

- **Spacing and parenthetical forms count**, as the batch rule says, so Hairstylist, Pipefitter, Stone Cutter and Middle School Teacher are conflicts.
- **The head of another occupation's name counts** where the bare title has no default sense that picks this occupation: Teaching Assistant, Bus Driver and Farmworker. I accepted Dentist (the head is shared with 29-1029.00 "Dentists, All Other Specialists"), with a flag, because unqualified "dentist" normally means a general dentist.
  - Parts that appear in a "Helpers--…" occupation name (Plumber, Pipefitter, Blockmason, Stucco Mason) are not counted, nor are parts in another occupation's "Except" clause (Housekeeping Cleaner in 37-2011.00) or in an unrelated phrase (Athletes in 13-1011.00).
- **Status words.** This batch's variant set (plurals, parentheses, spacing) does not include status words. So "Certified Welder" (51-4122.00) and "Certified Orthotist (CO)" and "Certified Prosthetist (CP)" (51-9082.00) are flags, not conflicts, because the usual sense of the bare word matches the target.
  - Batches 01 and 20 used a stricter convention that drops Licensed, Certified and similar words. A maintainer who applies it should also hold Welder (152), Orthotist and Prosthetist (70).
  - Marine Engineer is a conflict either way. The "Licensed Marine Engineer" listing is backed by a genuine second meaning in use (and "Operating Marine Engineer" needs no word dropped).
- **Rank words that move a job into a supervisor occupation do not count.** Examples: Head Usher and Head Baggage Porter under 39-1014.00. Likewise Head Cook is not a variant of Cook.
- **Modifier-pair splits.** Splitting "X and Y \<noun\>" is fine when Y \<noun\> still names the occupation's work. Examples: Game Warden, Regional Planner, Plant Scientist, Rehabilitation Physician, Wellness Coordinator. It is misleading when Y \<noun\> takes a different everyday meaning: Development Specialist, Space Scientist and Mobility Specialist.
- **Dropping a scope qualifier.** Dropping a qualifier ("Postsecondary", "Motor Vehicles", "Theatrical and Performance", "Gambling", "Manufacturing", "Except …") is fine when the bare head still picks this occupation by default. It is a conflict when the bare title has a broader or different default: Education Teacher, Teaching Assistant, Electronic Equipment Installer and Bus Driver. Borderline cases are flagged, not conflicted:
  - Makeup Artist, Booth Cashier, Potter, Agricultural Science Teacher and Engineering Teacher
  - Geoscientist and Floor Layer, which are broader than their occupations
- **Generic one-word titles.** The proposer held Agent, Advisor and Director but proposed Mate, Tuner and Bender. I conflicted those three, which are generic or name only a rank or a sub-task. I accepted, with a flag, one-word titles whose usual sense is the target: Architect, Judge, Chef, Welder, Etcher, Pruner, Demonstrator and Sailor.
- **Earlier role proposers' "multi-code" holds.** I re-checked these myself. Several rest on stem or containment matches, not the same title:
  - Chef: Chef Instructor
  - Counter Worker: the bare word "Counter"
  - Typist: Typing Teacher
  - Tailor: Tailoring Teacher
  - Welder: Welding Teacher
  - Demonstrator: County Demonstrator
  - Medical Secretary: Medical Secretary Teacher

  Those aliases are accepted. Holds that rest on the same title are conflicts here as well: Teaching Assistant, Pipefitter, Stone Cutter and Bus Driver.
- **Kind.** `alternate_title` is right for all 204 items. Each is an O\*NET Job Titles entry (O\*NET's own alternate titles for the occupation). None is only a spelling, spacing or punctuation variant of the occupation name, which would be `search_variant`. Short forms are kept inside the O\*NET string, as role display names already do. Line 67's "(CVT)" is also O\*NET's short form of Certified Veterinary Technician under 29-2056.00, so a consumer should not index "CVT" on its own.

## Aliases versus roles: my view

An alias should be another name for the **whole** occupation. A title that names one of the separate jobs joined in a compound occupation title is a narrower job, and under this dataset's role model it is a role. Under that test the 177 accepted aliases split in two:

- **Whole-occupation names (91).** These are fair aliases:
  - gender variants (Waiter)
  - synonym pairs that O\*NET joins with "and": Maid / Housekeeping Cleaner, Mortician / Undertaker, Courier / Messenger, Cement Mason / Concrete Finisher, Executive Secretary / Executive Administrative Assistant
  - the head of a qualified title: Dentist, Architect, Energy Engineer, Preschool Teacher, Rotary Drill Operator, Roof Bolter
  - the conventional name of the occupation: Janitor, Judge, Welder, Chef, Locksmith
- **Role-shaped parts (86).** Each names one of the distinct jobs joined in the title. Examples: Biophysicist; Zoologist; Mail Superintendent; Correctional Treatment Specialist; Umpire; Title Examiner; Museum Technician; the seven "Technologist" parts of "Technologists and Technicians" occupations; Civil Drafter; Geological Engineer; Railroad Conductor and Yardmaster. Each line's `reason` starts its meaning note with "Role-shaped" or names the role.

I accepted the role-shaped aliases rather than conflicting them, for three reasons:

- They are accurate lookups: a search for "Zoologist" lands on the right occupation.
- No role record exists for any of them.
- 43 of them are not in Sample of Reported Titles.txt at all, so the current role batches, which draw only on that file, cannot create them as roles. Of the other 43, 16 are in that file with Shown in My Next Move = N and 27 with Y. All 27 Y titles are in the held lists of role batches 20, 23, 30, 34, 35 or 40, most of them as "alias candidates". So none will also become a role unless a maintainer reverses those holds.

Accepting them does make the model mixed. In 16 occupations the sibling part is already a role, and the batch adds the other part as an alias:

- postmasters (Postmaster role / Mail Superintendent alias)
- fitness and wellness coordinators (Fitness Coordinator / Wellness Coordinator)
- claims adjusters (Claims Examiner / Claims Adjuster)
- mining and geological engineers
- architectural and civil drafters
- four "Technologists and Technicians" occupations (technician role / technologist alias)
- biochemists and biophysicists
- zoologists and wildlife biologists
- probation officers and correctional treatment specialists
- title examiners
- museum technicians and conservators
- special effects artists and animators
- umpires and referees

Lines 36 and 38 add aliases beside near-synonym roles: Administrative Law Judge beside Administrative Judge, and Magistrate Judge beside Magistrate. Line 60's Nutritionist would sit beside the role Dietitian. This batch's own held list (39 "role already exists" holds) and batch 30's applier hold of nutritionist show that the dataset has not yet settled which model a compound part belongs in.

**Recommendation for the maintainer:**

1. Adopt one rule: a title that is the whole occupation's name (W) becomes an alias; a title that is one of the joined jobs (R) becomes a role.
2. Where O\*NET gives an R title only in Job Titles.txt (no reported-title row), either allow a Job-Titles-sourced role or accept the alias as a lookup aid with the R flag kept in the receipt.
3. Do not create both an alias and a role with the same name under one occupation. The six duplicates here are that case.

If the maintainer prefers strict separation now, the 86 R aliases on accepted lines are all marked "Role-shaped" in their `reason` and can be held without re-review.

## Held entries: spot-check

The held list has 45 entries. I checked 10 drawn with `random.seed(2026121844)`, at 0-based indices 1, 7, 16, 19, 22, 24, 28, 37, 40 and 44:

| Held title | Code | Finding |
|---|---|---|
| Information Systems Manager (IS Manager) | 11-3021.00 | Row exists; a role of the same name exists |
| Market Research Analyst | 13-1161.00 | Row exists; a role of the same name exists |
| Naval Architect | 17-2121.00 | Row exists; a role of the same name exists |
| Food Scientist | 19-1012.00 | Row exists; a role of the same name exists |
| Remote Sensing Scientist | 19-2099.01 | Row exists; a role of the same name exists |
| Family Therapist | 21-1013.00 | Row exists; a role of the same name exists |
| Nursing Instructor | 25-1072.00 | Row exists; a role of the same name exists |
| Music Director | 27-2041.00 | Row exists; a role of the same name exists |
| Translator | 27-3091.00 | Row exists; a role of the same name exists |
| Logging Worker | 45-4029.00 | Row exists; the occupation is "Logging Workers, All Other", so the bare title would read as the whole field |

All 10 holds are justified. Because the random draw fell mostly on "role exists" holds, I also checked all 45 entries mechanically and the 6 non-role holds by hand:

- **All 45.** Every row exists under its code, and every `in_roles` flag matches the roles on disk.
- **Agent, Advisor, Director.** These generic one-word holds are justified.
- **Technician.** The "All Other" hold is justified; the title also matches 29-2055.00 and 29-9093.00 under my abbreviation keys.
- **Communications Equipment Operator, Logging Worker.** These "All Other" holds are justified.

**What the held list misses.**

- **Archeologist.** It should have been held: the role `archaeologist` existed at the base, under the archeo/archaeo spelling.
- **Mate, Tuner and Bender.** Under the proposer's own generic-one-word rule these should have been held with Agent, Advisor and Director.

## Accepted lines with flags (beyond "Role-shaped")

- **Other-code listing under a status word** (see Hand-judgment rules): 70 Orthotist and Prosthetist; 152 Welder.
- **Supervisor "Head" titles elsewhere:** 89 Usher; 95 Baggage Porter.
- **Generic one-word titles:** 9 Architect; 38 Judge; 81 Chef; 87 Pruner (also a tool); 101 Demonstrator; 162 Etcher; 174 Sailor. Also 113 Word Processor (also software).
- **Scope differs from the occupation:**
  - broader than the occupation: 29 Geoscientist; 118 Floor Layer
  - drops "Postsecondary": 40 Engineering Teacher; 41 Agricultural Science Teacher ("Agriculture Teacher" is also under 25-2023.00 and 25-2032.00); 43 Fitness Studies Teacher
  - drops "Theatrical and Performance": 93 Makeup Artist ("Wedding Makeup Artist" is under 39-5012.00)
  - drops "Gambling": 98 Booth Cashier
  - craft potters also use the title: 165 Potter ("Hand Potter" is under 27-1012.00)
- **Head shared with another occupation:** 58 Dentist (29-1029.00).
- **Acronym shared across codes:** 67 Cardiovascular Technologist (CVT); CVT also = Certified Veterinary Technician under 29-2056.00.
- **Near-synonym of an existing role:** 36 Administrative Law Judge (role Administrative Judge); 38 Magistrate Judge (role Magistrate).
- **Generic phrasing:** 33 Safety Technician; 130 Service Unit Operator.

## Limits

- The variant rules are mechanical, and the meaning judgements are mine. They concern everyday job-market usage, and a maintainer may override them. Space Scientist, Education Teacher and Electronic Equipment Installer are the closest calls among the conflicts; Makeup Artist, Booth Cashier, Potter and Agricultural Science Teacher are the closest calls among the accepted lines.
- The review rests on the O\*NET 31.0 tables alone, as the batch claims. I did not consult O\*NET OnLine, My Next Move or job boards, and I did not interpret the Source(s) codes.
- HEAD may move again before the batch is applied. Any new role under a target occupation should be checked against these aliases with the same spelling, spacing and plural rules.
