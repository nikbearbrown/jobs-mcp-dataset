# Review notes: batch 51, organization `external_ids` (scheme `wikidata`)

Reviewed 2026-12-18 by an independent reviewer agent that did not write the proposals. I did not open the proposer's working folders or copies. I copied the ROR dump myself, fetched every Wikidata entity myself, wrote my own checking code in my own folder, and ran it with `python3 -I`. Verdicts are in `verdicts.jsonl` in this folder, one line per proposal, in the same order. This review changed no dataset records, sources, receipts, scripts or git state, and wrote nothing on the cluster.

## Result

| Verdict | Count |
|---|---|
| accepted | 33 |
| needs_more_evidence | 0 |
| conflict | 0 |
| rejected | 0 |
| duplicate | 0 |

All 33 lines are accepted, and the batch's 10 holds are correct.
- **Two-way link.** ROR v2.15 lists the proposed QID for the record's ROR ID. The Wikidata entity's P6782 points back to that ROR ID, at normal rank. No entity is a redirect.
- **Same organization.** Each entity is the organization the record describes, not its parent, a unit, or a hospital in place of a system.
- **No wikidata item yet.** No record has one, and no QID is used twice.

## What I fetched

All times UTC on 2026-12-18. Copies are in `<scratch>/reviewer-5051/`.

- **ROR v2.15.** At 06:45:02 I ran `scp <research-cluster>/jobs/academic-jobs/data-sets/ror/raw/v2.15-2026-10-20-ror-data.zip`. The zip is 39,263,398 bytes with sha256 `7a7bf58d5ac18436ed98daf5da906913761d54869edf86d405e51966609dd133`. That equals the line in `raw/SHA256SUMS` on the cluster, which I also copied by scp, and the prefix in the proposals. The cluster README names https://zenodo.org/records/23500708 as the origin, and the release as CC0 1.0 with GeoNames location fields under CC BY 4.0. Member `v2.15-2026-10-20-ror-data.json` has sha256 `16b2ec951d498848bf44f6a53e17fdacbcbba22b7b0d921d93a829e5d36b9930` and 146,716 records. On the cluster I only ran read-only `ls` and `cat`: no jobs, no writes.
- **Wikidata.** I fetched `https://www.wikidata.org/wiki/Special:EntityData/<QID>.json` for the 33 proposed QIDs, plus Q5676556 (see Harvard below), between 06:47:17 and 06:48:05. I paced the requests about 1.1 s apart with a generic browser User-Agent. All 34 returned HTTP 200 with no redirect. In each response the `entities` key equals the requested QID. The per-entity sha256 values are in `dl-wd/log.tsv` in my folder.
- **Website checks** for identity, where the record's site and the Wikidata P856 differ:
  - `https://mitibmwatsonailab.mit.edu/` redirected to `https://mitibm.mit.edu/` (06:49:00). That page calls itself "MIT-IBM Computing Research Lab".
  - `http://civicyouth.org/` redirected to `https://circle.tufts.edu/` (06:49:15).

## Per-line values seen

The ROR column is the record's ROR ID, which is already in its `external_ids`. "ROR wikidata all" is the full wikidata list in that ROR record.

