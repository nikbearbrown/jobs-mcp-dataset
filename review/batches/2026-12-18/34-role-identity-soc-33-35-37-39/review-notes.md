# Review notes: batch 34, role identity for SOC major groups 33, 35, 37 and 39

**Summary.** Of the 121 proposed role records, I accepted 100, marked 10 as conflict and 11 as duplicate. All 121 source rows exist exactly as cited, with Shown in My Next Move = Y. Every target occupation exists and has the cited code. No id or path collides with an existing record or with any line in batch 34 or 35. The 21 lines I did not accept fall into three groups:
- **Same job under another code (9 conflicts).** The no-other-code claim in `mapping_basis` fails because the same job is listed under another O\*NET-SOC code in a form the proposer's variant rules missed. The forms are:
  - a gendered or stem form: Bus Boy ↔ Bus Person/Busser, Ski Patroller ↔ Ski Patrol, Pest Tech ↔ Pest Control Tech;
  - a clipped form: Room Server ↔ Room Service Server;
  - a redundant or status qualifier: Forest Fire Management Officer, Personal/Private Chef, Casino Floor Runner, Trade Embalmer → Embalmer, Private Residence Household Manager.
- **Misleading meaning (1 conflict).** clinical-care-coordinator, as the brief anticipated.
- **Duplicates (11).**
  - The occupation itself, or one part of its compound name (6): fire-investigator, customs-officer, private-investigator, cafeteria-cook, pesticide-applicator, locker-room-attendant.
  - The occupation name or one of its parts with a rank, jurisdiction or gendered qualifier (4): us-customs-and-border-protection-officer, executive-chef, chef-concierge, ladies-locker-room-attendant.
  - A same-code near-duplicate of another line (1): parking-enforcer (keep parking-enforcement-officer).

77 accepted lines carry a flag in their reason, listed at the end. HEAD moved from bbf4dca to 6551f8b (17 commits) before and during the review. The new commits add no role under any target and change no target code or name; they add an O\*NET-SOC lookup key to every target and batch-44 aliases to some, none of which matches a proposed title, so the base is stale but the accepted lines still apply cleanly (see Source check). I am an independent reviewer and did not write the proposals; I reviewed them on 2026-12-18. I changed no record, source, receipt, script, git state or branch. The only files I wrote here are `verdicts.jsonl` and this note.

## Result

| Verdict | Count |
|---|---|
| accepted | 100 |
| conflict | 10 |
| duplicate | 11 |
| needs_evidence | 0 |
| rejected | 0 |
| **total** | **121** |

`verdicts.jsonl` has one line per proposal line, in the same order.

### Not accepted

| Line | record_id | Verdict | Other codes | Why |
|---|---|---|---|---|
| 14 | fire-management-officer | conflict | 33-1021.00 | "Forest Fire Management Officer" is in Job Titles.txt under 33-1021.00. "Forest" only restates the target's scope. |
| 41 | ski-patroller | conflict | 33-9099.00 | The stem form "Ski Patrol" is under 33-9099.00. It is also one part of the target's own name. |
| 46 | personal-private-chef | conflict | 35-1011.00 | "Personal Chef" and "Private Chef" are under 35-1011.00 as well as 35-2013.00. |
| 51 | room-server | conflict | 35-3031.00 | It is the clipped form of "Room Service Server", which is under 35-3031.00 as well as 35-3041.00. |
| 53 | bus-boy | conflict | 35-3031.00, 35-9021.00 | Gendered form. "Bus Person" is also under 35-9021.00; "Busser" is under 35-3031.00 and 35-9021.00. |
| 64 | pest-technician | conflict | 37-3012.00 | "Pest Tech" is the clipped form of "Pest Control Technician (Pest Control Tech)", which is under 37-3012.00 as well as 37-2021.00. The proposer held that title as multi-code. |
| 71 | clinical-care-coordinator | conflict | 11-9111.00, 11-9121.01, 29-2099.08 | Meaning: this is a healthcare coordination job. "Clinical Coordinator" is under 11-9121.01; Care, Health Care and Patient Care Coordinator are under 11-9111.00, and Patient Care Coordinator is also under 29-2099.08. A link to personal service supervisors misleads. |
| 83 | floor-runner | conflict | 39-1013.00 | "Casino Floor Runner" is under 39-1013.00 as well as 39-3012.00. "Casino" adds nothing in a gambling occupation. |
| 96 | trade-embalmer | conflict | 39-4031.00 | "Trade" is an employment-status qualifier. "Embalmer" (also the occupation itself) is under 39-4031.00 too. |
| 115 | household-manager | conflict | 37-1011.00 | "Private Residence Household Manager" is under 37-1011.00. The qualifier is redundant, so the same job has two parents. Household management is also broader than nanny work. |
| 12 | fire-investigator | duplicate | – | One part of "Fire Inspectors and Investigators". The proposer held "Fire Inspector" on the same ground. |
| 27 | parking-enforcer | duplicate | – | Agent-noun form of line 26, parking-enforcement-officer (same code), and of the occupation name. Keep line 26. |
| 29 | customs-officer | duplicate | – | One part of "Customs and Border Protection Officers". Alias candidate. |
| 30 | us-customs-and-border-protection-officer | duplicate | – | The occupation's own name plus the jurisdiction qualifier "US". |
| 36 | private-investigator | duplicate | – | One part of "Private Detectives and Investigators". |
| 43 | executive-chef | duplicate | – | "Executive" is a kitchen-rank qualifier on "Chef", one part of "Chefs and Head Cooks". An executive chef is the head chef. |
| 44 | cafeteria-cook | duplicate | – | One part of "Cooks, Institution and Cafeteria". |
| 66 | pesticide-applicator | duplicate | – | One part of "Pesticide Handlers, Sprayers, and Applicators, Vegetation". The Licensed and Certified forms are under the same code. |
| 93 | ladies-locker-room-attendant | duplicate | – | Line 94 plus the gendered qualifier "Ladies". Line 94 is itself a duplicate, so neither is kept as a role. |
| 94 | locker-room-attendant | duplicate | – | One part of "Locker Room, Coatroom, and Dressing Room Attendants". |
| 109 | chef-concierge | duplicate | – | "Chef" is the rank word for head concierge. The proposer held "Concierge" as the occupation itself. |

