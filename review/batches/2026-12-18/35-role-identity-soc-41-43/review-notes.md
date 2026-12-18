# Review notes: batch 35, role identity for SOC major groups 41 and 43

**Summary.** Of the 111 proposed role records, I accepted 88, marked 15 as conflict and 8 as duplicate. All 111 source rows exist exactly as cited, with Shown in My Next Move = Y. Every target occupation exists and has the cited code. No id or path collides with an existing record or with any line in batch 34 or 35. The 23 lines I did not accept fall into three groups:
- **Same job under another code (10 conflicts).** The no-other-code claim in `mapping_basis` fails because the same job is listed under another O\*NET-SOC code in a form the proposer's variant rules missed:
  - a spacing or gendered form: Sales Person ↔ Salesperson/Salesman, Warehouse Person ↔ Warehouseman;
  - a stem form: Admissions ↔ Admitting Representative;
  - a status or redundant qualifier: Independent Insurance Agent, Independent Sales Associate → Sales Associate, Product Sales Engineer → Sales Engineer, Casino Cage Cashier → Cage Cashier, Solar Energy Consultant, PSE Sales and Services Associate;
  - a dropped word: City Carrier for City Letter Carrier.
- **Misleading meaning (5 conflicts).**
  - customer-service-manager, as the brief anticipated.
  - sales-trader, a front-office trading job filed under clerks.
  - copy-editor, which the target's own description excludes.
  - gsa-coordinator, whose spelled-out agency name does not fit freight forwarding.
  - news-copy-editor, which is also a stem-form conflict.
- **Duplicates (8).** Five lines are one part of a compound occupation name, one is the gendered occupation name, and two are same-code near-duplicates of another line.

70 accepted lines carry a flag in their reason, listed at the end. One of them is equity-trader. The brief named it as an example of a surprising placement, but I accepted it with a flag because O\*NET files nearly every trader title in that occupation (see Hand-judgment rules).

HEAD moved from bbf4dca to 6551f8b (17 commits) before and during the review. The new commits add no role under any target and change no target code or name; they add an O\*NET-SOC lookup key to every target and batch-44 aliases to some, none of which matches a proposed title, so the base is stale but the accepted lines still apply cleanly (see Source check).

I am an independent reviewer and did not write the proposals; I reviewed them on 2026-12-18. I changed no record, source, receipt, script, git state or branch. The only files I wrote here are `verdicts.jsonl` and this note.

## Result

| Verdict | Count |
|---|---|
| accepted | 88 |
| conflict | 15 |
| duplicate | 8 |
| needs_evidence | 0 |
| rejected | 0 |
| **total** | **111** |

`verdicts.jsonl` has one line per proposal line, in the same order.

### Not accepted

