# Review notes: batch 30, role identity for SOC major groups 29 and 31

Reviewed on 2026-12-18 by an independent reviewer who did not write the proposals. The review changed no records, `dataset/sources.json`, receipts, scripts, git state, branches or issues. It wrote only two files: `verdicts.jsonl` and this note.

## Summary

- **143 of 160 lines are accepted.** Every accepted line has its exact O\*NET 31.0 row (Shown in My Next Move = Y) and a target occupation with the same code. No variant of the title appears under another code, and the role ID and path are new.
- **11 lines are conflicts:**
  - Five fail the uniqueness claim through a nurse, histology or pharmacy variant listed under another code.
  - Six are placements I judged clearly misleading: three generic titles, two nurse practitioner titles under registered-nurse occupations, and anesthesia technician under Anesthesiologist Assistants.
- **6 lines are duplicates.** Under the variant rules, each is the target occupation's own name with a credential qualifier or a stem change.
- **67 accepted lines carry a flag or note in their reason.** They are listed below.

| Verdict | Count |
|---|---|
| accepted | 143 |
| conflict | 11 |
| duplicate | 6 |
| needs_evidence | 0 |
| rejected | 0 |
| **total** | **160** |

`verdicts.jsonl` has one line per proposal line, in the same order. `checked_locator` is the exact row "Sample of Reported Titles.txt: code | title" that I found.

### Not accepted

| Line | record_id | Verdict | Other codes | Why |
|---|---|---|---|---|
| 19 | anesthesia-technician | conflict | – | Clearly misleading placement. Anesthesiologist Assistants is Job Zone 5, and its tasks include administering anesthetic and intubation. Anesthesia technicians are a separate support role with their own credential (Cer.AT). O\*NET files the whole anesthesia-tech family under 29-1071.01, so a maintainer may override. |
| 46 | cardiovascular-icu-nurse | conflict | 29-1141.03 | "CVICU RN (Cardiovascular Intensive Care Unit Registered Nurse)" is under 29-1141.03. RN/Registered Nurse is a listed variant. The parenthetical also carries O\*NET's typo "Intense Care Unit". |
| 47 | cardiovascular-surgery-acute-care-nurse-practitioner | conflict | 29-1171.00 | An NP title placed under Acute Care Nurses, an RN specialty (Job Zone 4). O\*NET puts the bare "ACNP (Acute Care Nurse Practitioner)" under 29-1171.00 Nurse Practitioners, which says "Must be registered nurses who have specialized graduate education" (Job Zone 5). |
| 48 | critical-care-nurse-practitioner | conflict | – | An NP title placed under Critical Care Nurses, an RN specialty. The title implies an APRN licence and graduate education that the occupation does not require. |
| 49 | critical-care-registered-nurse | duplicate | – | Dropping "Registered" leaves "Critical Care Nurse", the occupation critical-care-nurses. CCRN is also AACN's certification name. |
| 50 | icu-nurse | conflict | 29-1141.01 | "ICU RN (Intensive Care Unit Registered Nurse)" and "ICU Travel RN" are under 29-1141.01. This is the mirror of line 46. |
| 53 | certified-nurse-midwife | duplicate | – | Dropping "Certified" leaves "Nurse-Midwife", the occupation nurse-midwives. Every US nurse midwife is a CNM. |
| 100 | histology-technologist | conflict | 29-2011.00 | "Histologist Technologist" (stem variant) and "Histotechnologist" are under 29-2011.00. The title is also the occupation's own name (Histotechnologists) written as two words. |
| 102 | histologic-technician | conflict | 29-2011.04 | "Histotechnician" is under 29-2011.04; HT is the ASCP Histotechnician credential. The title is also a stem variant of the occupation's own name (Histology Technicians). |
| 114 | diet-technician-registered | duplicate | – | O\*NET's own row "Diet Tech (Dietetic Technician)" equates Diet and Dietetic. With "Registered" dropped, the title is the occupation dietetic-technicians. |
| 130 | surgical-coordinator | conflict | – | A generic surgical scheduling and coordination title, placed only under Ophthalmic Medical Technologists (eye exams, ophthalmic photography). |
| 132 | service-coordinator | conflict | – | A generic title placed only under Patient Representatives, the case named in the brief. Qualified forms sit under at least 8 other codes (21-1023.00, 43-4051.00, 11-9151.00, 39-9041.00, 43-6013.00, 29-9099.00, 21-1012.00, 11-9111.00). |
| 138 | certified-professional-midwife | duplicate | – | Dropping "Certified" and "Professional" leaves "Midwife", the occupation midwives. Batch 20 used the same qualifier set. The proposer itself held "Licensed Midwife (LM)" as a variant of this line. |
| 142 | certified-occupational-therapist-assistant | duplicate | – | Dropping "Certified" and applying the stem form Therapist/Therapy gives the occupation occupational-therapy-assistants. The proposer held "Certified Occupational Therapy Assistant (COTA)" as same-name. |
| 152 | pharmacy-assistant | conflict | 29-2052.00 | "Pharmacist Assistant" (Pharmacy/Pharmacist, the same stem pattern as Pathology/Pathologist) is under 29-2052.00 Pharmacy Technicians. |
| 157 | communication-assistant | conflict | – | A generic title placed only under Speech-Language Pathology Assistants. Its plural variant "Communications Assistant" names office and PR assistants and FCC relay operators. |
| 159 | speech-language-pathologist-assistant | duplicate | – | Pathologist/Pathology, the stem rule named in the brief. The title is the occupation speech-language-pathology-assistants. The proposer held the "Pathology" spelling as same-name. |