## Source check

- **Archive.** I copied it with scp, read-only, from `<research-cluster>/onet/31.0/db_31_0_text.zip` to `<scratch>/reviewer-3435/archive/db_31_0_text.zip`. Nothing was written on the cluster and no job was submitted.
- **Hash.** The sha256 I computed locally (and with `sha256sum` on the cluster) is `6883548adf5fde64cf6f801b35d15519c9225f2732c3cab0e281c652d16b23a9`. It matches the hash in the brief, `archive_sha256` in `dataset/evidence/onet-31.0/index.json`, and the hash quoted in every proposal's `release_or_version`.
- **Extracted tables.** I extracted the archive to `<scratch>/reviewer-3435/onet/db_31_0_text/` and read every table tab-separated with `csv.QUOTE_NONE`.
  - `Sample of Reported Titles.txt`: 8,189 rows.
  - `Job Titles.txt`: 54,269 rows. I used both the Job Title and the Short Title columns.
  - `Occupation Data.txt`: 1,016 rows. I used the titles and descriptions.
- **Code.** My code is in `<scratch>/reviewer-3435/scripts/`. All of it runs with `python3 -I`.
  - `norm.py`: normaliser and index.
  - `mech.py`: mechanical checks.
  - `loose.py`: stemmer and synonym scans.
  - `ident.py`: identity scan against occupation-name parts, roles and other lines.
  - `q.py`: grep tool.
  - `claims.py`: re-verifies every title-to-code statement in the reasons.
  - `held_check.py`: held spot-check.
  - `decisions.py` and `verdicts.py`: verdict table and writer.

  I did not read the proposer's `scratchpad/work/`, `scratchpad/onet31/` or any other reviewer's folder.
- **Rights.** `dataset/sources.json` → `onet-31` records the O\*NET 31.0 Database (USDOL/ETA) under CC BY 4.0, with required attribution and a pointer to https://www.onetcenter.org/license_db.html. Every proposal reuses only the reported title text and the O\*NET-SOC code, with `reuse_basis` "CC BY 4.0 with O\*NET attribution; title text and code only". The source URL is the official O\*NET download. The rights check passed for all 121 lines.
- **Base.** All lines have `base_commit` bbf4dcac29c73ad8f5f71c36201035699aba3827. HEAD of `overnight/2026-12-18-dataset-batches` moved twice during the review. It was cf0604e at the first re-check, then 871f073, and it was 6551f8b9f37ffad88b9ae4b0468a531748f0dd44 at my last check. That is 17 commits after the base. The ones that touch occupations or roles are:
  - e0cbaa4, which adds an O\*NET-SOC `external_ids` key to all 1,016 occupations.
  - 7bea346, which adds 136 roles for SOC 29 and 31.
  - 55fe52a and ec25c00, which add batch-44 O\*NET alternate-title aliases to 160 occupations.

  The rest add organization fields, careers routes, lab hosts, technology vendors and ability task contexts.
