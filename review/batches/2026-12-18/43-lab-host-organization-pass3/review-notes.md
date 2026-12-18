# Review notes: batch 43 (lab host organization, pass 3)

Reviewer: independent reviewer agent (reviewer-31, second assignment), 2026-12-18.

- Repository `the local checkout`, branch `overnight/2026-12-18-dataset-batches`.
- HEAD is `442c3560f980cd8f13aa157b47ebf2b3e361429d` (batch 31 applied). That equals every line's `base_commit`.
- This was a read-only review. No record, `dataset/sources.json`, receipt, script, branch or git state was changed. The only files written are `verdicts.jsonl` and this note.
- The working tree shows an uncommitted change to `scripts/apply_reviewed_batch.py`. It is not the reviewer's.

## Summary

- **4 lines, 4 accepted.** Sen Lab → `massachusetts-general-hospital`. SIM Lab → `brigham-and-womens-hospital`. Medoff Lung Immunology Lab → `massachusetts-general-hospital`. Bellono Lab → `harvard-university`.
- **Pages and phrases.** All four cited pages returned HTTP 200 with no redirect and are on the record's own `website_url` host. Each quoted phrase is on its page (straight vs curly apostrophes and whitespace normalized).
- **No joint hosts.** No lab names a second institution as its location or as a co-host. Other institutions appear only as the PI's academic appointment (HMS), PI-level roles (Broad research associate for SIM), collaborators, or a staff bio.
- **Record checks.** Each host record exists. Each target field is null with value_status `not_researched`, which equals `current_status`. `git diff 442c356 -- <record_path>` is empty and `git status` is clean for all four records.
- **Schema and sources.** All four lines validate against `proposals/proposal.schema.json`. `new-sources.json` has 4 entries whose URLs equal the 4 `source.url` values. No key or URL (normalized for `www` and trailing slash) duplicates `dataset/sources.json`, which has 470 entries at HEAD. The SIM key is truncated at 60 characters (`lab-site-mass-general-brigham-surgical-imaging-and-mechatroni`), which is harmless.
- **Bookkeeping.** All four labs were in batch 31's `held.json`: Sen index 20, SIM 85, Medoff 15, Bellono 72.

## Method

1. Reused the batch-31 method and scripts from the reviewer's own scratch folder.
   - Did not read the proposer's `work/` or `labs2/` folders.
   - Fetched every page fresh with `curl -L --max-time 40` and a generic Chrome-on-macOS User-Agent (no contact details).
   - Parsed all pages with `python3 -I` from a separate scripts folder. The extractor keeps visible text, `<title>` and image alt text, and normalizes quotes, dashes, nbsp and whitespace.