| Line | record_id | Verdict | Other codes | Why |
|---|---|---|---|---|
| 11 | sales-person | conflict | 41-2022.00, 41-3091.00, 41-4011.07, 41-4012.00 | "Salesperson" is under 41-2022.00 and 41-4012.00. "Salesman" is under 41-3091.00, 41-4011.07 and 41-4012.00. |
| 15 | insurance-agent | conflict | 13-1031.00 | "Independent Insurance Agent" (status qualifier) is under 13-1031.00. The title is also the occupation's name without "Sales". |
| 21 | solar-consultant | conflict | 47-4011.01 | "Solar Energy Consultant" is under 47-4011.01 as well as 41-4011.07. |
| 33 | product-sales-engineer | conflict | 41-4011.00 | "Product" adds nothing. The bare "Sales Engineer", also the occupation's name, is under 41-4011.00, and the proposer held it for that reason. |
| 38 | independent-sales-associate | conflict | 13-1199.06, 41-2011.00, 41-2031.00, 41-3021.00, 41-3031.00, 41-3091.00, 41-4011.07 | "Independent" is a status qualifier, and "Sales Associate" is under 7 other codes. The synonym "Independent Sales Representative" was held for multiple codes. |
| 39 | customer-service-manager | conflict | 41-1012.00 | Meaning: the title is generic across retail, call-centre and office work, and "Customer Service Supervisor" is under 41-1012.00 as well as 43-1011.00. |
| 48 | casino-cage-cashier | conflict | 41-2011.00, 41-2012.00 | "Casino" restates the setting. "Cage Cashier" is under 41-2011.00 and 41-2012.00, and "Casino Cashier" is under 41-2012.00. |
| 54 | sales-trader | conflict | 41-3031.00 | Meaning: O\*NET files 25 distinct trader titles under 41-3031.00 and no other trader title under clerks. Brokerage Clerks is order writing and record keeping. |
| 65 | admissions-representative | conflict | 29-2099.08 | The stem form "Admitting Representative" is under 29-2099.08 as well. In colleges the same words mean an admissions counselor (21-1012.00). |
| 69 | warehouse-person | conflict | 53-7062.00, 53-7065.00 | "Warehouseman" and "Warehouse Worker" are under 53-7062.00 and 53-7065.00. This is a material-moving job, not order clerk work, as the brief anticipated. |
| 76 | gsa-coordinator | conflict | – | Meaning: the display name spells out General Services Administration, a federal agency. Freight Forwarders covers rates, routing and cargo rules, and in air cargo "GSA" usually means General Sales Agent. |
| 85 | sales-and-service-associate | conflict | 43-5071.00 | "PSE Sales and Services Associate" (PSE is a USPS non-career status) is under 43-5071.00. |
| 86 | city-letter-carrier | conflict | 43-5051.00 | "City Carrier" is under 43-5051.00 as well as 43-5052.00. The plain same-code "Letter Carrier" (My Next Move = Y), which the proposer held as a spelling variant, is the better record. |
| 108 | copy-editor | conflict | 27-3041.00 | 43-9081.00's own description says it "Excludes workers whose primary duty is editing copy". "Newspaper Copy Editor" is under 27-3041.00 Editors and is already a role. |
| 109 | news-copy-editor | conflict | 27-3041.00 | Stem form of the existing role newspaper-copy-editor (27-3041.00), and outside the definition of 43-9081.00. |
| 10 | parts-salesman | duplicate | – | The gendered form of the occupation's own name, Parts Salespersons. |
| 26 | artist-s-model | duplicate | – | A stem variant (Art/Artist) of line 25, art-model, in the same code. Keep art-model. |
| 41 | 411-directory-assistance-operator | duplicate | – | "411" restates directory assistance, so this is line 42 in the same code. Keep directory-assistance-operator. |
| 44 | billing-clerk | duplicate | – | One part of "Billing and Posting Clerks". |
| 50 | payroll-clerk | duplicate | – | One part of "Payroll and Timekeeping Clerks". |
| 89 | receiving-clerk | duplicate | – | One part of "Shipping, Receiving, and Inventory Clerks". |
| 90 | shipping-clerk | duplicate | – | One part of "Shipping, Receiving, and Inventory Clerks". |
| 94 | legal-administrative-assistant | duplicate | – | One part of "Legal Secretaries and Administrative Assistants". |

## Source check

- **Archive.** I copied it with scp, read-only, from `<research-cluster>/onet/31.0/db_31_0_text.zip` to `<scratch>/reviewer-3435/archive/db_31_0_text.zip`. Nothing was written on the cluster and no job was submitted.
- **Hash.** The sha256 I computed locally, and with `sha256sum` on the cluster, is `6883548adf5fde64cf6f801b35d15519c9225f2732c3cab0e281c652d16b23a9`. It matches the brief, `archive_sha256` in `dataset/evidence/onet-31.0/index.json`, and the hash quoted in every proposal's `release_or_version`.
- **Tables.** I extracted the archive to `<scratch>/reviewer-3435/onet/db_31_0_text/` and read each table tab-separated with `csv.QUOTE_NONE`:
  - `Sample of Reported Titles.txt`: 8,189 rows.
  - `Job Titles.txt`: 54,269 rows. I used both the Job Title and the Short Title columns.
  - `Occupation Data.txt`: 1,016 rows. I used both titles and descriptions.
- **Code.** My code is in `<scratch>/reviewer-3435/scripts/`, and all of it runs with `python3 -I`:
  - `norm.py`, the normaliser and index.
  - `mech.py`, the mechanical checks.
  - `loose.py`, the stemmer and synonym scans.
  - `ident.py`, the identity scan.
  - `q.py`, a grep helper.
  - `claims.py`, which re-verifies every title-to-code statement in the reasons.
  - `held_check.py`, the held spot-check.
  - `decisions.py` and `verdicts.py`, the verdict table and writer.

  I did not read the proposer's `scratchpad/work/`, `scratchpad/onet31/` or any other reviewer's folder.