- **Re-checked at 6551f8b.**
  - The only `roles/` paths changed are the 136 new SOC 29/31 roles. None sits under any of this batch's 62 targets.
  - For every target, the code, display name and entity_id are unchanged.
  - 18 of this batch's targets gained batch-44 aliases. I compared every added alias with every proposed title under the same target, using my normalised keys. None equals a proposed title or is a variant of one. The aliases added (for example Fire Inspector, Private Detective, Railroad Police, Crossing Guard, Lifeguard, Meter Reader, Legal Secretary, Executive Administrative Assistant) are the sibling parts of the compound names. That supports treating the exact-part lines marked duplicate here as alias candidates, not roles.
  - There are 3,009 ids, and none collides with a proposed id. None of the `record_path` files or directories exists.
  - Re-running the identity scan against the 755 roles now present gives the same result.
- **Effect.** `base_commit` is no longer HEAD. The accepted lines still apply cleanly, but an applier should record the new base and re-check HEAD again.

## Method (per line)

1. **Exact row.** The locator must be `<code> | <title>`, and `<code>\t<title>` must exist in Sample of Reported Titles.txt with Shown in My Next Move = Y. `display_name` must equal the locator title. All 121 passed.
2. **Target.** `dataset/records/occupations/<target_id>/record.json` must exist, with `facts.classification.value.code` equal to the locator code. The proposal must carry `new_record: true` and exactly one `role_of` relation. All 121 passed.
3. **Shape.** All 121 lines passed each of these checks:
   - `record_id` is my slug of the base title. The parenthetical is dropped, and each run of non-alphanumerics becomes a hyphen.
   - `record_path` is `…/occupations/<target>/roles/<record_id>/record.json`.
   - `mapping_basis` is the exact house sentence with the right code.
   - The url, hash, `reuse_basis` and the field, kind and family values are correct.
4. **Strict other-code scan.** I indexed every title under every code: the Reported Job Title, the Job Title and Short Title, and the occupation titles. For each title I took three forms: the whole title, the part outside the parentheses, and each parenthetical.

   Each form was normalised:
   - lowercased, "&" read as "and";
   - abbreviations expanded: Tech, Rep, Admin, Op, MUA, TV, Ex→Executive, US, CBPO, PEO, GDMI and others;
   - fused words split: Salesman, Counterperson, Busboy and others;
   - gendered words collapsed: man, woman, person, boy, girl, maid, lady, Hostess → Host, Waitress → Waiter;
   - plurals singularised.

   From each form I built three keys: the word string, a compact key with spaces removed, and a sorted word bag without and/of/the. Each key was also computed with leading qualifiers dropped: Senior, Chief, Corporate, Board, Certified, Licensed, Registered, Professional, General, Lead, Head, Principal, Official, County, State, City, Junior, Staff, Sworn, Master, Journeyman, I–IV, National, Regional, District, Municipal and Federal. This pass found an other-code hit for one line of this batch, 53 bus-boy.
5. **Loose scans, judged by hand.**
   - A crude stemmer that also handles -er/-ing/-ist/-ion and doubled consonants, so Patroller = Patrol.
   - One-word containment in both directions against titles under other codes.
   - Head-noun synonym swaps, such as Supervisor/Manager, Assistant/Aide/Attendant and Officer/Agent/Inspector.

   These scans, plus targeted greps, produced the other eight variant conflicts. Each title-to-code statement in a reason was then re-verified with `claims.py`.
6. **Identity and collisions.**
   - No `record_id` equals any id under `dataset/records` (entity_id or organization_id) or in `dataset/records.jsonl`. None equals any of the 1,232 new-record ids proposed in the other 2026-12-18 batches, or any id in batch 35; no `record_path` is shared either.
   - I compared each display name with the occupation name and its parts. A shared head noun or qualifier was distributed ("Private Detectives and Investigators" gives "Private Investigator"), and "First-Line Supervisors of X" was read as "X Supervisor".
   - I also compared each display name with every existing role and with the other lines of batches 34 and 35.
   - No existing role sits under any of the 62 targets.

## Hand-judgment rules I applied