The proposer held credential-qualified occupation names as "same name as an existing occupation": for example COTA, CPhT, RDH, CGC, CRNA and RHIT. Lines 49, 53, 114, 138, 142 and 159 (and 100 and 102) follow the same pattern, but with a spelling, stem or "Registered Nurse" difference that the proposer's matcher missed.

## Source check

- **Archive:** copied read-only from `<research-cluster>/onet/31.0/db_31_0_text.zip` to `<scratch>/reviewer-30/archive/db_31_0_text.zip`.
- **sha256:** I computed `6883548adf5fde64cf6f801b35d15519c9225f2732c3cab0e281c652d16b23a9` locally, and `sha256sum` on the cluster gave the same value. It matches `archive_sha256` in `dataset/evidence/onet-31.0/index.json` and the hash quoted in every proposal's `release_or_version`. Nothing was written on the cluster, and no jobs were submitted.
- **Extract:** a new directory of my own, `<scratch>/reviewer-30/onet/db_31_0_text/`. It holds `Sample of Reported Titles.txt` (8,189 rows), `Job Titles.txt` (54,269 rows), `Occupation Data.txt`, `Job Zones.txt` and `Task Statements.txt`.
- **Coverage:** the 160 proposals plus the 260 held titles are exactly the 420 rows with Shown in My Next Move = Y for codes 29-\* and 31-\*. There is no overlap and no gap.
- **My code:** `<scratch>/reviewer-30/scripts/`, run with `python3 -I`:
  - `norm.py`: normalisation
  - `review.py`: per-line checks
  - `loose.py`: one-word-away pass
  - `occ_check.py`: title against occupation name
  - `held_check.py`: held spot-check
  - `verdicts.py`: writes the verdicts

  I did not read the proposer's `scratchpad/work/` folder or any other reviewer's folder.
- **Rights:** the O\*NET 31.0 Database is licensed under CC BY 4.0, as stated in the archive's `Read Me.txt` and in `dataset/sources.json` → `onet-31`, which also gives the attribution text. Each line reuses only the title text and the code, and every line's `reuse_basis` says so. The rights check passed for all 160 lines.

## Base commit

Every line has `base_commit` cab77a1, which was HEAD when the batch was written. HEAD moved three times while I reviewed: to d2781c1, then e0cbaa4, then 442c356, seven commits in all:

- labs and routes
- MIT courses
- 195 roles for SOC 21–27
- an `external_ids` lookup key on all 1,016 occupations
- a second labs pass