- **Rights.** `dataset/sources.json` → `onet-31` records the O\*NET 31.0 Database (USDOL/ETA) under CC BY 4.0, with required attribution and a pointer to https://www.onetcenter.org/license_db.html. Every proposal reuses only the reported title text and the O\*NET-SOC code, with `reuse_basis` "CC BY 4.0 with O\*NET attribution; title text and code only". The source URL is the official O\*NET download. The rights check passed for all 111 lines.
- **Base.** All lines have `base_commit` bbf4dcac29c73ad8f5f71c36201035699aba3827. HEAD of `overnight/2026-12-18-dataset-batches` moved twice during the review. It was cf0604e at the first re-check, then 871f073, and it was 6551f8b9f37ffad88b9ae4b0468a531748f0dd44 at my last check. That is 17 commits after the base. The ones that touch occupations or roles are:
  - e0cbaa4, which adds an O\*NET-SOC `external_ids` key to all 1,016 occupations.
  - 7bea346, which adds 136 roles for SOC 29 and 31.
  - 55fe52a and ec25c00, which add batch-44 O\*NET alternate-title aliases to 160 occupations.

  The rest add organization fields, careers routes, lab hosts, technology vendors and ability task contexts.
- **Re-checked at 6551f8b.**
  - The only `roles/` paths changed are the 136 new SOC 29/31 roles. None sits under any of this batch's 60 targets.
  - For every target, the code, display name and entity_id are unchanged.
  - 13 of this batch's targets gained batch-44 aliases. I compared every added alias with every proposed title under the same target, using my normalised keys. None equals a proposed title or is a variant of one. The aliases added (for example Fire Inspector, Private Detective, Railroad Police, Crossing Guard, Lifeguard, Meter Reader, Legal Secretary, Executive Administrative Assistant) are the sibling parts of the compound names. That supports treating the exact-part lines marked duplicate here as alias candidates, not roles.
  - There are 3,009 ids, and none collides with a proposed id. None of the `record_path` files or directories exists.
  - Re-running the identity scan against the 755 roles now present gives the same result.
- **Effect.** `base_commit` is no longer HEAD. The accepted lines still apply cleanly, but an applier should record the new base and re-check HEAD again.

## Method (per line)

1. **Exact row.** The locator must be `<code> | <title>`, and `<code>\t<title>` must exist in Sample of Reported Titles.txt with Shown in My Next Move = Y. `display_name` must equal the locator title. All 111 passed.
2. **Target.** `dataset/records/occupations/<target_id>/record.json` must exist, with `facts.classification.value.code` equal to the locator code. The line must have `new_record: true` and exactly one `role_of` relation. All 111 passed.
3. **Shape.** All 111 passed these checks:
   - `record_id` is my slug of the base title: the parenthetical is dropped, and each run of non-alphanumerics becomes a hyphen. For example, "Artist's Model" becomes `artist-s-model` and "411 Directory…" becomes `411-directory-…`.
   - `record_path` is `…/occupations/<target>/roles/<record_id>/record.json`.
   - `mapping_basis` is the exact house sentence, with the right code.
   - The url, hash, `reuse_basis` and the field, kind and family values are correct.
4. **Strict other-code scan.** This is the same index and normaliser as in batch 34's notes:
   - three forms per title;
   - abbreviations expanded, including Rep, Admin, Op, CBX, SSA, SWEX and GSA;
   - fused words split (Salesman, Counterperson);
   - gendered words collapsed (man, woman, person);
   - plurals singularised;
   - word, compact and bag keys, each also computed with the listed leading qualifiers dropped.

   This pass found other-code hits for two lines, 11 sales-person and 69 warehouse-person.
5. **Loose scans, judged by hand.** I ran a crude stemmer, a one-word containment scan in both directions, and head-noun synonym swaps (Manager/Supervisor, Representative/Agent/Associate, Clerk/Assistant). I followed up with targeted greps. Together they produced the other conflicts. Each title-to-code statement in a reason was then re-verified with `claims.py`.
6. **Identity and collisions.**
   - No `record_id` equals any id under `dataset/records`, any id in `dataset/records.jsonl`, any of the 1,232 new-record ids proposed in the other 2026-12-18 batches, or any id in batch 34.
   - Display names were compared against occupation-name parts (with the shared head noun or qualifier distributed), against every existing role and against the other lines.
   - No existing role sits under any of the 60 targets.
   - Existing roles touched by these titles:
     - newspaper-copy-editor (27-3041.00), for lines 108 and 109.
     - legal-assistant (23-2011.00), a flag on line 96.
     - development-engineer (17-2041.00), a different job from line 32.