- **One part of a compound occupation name is a duplicate.** This brief lists that case as an identity failure. Batch 23 instead accepted such lines with a flag, so this is a deliberate departure. I applied it only where the title equals a part exactly, after distributing the shared head noun or qualifier: Fire Investigator, Customs Officer, Private Investigator, Cafeteria Cook, Pesticide Applicator, Locker Room Attendant.

  Titles that add a word to a part (Railroad Police Officer, Ocean Lifeguard, Adult Crossing Guard, Fire Prevention Inspector) are accepted with a near-occupation flag. So are titles that swap in a synonym (Movie Projectionist, Custodial Worker, Wardrobe Assistant, Funeral Assistant). Synonyms are not variant classes.
- **Qualifiers.** I treated as variants the listed rank, status and jurisdiction qualifiers and close analogs:
  - "US" for jurisdiction;
  - "Trade" for status;
  - "Executive" and French "Chef" as kitchen and concierge ranks;
  - "Ladies" as gendered.

  I also treated a qualifier as redundant, and so as a variant, where removing it leaves the same job:
  - Forest in Forest Fire Management Officer;
  - Casino in Casino Floor Runner;
  - Private Residence in Private Residence Household Manager;
  - Room Service → Room in Room Server.

  Domain qualifiers that name a different setting stay distinct: Ocean, Banquet, Catering, Hotel, Golf Course, TV and Film, Special Effects.
- **Supervisor-level splits are not variants.** Correctional Officer Captain, Executive Housekeeper, Slot Supervisor and Table Games Supervisor are distinct from the worker-level or manager-level bare forms filed elsewhere, because the rank word is what moves the job between occupations. They carry flags.
- **Meaning.** I gave a meaning conflict only where the single placement contradicts the dominant meaning and O\*NET's own filing does not support it. That applied to clinical-care-coordinator.

  I kept hair-salon-manager and salon-manager with strong flags. Their target, 39-1014.00 (entertainment and recreation supervisors), is surprising, but O\*NET files four salon-management titles there: Hair Salon Manager, Salon Manager, Salon Director and Salon Coordinator. It also files Hair Salon Supervisor and Salon Coordinator under 39-1022.00. So the link reflects the source and is not a slip.
- **Leading "State" with no plain form elsewhere.** state-trooper and state-wildlife-officer are accepted, because the plain forms (Trooper, Wildlife Officer) are only in the same code. For state-wildlife-officer, the plain "Wildlife Officer" is itself a reported title with My Next Move = Y. The proposer held it as a "spelling variant" of this line, which keeps the qualified form over the plain one. A maintainer may swap them.
- **Same-code near-duplicates.** A pair that differs by a listed-type qualifier or a stem form gives one duplicate, and I keep the plainer line (parking-enforcement-officer over parking-enforcer). Synonym pairs keep both lines with a flag: Blackjack/Twenty-One Dealer, Funeral/Funeral Home Assistant, Shampoo Assistant/Technician, the three residence-director titles, Movie Projectionist/Projectionist, and Grounds Manager/Supervisor.

## Held entries: spot-check (16 of 191, `random.seed(2026121834)`)

Indices checked: 29, 33, 76, 85, 113, 122, 124, 136, 142, 149, 159, 170, 185, 187, 189, 190. I recomputed each against my own index. All 16 rows exist with My Next Move = Y and the stated occupation. 15 of the 16 holds are justified, and one is overly cautious:

- **Multiple codes, confirmed (10).**
  - Police Officer: also 33-3021.02.
  - Prep Cook: 35-2012.00 and 35-2015.00.
  - Environmental Services Aide: 37-2011.00.
  - Chemical Applicator: 19-4012.00.
  - Arborist: 19-1013.00.
  - Groomer: 45-2093.00.
  - Fitness Instructor: 25-1193.00.
  - Personal Trainer: 29-9091.00.
  - Recreation Supervisor: 11-9072.00 and 39-1014.00.
  - Resident Assistant: 31-1122.00.
- **The occupation or one part of its name, confirmed (5).** Railroad Police, Bartender, Recreation Attendant, Funeral Attendant and Hairdresser.
- **Not justified on its stated reason (1).** Skycap (39-6011.00) was held as a "generic one-word title that shares no word with its occupation title". Skycap is a specific, accurate airport-porter title, and it appears under no other code. The hold is conservative, not required, and the title is a candidate for a later batch.
- **Minor inaccuracy that does not change the hold.** For Arborist, the proposer's code list adds 51-9071.00 and 51-9199.00. In my index those codes match only an unrelated "Arborer" form, so the proposer's matching over-lists codes in some held reasons.

## Accepted lines carrying flags (77)

The text of each flag is in that line's `reason`.