| Record | ROR | ROR wikidata all | Proposed | Wikidata label (en) | P6782 | Entity modified |
|---|---|---|---|---|---|---|
| allen-institute-for-ai | 05w520734 | Q16002567 | Q16002567 | Allen Institute for Artificial Intelligence | 05w520734 | 2026-12-15 |
| beth-israel-deaconess-medical-center | 04drvxt59 | Q4897536 | Q4897536 | Beth Israel Deaconess Medical Center | 04drvxt59 | 2026-05-25 |
| boston-childrens-hospital | 00dvg7y05 | Q1000479 | Q1000479 | Boston Children's Hospital | 00dvg7y05 | 2026-11-12 |
| boston-college | 02n2fzt79 | Q49118 | Q49118 | Boston College | 02n2fzt79 | 2026-11-16 |
| boston-university | 05qwgg493 | Q49110 | Q49110 | Boston University | 05qwgg493 | 2026-12-12 |
| brandeis-university | 05abbep66 | Q49119 | Q49119 | Brandeis University | 05abbep66 | 2026-11-14 |
| brigham-and-womens-hospital | 04b6nzv94 | Q2900977 | Q2900977 | Brigham and Women's Hospital | 04b6nzv94 | 2026-12-03 |
| broad | 05a0ya142 | Q4971893 | Q4971893 | Broad Institute | 05a0ya142 | 2026-11-22 |
| bu-ctsi | 04hs54263 | Q137204543 | Q137204543 | Clinical and Translational Science Institute | 04hs54263 | 2025-12-03 |
| dana-farber-cancer-institute | 02jzgtq86 | Q1159198 | Q1159198 | Dana–Farber Cancer Institute | 02jzgtq86 | 2026-11-12 |
| draper | 04378d909 | Q2876029 | Q2876029 | Charles Stark Draper Laboratory | 04378d909 | 2026-10-09 |
| form-energy | 03g6yjn97 | Q107803062 | Q107803062 | Form Energy | 03g6yjn97 | 2026-06-02 |
| harvard-university | 03vek6s52 | Q13371, Q5676556 | Q13371 | Harvard University | 03vek6s52 | 2026-12-17 |
| joslin-diabetes-center | 0280a3n32 | Q1708743 | Q1708743 | Joslin Diabetes Center | 0280a3n32 | 2026-12-10 |
| lincoln-institute | 04k5gs878 | Q16932836 | Q16932836 | Lincoln Institute of Land Policy | 04k5gs878 | 2026-09-05 |
| mass-eye-and-ear | 04g3dn724 | Q6784269 | Q6784269 | Massachusetts Eye and Ear Infirmary | 04g3dn724 | 2026-10-25 |
| mass-general-brigham | 04py2rh25 | Q7140719 | Q7140719 | Mass General Brigham | 04py2rh25 | 2026-11-12 |
| massachusetts-general-hospital | 002pd6e78 | Q126412 | Q126412 | Massachusetts General Hospital | 002pd6e78 | 2026-11-02 |
| mit | 042nb2s44 | Q49108 | Q49108 | Massachusetts Institute of Technology | 042nb2s44 | 2026-12-17 |
| mit-csail | 01e85r662 | Q1354917 | Q1354917 | MIT Computer Science and Artificial Intelligence Laboratory | 01e85r662 | 2026-12-15 |
| mit-hst | 00jjeh629 | Q5676651 | Q5676651 | Harvard–MIT Division of Health Sciences and Technology | 00jjeh629 | 2026-04-06 |
| mit-ibm-lab | 02thp0973 | Q117720866 | Q117720866 | MIT-IBM Watson AI Lab | 02thp0973 | 2026-10-20 |
| mit-lincoln-lab | 022z6jk58 | Q3138607 | Q3138607 | MIT Lincoln Laboratory | 022z6jk58 | 2026-07-10 |
| mit-mcgovern | 05ymca674 | Q6801414 | Q6801414 | McGovern Institute for Brain Research | 05ymca674 | 2026-11-17 |
| nber | 04grmx538 | Q475424 | Q475424 | National Bureau of Economic Research | 04grmx538 | 2026-11-23 |
| northeastern-university | 04t5xt781 | Q37548 | Q37548 | Northeastern University | 04t5xt781 | 2026-11-24 |
| ragon | 053r20n13 | Q7185824 | Q7185824 | Phillip T. and Susan M. Ragon Institute | 053r20n13 | 2026-08-27 |
| tufts-circle | 04z7vxy66 | Q63414779 | Q63414779 | CIRCLE (The Center for Information and Research on Civic Learning and Engagement) | 04z7vxy66 | 2026-10-20 |
| tufts-university | 05wvpxv85 | Q49120 | Q49120 | Tufts University | 05wvpxv85 | 2026-12-04 |
| umass-boston | 04ydmy275 | Q15144 | Q15144 | University of Massachusetts Boston | 04ydmy275 | 2026-11-13 |
| us-bureau-of-labor-statistics | 03z2d7y96 | Q2928428 | Q2928428 | Bureau of Labor Statistics | 03z2d7y96 | 2026-11-24 |
| whitehead | 04vqm6w82 | Q825987 | Q825987 | Whitehead Institute | 04vqm6w82 | 2026-11-02 |
| wyss | 008cfmj78 | Q8040597 | Q8040597 | Wyss Institute for Biologically Inspired Engineering | 008cfmj78 | 2026-09-08 |