None of these commits creates any of the 160 `record_path`s. None changes a target occupation's code or name.

I re-ran every check against the 442c356 tree (2,872 records, including 619 roles). It found no ID or path collision and no new variant hit. An applier should apply from current HEAD, not cab77a1, so that the new `external_ids` on target occupations are kept. The working tree also shows an uncommitted change to `scripts/apply_reviewed_batch.py` that this review did not make.

## Method (per line)

1. **Exact row.** The locator must be `Sample of Reported Titles.txt: <code> | <title>`, and that row must exist with Shown in My Next Move = Y. The locator title must equal `display_name`. All 160 passed.
2. **Target.** `dataset/records/occupations/<target>/record.json` must exist, be an occupation, and have `facts.classification.value.code` equal to the locator code. The relation must be exactly one `role_of`. All 160 passed.
3. **Shape.** Every line was checked for the following, and all 160 passed:
   - `record_id` equals my own slug of the title (parenthetical dropped);
   - `record_path` equals `…/roles/<record_id>/record.json`;
   - the path and the role directory do not exist;
   - `mapping_basis` is the template sentence with the right code;
   - `source.url` is the pinned archive URL;
   - `release_or_version` carries the hash.
4. **Collisions.** No `record_id` matches any `entity_id` or `organization_id` in `dataset/records` (2,872 records) or `dataset/records.jsonl`. No `record_id` repeats in the batch.
5. **Uniqueness and identity.** I indexed every title under every code, from Sample of Reported Titles.txt (all rows, Y and N), from both the Job Title and Short Title columns of Job Titles.txt, and from Occupation Data.txt. For each title I built forms: the whole title, the part outside the parentheses, and each parenthetical. I then compared forms at five levels:
   - lowercase exact;
   - compact (spaces removed);
   - sorted word bag after:
     - expanding abbreviations (Tech→Technician or Technologist, Lab, RN, LPN, LVN, MD, PT, OT, OR, ER, ED, ICU, NICU, CVICU, CNS, NP, MRI, SLP, OB/GYN and others; acronyms that are also English words are expanded only in capitals),
     - fixing spelling (anaesthe/anesthe, dietician/dietitian, "Intense Care"→"Intensive Care", and others),
     - singularising, and dropping "and"/"of";
   - the bag with qualifiers dropped (Certified, Licensed, Registered, Senior, Chief, Board, Staff, Lead, Professional and others);
   - a stemmed bag (Pathologist/Pathology, Histologist/Histology, Pharmacist/Pharmacy, Therapist/Therapy, Diet/Dietetic).

   A shared key with a title under any other code counted as a hit. The same keys were compared with every existing role and occupation name and with the other lines of the batch.
6. **Loose pass.** I also listed every title under another code whose stemmed bag differs from the proposal's by at most one word. I judged these by hand; see below.
7. **Meaning.** I read the O\*NET description, Job Zone and task statements of the target where a title implied a different credential or scope.

## Hand judgements

- **Technician and Technologist.** "Tech" can mean either word. Where O\*NET spells a Tech row out, I followed its expansion. On that basis I did not count these as variants:
  - "Clinical Lab Tech (Clinical Laboratory Technician)" (29-2012.00) and "Clinical Laboratory Technologist" (29-2011.00). Technician versus Technologist is what separates those two occupations.
  - "OR Technologist" (line 119) and "Operating Room Technician (OR Tech)" under 29-9093.00.
  - "MRI Tech (…Technician)" (line 111) and the occupation's name, MRI Technologist.

  All are accepted with flags.