2. For each line:
   - Confirmed status, final URL and same-site.
   - Confirmed each quoted phrase is present and read it in context.
   - Read the lab's other pages: Sen home, team and join; Medoff contact and team; Bellono people, research and news. The SIM site is a single page with anchors, read in full.
   - Scanned each page for about 40 institution patterns (hospitals, HMS and Harvard schools, Broad, Dana-Farber, MIT, Boston Children's, BIDMC, Ragon, Wyss, HSCI, HHMI, VA and others) and read every hit in context.
3. Checked the records, host records, git diff and status, schema, and `new-sources.json` against `dataset/sources.json`.

## Line notes

- **Sen Lab.**
  - Contact page: 'The Sen lab is located at the historic Navy Yard campus of MGH in the Charlestown neighborhood of Boston.'
  - Address block: MGH Center for Cancer Research, CNY Building 149, 149 13th Street.
  - This is a clean location statement. HMS is the PI's faculty appointment.
- **SIM Lab.**
  - Welcome text: 'The Surgical Imaging and Mechatronics (SIM) Lab at Brigham and Women's Hospital and Harvard Medical School'.
  - The page's Contact block: SIM Lab, Brigham and Women's Hospital, Radiology Building, 1st Floor, Room 126, 20 Shattuck Street.
  - Hospital recorded per convention (HMS = academic).
  - The PI's 'Research Associate, Broad Institute' is a PI-level role. MGH appears only as the PI's earlier position and in the collaborator list.
- **Medoff Lung Immunology Lab.**
  - The proposer flagged that 'affiliated with' is not a location sentence. I accept it anyway, for three reasons:
    1. It is a lab-level statement, 'The laboratory is affiliated with …', naming the MGH Department of Medicine's Pulmonary and Critical Care division. A host ID records exactly that kind of organizational relationship.
    2. The other three units it names (CIID, the Andrew M. Tager Fibrosis Center, and the Division of Rheumatology, Allergy, and Immunology) are also MGH units.
    3. The lab's own Contact page address block is Charlestown Navy Yard Building 149, MGH's Navy Yard research building. Other MGH labs' own pages name the same building as MGH; for example, the Sen line above gives 'MGH Center for Cancer Research, CNY Building 149'.
  - The batch-22 reviewer read the same evidence the same way.
  - Optional: the applier may add `https://medoff-lab.squarespace.com/contact` ('Medoff Lab Charlestown Navy Yard Building 149') as corroboration. It is not registered and not needed.
- **Bellono Lab.**
  - The only host evidence is the masthead on every page: 'BELLONO LAB' / 'Molecular and Cellular Biology' / 'Harvard University'. It is lab-authored Wix rich text, not a platform tagline, and names the lab's department and university as one block.
  - That is weaker than a sentence. It is the same header pattern accepted for Galloway in batch 31, though Galloway also had an address footer. I accept it because:
    - the masthead is lab-level, not a PI title or logo;
    - the host is the university, so there is little room to misstate a narrower unit;
    - every member email is harvard.edu or fas.harvard.edu, and the People page names neighbouring Harvard MCB labs;
    - no competing host appears anywhere on the site.
  - **Locator:** the proposer's locator is only "Harvard University". It is unambiguous on the cited page (one occurrence, in the masthead), but it does not show the relationship on its own. Suggested `--locator-override` value for the applier:
    `{"harvard-university-bellono-lab": "page header: \"BELLONO LAB\" … \"Molecular and Cellular Biology\" … \"Harvard University\""}`
    The verdict's `checked_locator` carries the same text for the receipt.
- **new-sources.json.** Titles and `source_type` (`official_organization_page`) fit. `checked_on` is 2026-12-18. The reuse line ('Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; no other page text, contact details or media.') matches what is taken.
- **sha256 values.** The proposer's `release_or_version` hashes are of extracted text, so they are not comparable with the whole-file hashes below. Every phrase was present at fetch time.

## Rights notes

- All four sites are third-party with no stated open licence.
- Reviewer copies were kept only in session scratch space. Only sha256 hashes are recorded here.
- No emails, phone numbers or personal details are copied into the verdicts or this note. Building names and street addresses appear only as locator context.
- The dataset reuses one fact per lab (an organization ID) with a short identifying phrase.

## Fetch log (2026-12-18, UTC)

No logins or forms were used, and no site blocked the reviewer.

| copy | record | URL | HTTP | final URL (redirects) | fetched (UTC) | sha256 of reviewer copy |
|---|---|---|---|---|---|---|
| s1 | mass-general-brigham-sen-lab | https://senlab.mgh.harvard.edu/contact/ | 200 | https://senlab.mgh.harvard.edu/contact/ (0) | 2026-12-18T06:27:27Z | `25069a1a3ed8f4fcc6fb4ccfed2f92e5b76ec34cb442e5227aa7c079677ffb49` |
| s2 | mass-general-brigham-surgical-imaging-and-mechatronics-sim-lab | https://simlab.bwh.harvard.edu/ | 200 | https://simlab.bwh.harvard.edu/ (0) | 2026-12-18T06:27:28Z | `9d8223424b5eb1eb0f5894cdc0b3b404c3bcb9568dc183b8bdc804db07f59adb` |
| s3 | mass-general-brigham-medoff-lung-immunology-lab | https://medoff-lab.squarespace.com/ | 200 | https://medoff-lab.squarespace.com/ (0) | 2026-12-18T06:27:28Z | `4b56ab82b47cbd66e3bf151f3422d3d89c4b813ec3313b4c9cebcf77b68f2ed0` |
| s4 | harvard-university-bellono-lab | https://www.bellonolab.com/ | 200 | https://www.bellonolab.com/ (0) | 2026-12-18T06:27:28Z | `66eb2d32f039470fae89d406ce46b9e22b34c825b4fb9291bd8102fe05a744da` |
| s1home | mass-general-brigham-sen-lab | https://senlab.mgh.harvard.edu/ | 200 | https://senlab.mgh.harvard.edu/ (0) | 2026-12-18T06:27:29Z | `37f1f4621772af7399b3fb5b76f8f9026dc04c505a2adfc3b51ae00a435676a1` |
| s1team | mass-general-brigham-sen-lab | https://senlab.mgh.harvard.edu/team/ | 200 | https://senlab.mgh.harvard.edu/team/ (0) | 2026-12-18T06:27:30Z | `f35cd14af7f1a959a0a7d35699fe5d4e7d288dc25ec07738a1bf064941a2f105` |
| s1join | mass-general-brigham-sen-lab | https://senlab.mgh.harvard.edu/join-us/ | 200 | https://senlab.mgh.harvard.edu/join-us/ (0) | 2026-12-18T06:27:31Z | `0fd0b7a91ac62836c191d0e458c8446bf37a74e51319ad9bfde4752734fd41cf` |
| s4people | harvard-university-bellono-lab | https://www.bellonolab.com/people | 200 | https://www.bellonolab.com/people (0) | 2026-12-18T06:27:33Z | `cd5fde1ac774ef3745513aba27df56cf0b3b87669afda75a1fcff40bfd1b5794` |
| s3contact | mass-general-brigham-medoff-lung-immunology-lab | https://medoff-lab.squarespace.com/contact | 200 | https://medoff-lab.squarespace.com/contact (0) | 2026-12-18T06:27:36Z | `85ba0084307765107cce90a09b4df3ddf522efbac97f4d7645cad8c85df51016` |
| s3team | mass-general-brigham-medoff-lung-immunology-lab | https://medoff-lab.squarespace.com/team | 200 | https://medoff-lab.squarespace.com/team (0) | 2026-12-18T06:27:36Z | `4ef8078b75d8df7126e7d503eb3fc5826278b663fb28e0b03b5ed2e7d4c82b23` |
| s4research | harvard-university-bellono-lab | https://www.bellonolab.com/research | 200 | https://www.bellonolab.com/research (0) | 2026-12-18T06:27:37Z | `4eaac0ff0f65e3fdc581d9885f7877e291b3859c75392e04e88bab7d865c25d1` |
| s4news | harvard-university-bellono-lab | https://www.bellonolab.com/projects-6 | 200 | https://www.bellonolab.com/projects-6 (0) | 2026-12-18T06:27:37Z | `bf67d18b01bc8e9ab0742dd113a78e5012913b808c72c78784a9e4d03341a7c4` |