## Checks

1. **Target state.** I checked at the proposals' `base_commit` `9f6cc3c` and again at HEAD. HEAD moved during my review, to `6551f8b` at my last check. Two commits in between (`a220fc6`, `6551f8b`) added headquarters areas to healthcare records, including joslin-diabetes-center and mass-general-brigham. They did not touch `external_ids`.
   - For all 33 records, `external_ids` equals `current_value` exactly, and `value_status.external_ids` is `populated`.
   - No record has a `wikidata` item. No record anywhere in `dataset/records` has one.
   - None of the 33 target files had uncommitted edits at my last check.
2. **Coverage.** The dataset has exactly 43 records with a ROR ID: the 33 proposals plus the 10 holds. The batch misses none and adds none.
3. **Forward link (ROR → Wikidata).** For every line, the ROR record (status `active`) has an `external_ids` entry of type `wikidata`, and the proposed QID is in its `all` list. Each list has one QID, except Harvard.
4. **Back link (Wikidata → ROR).**
   - The entity's P6782 equals the record's ROR ID for every line. Each entity has exactly one P6782 value, at normal rank, and none is deprecated.
   - No entity is a redirect, and none has P576 (dissolved) or P1366 (replaced by).
   - Labels and modified dates match the proposal locators. The entity modified date shows when the entity was last edited, so any edit after the 2026-12-18 read changes that date but not the link checked here.
5. **Identity.** I compared each entity with the record's display name, type and website, using the entity's P31, P749, P361, P856 and description:
   - **Parent vs unit.** The lab and institute entities are the units, part of or child of MIT, Harvard, Tufts or BU, not the parent university. These are CSAIL, Lincoln Lab, McGovern, HST, CIRCLE, Wyss, BU CTSI and the MIT-IBM lab. The university entities are the universities.
   - **Hospital vs system.** MGH (Q126412) and the Brigham (Q2900977) are hospital entities whose parent is Q7140719. Mass General Brigham is Q7140719 itself, the system. BIDMC is the hospital entity, not the Beth Israel Lahey system.
   - **Campus vs system.** UMass Boston (Q15144) is the campus entity; its parent and part-of is Q1061122, the UMass system.
   - **Namesakes.** Ai2 (Q16002567, allenai.org) is not the Allen Institute.
   - **Website.** P856 equals the record's website, or the same host, for 29 lines. The exceptions:
     - MIT: `mit.edu` against `web.mit.edu`, the same institution.
     - mit-ibm-lab: an old domain that redirects to the record's site.
     - tufts-circle: an old domain that redirects to the record's site.
     - Wyss: the entity has no P856. Its label, its description ("cross-disciplinary research institute at Harvard University"), its P361 to Harvard and its P6782 all agree.
6. **Shape.** `scripts/check_proposals.py` passes on the batch. I simulated the applier's `append` mode in memory with source `ror-v2-15`, and all 33 resulting records validate against `dataset/record.schema.json`. `wikidata` is in the organization `external_ids` scheme enum, and a bad scheme fails the same validator. Nothing was written.

## Lines worth a note (all accepted)

- **harvard-university.** ROR lists two QIDs for 03vek6s52: Q13371 (marked preferred) and Q5676556. Q5676556 is "Harvard T.H. Chan School of Public Health". It has no P6782, and its parent and part-of is Q13371. This is an upstream ROR error. The proposal takes only Q13371, which is correct, and its locator states both QIDs honestly.
- **mit-ibm-lab.** The Wikidata label is the lab's former name, "MIT-IBM Watson AI Lab". Its P856, `mitibmwatsonailab.mit.edu`, now redirects to `mitibm.mit.edu`, the record's site. That site and ROR both use the current name, "MIT-IBM Computing Research Lab". It is the same lab, renamed. The Wikidata label is stale; the entity is the right one.
- **bu-ctsi.** A thin entity with a generic label, "Clinical and Translational Science Institute", and no enwiki article; it was last edited 2025-12-03. Its P856 is exactly `https://www.bu.edu/ctsi/`, the record's site, and ROR gives Boston University as the parent. It is BU's CTSI, not a CTSI at another institution.
- **ragon** and **mass-eye-and-ear.** The Wikidata labels are the formal or older names: "Phillip T. and Susan M. Ragon Institute" and "Massachusetts Eye and Ear Infirmary". The websites are the same as the records'.