## Hand-judgment rules I applied

- **One part of a compound occupation name is a duplicate.** This brief lists it as an identity failure. That departs from batch 23, which accepted such parts with a flag. I applied it only to exact parts: Billing Clerk, Payroll Clerk, Receiving Clerk, Shipping Clerk and Legal Administrative Assistant ("Legal" distributes over both nouns). Titles that swap a synonym or drop a word are accepted with a near-occupation flag. Examples: Executive Assistant for Executive Administrative Assistant, Real Estate Agent, Data Entry Clerk and Telecommunicator.
- **Status and redundant qualifiers.**
  - "Independent" and "PSE" are status qualifiers, like Licensed.
  - "Casino" before Cage Cashier, "Product" before Sales Engineer and "Energy" in Solar Energy Consultant are redundant: removing them leaves the same job.
  - Domain qualifiers that change the job stay distinct: Bank Teller, Mortgage Loan Processor, Meat Department Manager, Legal Office Support Assistant and Commercial Solar Sales Consultant.
- **Level splits are not variants.** Realtor Associate (salesperson level) and Managing Broker (broker level) differ from the bare Realtor and Broker, which were held as multi-code. They carry flags.
- **Equity Trader is accepted, departing from the brief's example.** The target 41-3031.00 is described as "Buy and sell securities or commodities in investment and trading firms…". O\*NET files 25 distinct trader titles there, including Securities, Stock, Equities, Proprietary, Quantitative, Day and Bond Trader. Only three trader titles appear elsewhere (two financial-specialist codes and one teller title). The occupation's name, "Sales Agents", may surprise a job seeker, but the link matches the source and is not misleading. I flagged it, and a maintainer may still hold it.

  For the same reason I gave sales-trader a conflict: it is the one trader title placed under a clerk occupation.
- **Meaning conflicts.** I gave a meaning conflict where the single placement contradicts the dominant job-market meaning or the target's own description. That applied to customer-service-manager, sales-trader, gsa-coordinator, copy-editor and news-copy-editor. warehouse-person also fails on meaning, but its verdict rests on the gendered variant.

  I flagged mixed-meaning titles instead of rejecting them: communications-officer (public-safety dispatch or public relations), rental-agent (counter or apartment leasing), fluid-operator and key-operator.

## Held entries: spot-check (16 of 178, `random.seed(2026121835)`)

Indices checked: 23, 42, 46, 62, 74, 85, 89, 95, 103, 107, 115, 121, 140, 156, 158, 169. I recomputed each against my own index. All 16 rows exist with My Next Move = Y and the stated occupation. 15 of the 16 holds are justified, and one is not:

- **Multiple codes, confirmed (12).**
  - Travel Agent: "Corporate Travel Agent" under 43-4181.00, with the listed qualifier Corporate.
  - Sales Engineer: 41-4011.00.
  - Independent Sales Representative: 41-3091.00, 41-4012.00 and 41-9041.00.
  - Cage Cashier: 41-2011.00 and 41-2012.00.
  - Clerk: 43-5051.00, 43-9061.00 and others.
  - Front Desk Agent: 39-6012.00 and 43-6013.00.
  - Registration Clerk: 43-4121.00 and 43-4171.00.
  - Member Service Representative: 41-3091.00, 43-3071.00 and 43-4051.00.
  - Warehouse Clerk: 43-3061.00, 53-7062.00 and 53-7065.00.
  - Production Planner: 13-1081.00 and 51-9199.00.
  - Data Transcriber: 31-9094.00, 43-9022.00 and 43-9199.00.
  - Postal Clerk: 43-5051.00.
- **The occupation or one part of its name, confirmed (3).** Correspondence Clerk, Receptionist and Courier.
- **Not justified on its stated reason (1).** Keyboard Specialist (43-9022.00) was held as multi-code, listing 27-2042.00 and 51-5111.00. My index finds the title, and every variant of it, only under 43-9022.00. The other codes hold unrelated titles: Keyboardist and Keyboard Player (musicians) and Keyboarder (prepress). The hold is wrong, and the title is a candidate for a later batch.
- **Minor inaccuracy that does not change the hold.** For Postal Clerk, the proposer's code list adds 43-3021.00 and 43-3031.00. These do not match in my index. The hold stands on 43-5051.00.