- **Near the occupation itself: a part plus a word, a synonym swap, or the plain-language name (33).** A maintainer may prefer an occupation alias for some of these.
  - 2 correctional-supervisor, 13 fire-prevention-inspector, 18 court-bailiff, 21 police-detective, 22 crime-intelligence-analyst
  - 25 parking-control-officer, 26 parking-enforcement-officer, 31 railroad-police-officer, 32 transit-police-officer, 39 adult-crossing-guard, 40 ocean-lifeguard
  - 50 catering-barista, 61 custodial-worker, 62 housekeeper, 79 casino-dealer, 86 movie-projectionist, 87 projectionist, 91 wardrobe-assistant
  - 97 funeral-assistant, 98 funeral-home-assistant, 103 tv-and-film-makeup-artist, 104 nail-technician, 105 shampoo-assistant, 106 shampoo-technician
  - 110 hotel-concierge, 113 childcare-provider
  - 23 state-wildlife-officer and 28 state-trooper (leading "State"; plain form only in the same code)
  - 78 blackjack-dealer, 81 twenty-one-dealer, 119 residence-hall-director, 120 residence-life-director, 121 resident-director (same-code synonym groups)
- **Very generic (6).** 16 forest-officer, 19 court-officer, 82 casino-attendant, 85 booth-operator, 107 stylist-assistant, 114 family-assistant.
- **Mixed meaning, licence or sworn-status notes (8).**
  - 9 fire-engineer: driver/operator rank, or a fire protection engineer (17-2111.02); the title may suggest an engineering credential.
  - 20 court-security-officer: sworn deputies or contract guards.
  - 42 bus-paraeducator: "Paraeducator" alone is a school paraprofessional, 25-9042.00 and 25-9043.00.
  - 55 environmental-services-supervisor.
  - 63 pest-control-applicator: implies a pesticide licence, as the occupation does; confusable with 37-3012.00.
  - 75 guide-dog-mobility-instructor: implies a certification.
  - 89 golf-course-ranger.
  - 112 tour-manager: travel, or a music tour.
- **Surprising, partial or level placement (30).**
  - Supervisor and chief ranks: 1 correctional-officer-captain, 5 engine-boss (jargon), 8 fire-chief (department head under first-line supervisors), 49 bar-captain, 56 executive-housekeeper, 57 golf-course-superintendent, 58 grounds-manager, 67 slot-supervisor, 68 table-games-supervisor, 72 direct-care-supervisor, 73 resident-care-supervisor, 92 wardrobe-supervisor, 117 activities-director
  - Salon titles: 69 hair-salon-manager and 70 salon-manager. See Hand-judgment rules: a strong flag, and a maintainer may hold them.
  - Gendered: 17 forest-patrolman and 54 buffet-hostess. Neither has a variant under another code; a neutral form would be better.
  - Others: 15 fire-prevention-technician, 24 wildlife-conservation-officer, 34 animal-park-code-enforcement-officer, 38 safety-and-security-officer, 47 banquet-cook, 77 kennel-technician, 88 technical-projection-guide, 95 spa-attendant, 99 barber-shop-operator, 100 barber-stylist, 101 hair-and-makeup-designer, 108 medical-esthetician (licence, as the occupation), 118 activity-aide

The 23 plain accepted lines are 3, 4, 6, 7, 10, 11, 33, 35, 37, 45, 48, 52, 59, 60, 65, 74, 76, 80, 84, 90, 102, 111 and 116.

## Other observations

- **The proposer's "spelling variant" holds sometimes keep the weaker form.** In this batch the proposer kept "State Wildlife Officer" and held the plain "Wildlife Officer", and kept "Activities Director" while holding "Activity Director". The first choice is backwards. The second is harmless.
- **Several proposals add a weak qualifier to a title that fails the multi-code rule on its own:**
  - Personal Private Chef (Personal Chef and Private Chef are multi-code);
  - Floor Runner (Casino Floor Runner);
  - Pest Technician (Pest Control Technician);
  - Trade Embalmer (Embalmer).

  The proposer's variant rules did not catch these, so the same pattern may recur in other batches.

## Limits

- The variant rules are mechanical, and the qualifier, redundancy and compound-part judgments above are mine. The loose scans and hand review lower the risk of missed variants but do not remove it.
- This review rests on the O\*NET 31.0 tables alone, as the batch claims. I did not consult My Next Move or O\*NET OnLine pages; I used the Shown in My Next Move column instead. My meaning judgments are about everyday job-market usage, and a maintainer may override them.