## Holds

I checked all 10 holds in ROR v2.15, not just 4: boston-dynamics, commonwealth-fusion-systems, forsyth, hebrew-seniorlife, massbudget, massinc, mgh-csb, mit-isn, mit-jwafs and mit-media-lab. Each record's ROR ID is present in the dump with status `active`, and its `external_ids` has no `wikidata` entry. The hold reason is accurate.

Some of these organizations probably have Wikidata entities. Finding them would mean starting from Wikidata (P6782 → ROR), which is a different chain with a different source. This batch's rule needs ROR to list the QID, so the holds are right under that rule.

## Source and reuse questions

- **Does the `ror-v2-15` reuse line allow a crosswalk?** The line reads "ROR release CC0 1.0. Identity and website comparison only; GeoNames location fields are not republished."
  - The QID comes from ROR's own `external_ids`, which is CC0, so republishing it is legally unrestricted. It is identity data, and it is not a GeoNames field.
  - The dataset already republishes ROR IDs under this same line, so a ROR-listed identity crosswalk is within its spirit.
  - The wording "comparison only" is narrower than what this batch does: it publishes a value taken from ROR.
  - I recommend widening the line, as was just done for five hospital homepage sources in `871f073`. For example: "ROR release CC0 1.0. Identity and website comparison, and identifier crosswalks taken from ROR external_ids (Wikidata QIDs); GeoNames location fields are not republished."
  - This is not a blocker for the verdicts.
- **Should Wikidata be registered as a separate source?** Not for these lines as applied today.
  - The identifier is carried by the ROR v2.15 row, which is pinned, hashed and CC0.
  - The Wikidata read is a live, changing check of the back link.
  - The applier attaches one source per line, so any evidence written into a record will carry `source_id: ror-v2-15`. A reader who follows it lands on Zenodo, not Wikidata.
  - If the maintainers want the P6782 back link itself to be published evidence, register a source such as `wikidata-entitydata`, with URL `https://www.wikidata.org/wiki/Special:EntityData/`, licence CC0 1.0, and reuse "QID and P6782 (ROR ID) back-link only; labels and descriptions not republished". Then add it as a second evidence item. The current script needs a manual step or an extension for that.

## For the applier

1. **Apply mode and order.** Use `--mode append` with source `ror-v2-15`; the proposal URL matches exactly one registry entry. `verdicts.jsonl` has the same order and record_ids as `proposals.jsonl`.
2. **Locators.** I recommend a ROR-only override, so that the evidence under `source_id: ror-v2-15` says only what ROR says. For example: `ROR v2.15 record https://ror.org/05w520734: external_ids type wikidata, all [Q16002567]`, and for Harvard `... all [Q13371, Q5676556], preferred Q13371`.
   - The receipt still records the full checked locator from `verdicts.jsonl`, which includes the Wikidata back-link values.
   - If you keep the proposal locators unchanged, the Wikidata part of each locator is accurate as of 2026-12-18. It is simply sourced outside `ror-v2-15`.
3. **Versioned copy.** The project's data-versions rule is that every download gets a versioned copy. The ROR zip already has one, with matching hash. The 2026-12-18 Wikidata entity reads have none. If the receipt is meant to be reproducible, add a dated copy of the 33 entity JSONs. A `<research-cluster>/wikidata/` folder exists on the cluster; I did not look inside it or write to it.
4. **Upstream fix (optional).** Q5676556 is wrongly listed on Harvard's ROR record. It could be reported to ROR's curation queue. Nothing in this dataset needs to change.