- **RN and Nurse.** "X RN", "X Registered Nurse" and "X Nurse" count as the same title: RN expands to Registered Nurse, and Registered is a listed qualifier. This gives the conflicts on lines 46 and 50 and the duplicate on line 49.
- **Credential-qualified occupation names** are not accepted when dropping the qualifier leaves the occupation's own name. This follows batch 20's board-certified-neuropsychologist precedent and the proposer's own held list. Titles that are only a component of a compound occupation name are accepted with a flag, as batch 20 did (Accountant, Auditor). Examples: Dietitian, Nutritionist, Allergist, LVN, Cardiovascular Technician, Clinical Laboratory Technologist and Technician, Vision Rehabilitation Therapist.
- **One dropped content word** ("Medicine", "Services", "Clinical", "Sterile", "Records", "Respiratory") is not on the variant list, so such lines are accepted with a flag naming the other code. Examples: line 82 against "Occupational Physician" under 29-1215.00, and line 143 against "Rehabilitation Aide" under 31-2022.00.
- **Clearly misleading placements** are marked conflict, as the brief allows. These are generic titles placed under one narrow occupation (lines 130, 132 and 157), and a placement whose credential or scope differs sharply from the title (lines 19, 47 and 48). Other generic or surprising placements are accepted with a flag.
- **Acronym-only matches are dismissed.** Examples: DC Caster/DC Supervisor, OD Manager, "Psychiatric Technician (PT)", and LVT against CVT/RVT. These share an acronym but not a title.

## Accepted lines carrying flags (67)

Each flag is written in that line's `reason`. A line can appear in more than one group.

- **Near-occupation: one word away from the occupation name, or a component of a compound name; a maintainer may prefer an occupation alias (29):**
  - 4 maxillofacial-surgeon
  - 5 oral-surgeon
  - 11 dietitian
  - 12 nutritionist
  - 18 anesthesia-assistant
  - 24 certified-orientation-and-mobility-specialist
  - 25 vision-rehabilitation-therapist
  - 34 speech-pathologist
  - 38 clinical-exercise-physiologist
  - 59 anesthesiologist-md
  - 62 dermatologist-physician
  - 65 emergency-physician
  - 66 family-physician
  - 67 family-practice-physician
  - 70 obgyn-physician
  - 76 diagnostic-radiologist
  - 78 allergist
  - 79 hospitalist-medical-doctor
  - 80 urology-md
  - 81 pm-and-r-md
  - 91 clinical-laboratory-technologist
  - 92 medical-lab-technologist
  - 101 clinical-lab-tech
  - 103 cardio-tech
  - 111 mri-tech
  - 120 licensed-veterinary-technician
  - 122 licensed-vocational-nurse
  - 145 licensed-massage-practitioner
  - 158 speech-pathologist-assistant
- **Near title under another code, outside the listed variant rules (11):**
  - 36 cardiopulmonary-rehabilitation-therapist (29-1126.00 "CRRT …")
  - 44 emergency-department-rn (29-1141.03 "ER RN")
  - 51 critical-care-cns (29-1141.03 "Critical Care Nurse Specialist")
  - 82 occupational-medicine-physician (29-1215.00 and 29-1229.00 "Occupational Physician")
  - 90 naturopathic-medicine-doctor (29-1299.00 "Naturopathic Doctor")
  - 119 or-technologist (29-9093.00 "Operating Room Technician (OR Tech)")
  - 124 health-information-clerk ("Medical Records Clerk" under five codes)
  - 125 medical-coder (43-4071.00, 43-6013.00)
  - 143 rehabilitation-services-aide (31-2022.00 "Rehabilitation Aide")
  - 149 css-technician ("Central Supply Technician" under 29-2055.00, 29-2099.00, 29-9099.00)
  - 155 animal-care-provider (the animal-care family split between 31-9096.00 and 39-2021.00)
- **Generic or surprising placement (14):**
  - 7 orthodontic-specialist
  - 12 nutritionist
  - 35 bariatric-weight-loss-counselor
  - 60 anesthesiology-resident
  - 77 nuclear-medicine-physician
  - 85 sports-medicine-specialist
  - 89 hygienist
  - 98 histology-lab-manager
  - 129 hearing-specialist
  - 135 genetic-services-coordinator
  - 140 residential-care-tech
  - 153 pharmacy-cashier
  - 154 pharmacy-helper
  - 156 lab-liaison-technician