## Accepted lines carrying flags (70)

The text of each flag is in that line's `reason`.

- **Near the occupation itself (20).** These are a part of the occupation name plus a word, a synonym swap, the plain-language name, or a same-code synonym pair. A maintainer may prefer an occupation alias for some of them.
  - Sales: 12 advertising-representative, 13 advertising-sales-representative, 22 solar-sales-consultant, 23 in-store-demonstrator, 24 product-demonstrator, 27 figure-model, 29 real-estate-agent, 30 real-estate-salesperson.
  - Office: 52 purchasing-clerk, 53 bank-teller, 56 correspondence-coordinator, 57 correspondence-representative, 59 town-clerk, 68 new-accounts-representative, 79 public-safety-dispatcher, 80 telecommunicator, 83 water-meter-reader, 93 executive-assistant, 99 data-entry-clerk, 100 data-entry-operator.
- **Very generic (8).** 3 sales-leader, 14 media-consultant, 18 destination-specialist, 20 national-sales-executive, 63 eligibility-specialist, 75 logistics-service-representative, 97 unit-support-representative, 104 office-services-specialist.
- **Mixed meaning, licence or confusable (10).**
  - 5 rental-agent.
  - 16 insurance-broker (licence, as the occupation requires).
  - 17 equity-trader (named in the brief; kept on the evidence above).
  - 28 managing-broker (broker licence level).
  - 31 realtor-associate ("Realtor" is an NAR membership trademark, not a licence).
  - 58 dispute-resolution-analyst.
  - 78 communications-officer.
  - 91 fluid-operator.
  - 96 legal-practice-assistant (confusable with the existing role legal-assistant under 23-2011.00).
  - 107 key-operator.
- **Surprising, partial or level placement, or a synonym under another code (32).**
  - Supervisor, coach and trainer levels: 1 meat-department-manager, 2 reservations-supervisor, 36 direct-sales-coach, 37 door-to-door-sales-trainer.
  - Synonyms filed elsewhere: 4 slot-attendant, 6 rental-sales-representative, 9 parts-counterperson, 19 travel-counselor, 35 telesales-representative, 46 pre-audit-clerk, 49 payroll-assistant, 51 payroll-coordinator, 55 trading-assistant, 60 commercial-credit-reviewer, 66 loan-assistant, 67 mortgage-loan-processor, 71 reservation-agent, 73 air-export-specialist, 84 water-use-inspector, 87 automation-clerk, 88 production-scheduler, 95 legal-office-support-assistant, 102 claims-technician, 103 underwriting-assistant.
  - Engineering titles in sales: 32 business-development-engineer, 34 technical-marketing-engineer.
  - Dated or unusual titles: 7 video-clerk, 40 cbx-operator, 92 temperature-taker, 101 electronic-console-display-operator.
  - Possibly 15-2011.00 actuarial work: 110 actuarial-assistant, 111 actuarial-technician.

The 18 plain accepted lines are 8, 25, 42, 43, 45, 47, 61, 62, 64, 70, 72, 74, 77, 81, 82, 98, 105 and 106.

## Other observations

- **The proposer's "spelling variant" holds sometimes keep the qualified form and hold the plain one.** In this batch it kept City Letter Carrier and held Letter Carrier, and kept Reservation Agent and held Reservations Agent. The first choice is backwards, and the qualified form also fails on "City Carrier".
- **Several proposals add a weak or status qualifier to a title the proposer itself held as multi-code.** Examples are Product Sales Engineer (Sales Engineer held), Casino Cage Cashier (Cage Cashier held) and Independent Sales Associate (Independent Sales Representative held). The proposer's variant rules do not strip such qualifiers before checking other codes, so the pattern may recur in later batches.

## Limits

- The variant rules are mechanical. The qualifier, redundancy and compound-part judgments above are mine. The loose scans and hand review reduce the risk of missed variants but do not remove it.
- The review rests on the O\*NET 31.0 tables alone, as the batch claims. I did not consult My Next Move or O\*NET OnLine; I used the Shown in My Next Move column instead. My meaning judgments are about everyday job-market usage, and a maintainer may override them.