- **Credential implied or worded (15).** All are consistent with the occupation unless noted:
  - 14 therapeutic-optometrist
  - 22 certified-hand-therapist (CHT is also held by physical therapists)
  - 24 certified-orientation-and-mobility-specialist
  - 25 vision-rehabilitation-therapist
  - 30 diagnostics-rrt
  - 88 acupuncture-physician ("Physician" is a state licence title, not MD)
  - 93 cytogenetics-clinical-laboratory-specialist
  - 105 registered-cardiovascular-invasive-specialist (not required by the occupation)
  - 120 licensed-veterinary-technician
  - 121 certified-ophthalmic-surgical-assistant (not universally required)
  - 135 genetic-services-coordinator (linked to a Job Zone 5 counsellor occupation)
  - 137 surgical-first-assistant
  - 145 licensed-massage-practitioner
  - 146 expanded-duty-dental-assistant
  - 160 certified-flexible-endoscope-reprocessor
- **Notes only, no flag (4):**
  - 64 attending-emergency-physician
  - 99 histology-specialist
  - 104 cardiology-technician (same-code sibling of 103)
  - 148 central-sterile-technician (same-code sibling of 149)

## Held entries: spot-check (15 of 260, `random.seed(3029311218)`)

I checked held indices 13, 27, 41, 113, 115, 131, 133, 143, 162, 167, 207, 213, 227, 230 and 234 against my own index. All 15 holds are justified.

- **Same name as the occupation after dropping a qualifier (3):**
  - 13 Registered Pharmacist (pharmacists)
  - 27 Registered Radiation Therapist (radiation-therapists)
  - 230 Licensed Physical Therapist Assistant (LPTA) (physical-therapist-assistants)
- **More than one code, confirmed (12):**
  - 41 Music Therapist: 29-1229.00 has "Musical Therapist", a stem variant. It is also the occupation's own name.
  - 113 Surgeon: 29-1022.00, 29-1229.03 and 29-1242.00.
  - 115 Acupuncturist: 29-1299.00.
  - 131 Histotechnologist: 29-2011.00.
  - 133 Medical Technician (Medical Tech): exact under 29-2042.00, 29-2057.00 and 29-2099.00.
  - 143 Nuclear Medicine Technologist (NMT): 29-2031.00.
  - 162 MHW (Mental Health Worker): 21-1023.00 and 31-1133.00.
  - 167 Certified Veterinary Technician (CVT): the short form CVT is also "Cardiovascular Technologist (CVT)" under 29-2031.00. That is an acronym collision, but holding fails closed.
  - 207 CMA (Certified Medical Aide): 31-1131.00 and 31-9092.00.
  - 213 Certified Nurses Aide (CNA): 31-1121.00.
  - 227 Rehabilitation Aide (Rehab Aide): 31-2022.00.
  - 234 Physical Therapy Aide (PTA): 31-2021.00.

## Other observations (no effect on verdicts)

- The proposal-only `ambiguity` sentence "The title shares no word with the occupation title" is wrong for 11 lines: 30, 44, 51, 81, 109, 110, 111, 123, 138, 139 and 144. The proposer's check appears to compare only the part outside the parentheses, without singularising. For example, "Homebirth Midwife" does share "Midwife" with "Midwives". This text does not enter any record.
- Line 46's display name reproduces O\*NET's typo "Intense Care Unit". Line 46 is a conflict anyway, but if a maintainer overrides it, the typo would enter `display_name` as published by O\*NET.

## Limits

- The variant rules are mechanical, and the hand review covered the loose pass and the healthcare abbreviations I could anticipate. Some synonym variants may remain, such as Department/Room, Provider/Giver, or Practitioner/Therapist.
- The "clearly misleading" conflicts (lines 19, 47, 48, 130, 132 and 157) are judgement calls the brief invited. The O\*NET rows themselves are real, and a maintainer may override.
- The review rests on the O\*NET 31.0 tables alone, plus general knowledge of US healthcare credential names (ASCP HT, AACN CCRN, NARM CPM, NBCOT COTA and others) used to explain flags. I did not consult live My Next Move pages.
