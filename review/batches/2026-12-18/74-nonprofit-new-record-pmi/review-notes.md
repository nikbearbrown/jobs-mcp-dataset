# Review notes: batches 74, 74b, 74c, 74e and 74d (Project Management Institute)

Reviewed 2026-12-18 by an independent reviewer agent that did not write the proposals. I did not open the proposer's scratch folder. I fetched the IRS files and read the pmi.org pages again myself, wrote my own checking code in my own folder, and ran it with `python3 -I`. Each of the five folders has its own `verdicts.jsonl` (one line, same order as `proposals.jsonl`) and its own `review-notes.md`. This file holds the shared fetch log and the identity check. This review changed no records, sources, receipts, scripts, proposals or git state.

## Result

| Batch | Field | Value | Verdict | Change before apply |
|---|---|---|---|---|
| 74 | new nonprofit record | display_name "Project Management Institute", website_url https://www.pmi.org/ | accepted | none (optional locator override adds the canonical URL) |
| 74b | legal_name | Project Management Institute, Inc. | accepted | none (optional override adds definition 2.5) |
| 74c | subtype_details.tax_classification | 501(c)(6) | accepted | widen the new `irs-eo-bmf-pa` reuse line, or override the locator |
| 74e | subtype_details.registration_id | 231887442 | accepted | same reuse-line widening; apply after 74c |
| 74d | facts.issuer_organization_id (CAPM) | project-management-institute | accepted | **locator override**: the breadcrumb quote has an extra word |

Apply in this order: 74, 74b, 74c, 74e, 74d. I dry-ran all five in that order on a scratch copy of HEAD 5a18526 (details below), and the dataset check passed.

**Identity tie, in short.** I judge it strong enough, but for a stronger reason than the proposal gives. The name alone does not single out the IRS row: across the whole IRS file, four EINs have the NAME `PROJECT MANAGEMENT INSTITUTE INC`. What settles it is this. EIN 231887442 is the only parent of group exemption 3735, and that group holds 122 subordinate chapter rows across 43 states. It is also the only one of the four that is a corporation and the only one in Pennsylvania. PMI's own pages put its legal entity in Pennsylvania: the Terms choose Pennsylvania law, and the privacy notice gives "Project Management Institute, Inc." a postal address in Newtown Square, PA.

## How I fetched

- **IRS files.** I used `curl` with a generic desktop Chrome User-Agent and no contact details in any header.
  - `eo_pa.csv` and `eo-info.pdf` went into a new, empty folder: `<scratch>/reviewer-74/dl/`.
  - My scripts are in `<scratch>/reviewer-74/bin/`.
  - My CSV reader keeps only EIN, NAME, CITY, GROUP, SUBSECTION, AFFILIATION, CLASSIFICATION, ORGANIZATION and STATUS (plus STATE for the US-wide pass). It never prints or stores ICO or STREET.
- **US-wide pass.** I streamed the four regional IRS files (`eo1.csv` to `eo4.csv`) through the same kind of filter without saving them. The filter kept only rows whose NAME contains PROJECT MANAGEMENT INSTITUTE or whose GROUP is 3735. The kept rows are in `<scratch>/reviewer-74/national-hits.tsv`, allowed columns only.
- **pmi.org.** curl gets HTTP 403 from all three cited URLs.
  - The 403 body is a Cloudflare-served page titled "Error | PMI" that says "Something unexpected happened". It is not an interactive challenge: there is no "Just a moment" text, no Turnstile and no CAPTCHA. It does load Cloudflare's passive `/cdn-cgi/challenge-platform/scripts/jsd/main.js` detection script, as the browser pages do.
  - I read the pages in the built-in browser, in my own new tabs (tab-3, then tab-4), read only: no clicks, logins, forms or cookie-banner answers. I read text and metadata with page scripts that only read. No page showed a CAPTCHA or human check.
  - I did not touch the tab named "seed" (it stayed on arista.com), and I closed both of my tabs.
- **Not fetched.** sec.gov.

All times are UTC on 2026-12-18; 09:45 UTC is 04:45 EST.

| Source | Status | Time | Notes |
|---|---|---|---|
| https://www.irs.gov/pub/irs-soi/eo_pa.csv | 200 | 09:45:33 | 14,520,162 bytes; **Last-Modified Mon, 07 Dec 2026 05:12:44 GMT**; sha256 `c0b6625ee4c2f5e397f694541777e9737036aae466c81ded3bbabf5ab6080ddd`. This matches the proposals (`c0b6625e…6080ddd`). 28 columns, 82,734 data rows. |
| https://www.irs.gov/pub/foia/ig/tege/eo-info.pdf | 200 | 09:45:34 | 425,457 bytes; Last-Modified Wed, 08 Apr 2026 17:36:32 GMT; sha256 `1ebe7a2752b81d3a2f14a0c452a2e5c4d728b42f5226ae374b3f10d3350eeae4`. 27 pages, dated "January 2026". I extracted the text with PyMuPDF. |
| https://www.irs.gov/pub/irs-soi/eo1.csv … eo4.csv | 200 | 09:50:10–09:50:17 | Streamed, not saved. Last-Modified 2026-12-07 for all four. Rows: 281,984; 730,311; 972,661; 5,103. sha256 `940690f5…cfe526162`, `d97e07b3…a087d62e`, `04968a21…2395df15`, `3da1655c…a7bfcdfa007`. |
| https://www.pmi.org/ ; /terms ; /certifications/certified-associate-capm (curl) | 403 | 09:48:08 | The Cloudflare-served "Error | PMI" page described above. Its footer reads "© Project Management Institute, Inc." |
| https://www.pmi.org/ (browser, tab-3) | loaded | ~09:48 | See batch 74 below. |
| https://www.pmi.org/terms (browser, tab-3) | loaded | ~09:49 | See batch 74b. |
| https://www.pmi.org/certifications/certified-associate-capm (browser, tab-3) | loaded | ~09:49 | See `../74d-certification-issuer-capm/review-notes.md`. |
| https://www.pmi.org/ ; /about/purchasing-terms-and-conditions ; /about/contact ; /privacy (browser, tab-4) | loaded | 09:51–09:53 | Identity checks only. The homepage footer links "Local Chapters" (/membership/chapters). The purchasing terms choose Pennsylvania law. The contact page states no US address. The privacy notice gives a postal address for "Project Management Institute, Inc." in Newtown Square, PA. I did not copy the street, the ZIP code or the contact person named there. |

## IRS check (batches 74c and 74e)

**The row.** `eo_pa.csv` has exactly one row for EIN 231887442:

`EIN 231887442 | NAME PROJECT MANAGEMENT INSTITUTE INC | CITY NEWTOWN SQ | GROUP 3735 | SUBSECTION 06 | AFFILIATION 6 | CLASSIFICATION 2000 | ORGANIZATION 1 | STATUS 01`

**Other Pennsylvania rows** with PROJECT MANAGEMENT in NAME:
- the 3 other members of group 3735. All are named `PROJECT MANAGEMENT INSTITUTE` (no INC) and are AFFILIATION 9, ORGANIZATION 5, 06/2000, STATUS 01. Their cities are Erie, Harrisburg and Pilgrim Gardens.
- `PROJECT MANAGEMENT INSTITUTE EDUCATIONAL FOUNDATION`, EIN 232630701: GROUP 0000, SUBSECTION 03, AFFILIATION 3 (independent), ORGANIZATION 1. It is a separate 501(c)(3) entity with a different name. The proposals do not mention it, but it does not compete for the legal name or the EIN.

**Code meanings** (eo-info.pdf, January 2026):
- "Subsection Codes are the codes shown under section 501(c) of the Internal Revenue Code of 1986". So SUBSECTION 06 is 501(c)(6).
- The subsection and classification table: 06 / 2 = "Business League". The CLASSIFICATION field is four positions wide, and "One to four different classification codes may be present". So 2000 is the single code 2.
- Affiliation 6: "Central - … a parent (group ruling) and is not a church or 501(c)(1) organization". Affiliation 9: "Subordinate - … a subordinate in a group ruling".
- Organization code 1 = Corporation; 5 = Association.
- Status 01 = Unconditional Exemption.
- GROUP is the Group Exemption Number: "a four-digit internal number assigned to central/parent organizations holding group exemption letters".

**US-wide** (eo1 to eo4, 1,990,059 rows):
- Group 3735 has 123 rows. One is the parent (AFFILIATION 6, EIN 231887442). The other 122 are subordinates (AFFILIATION 9) in 43 states, and all 123 are 06/2000.
  - Almost every name is "PROJECT MANAGEMENT INSTITUTE".
  - The exceptions are a few misspellings ("…INSTUTUTE") and one "PMI DAYTONMIAMI VALLEY CHAPTER".
- The NAME `PROJECT MANAGEMENT INSTITUTE INC` appears on **4 EINs**:
  - 231887442: Pennsylvania, parent, corporation;
  - 311280881: Cincinnati, OH, subordinate, association;
  - 300783615: El Paso, TX, subordinate, association;
  - 481178075: Wichita, KS, subordinate, association.
- Five more rows contain the name but are outside the group:
  - the Educational Foundation above;
  - independent chapter corporations in SC and FL whose names say "Chapter of Project Management Institute";
  - "PROJECT MANAGEMENT INSTITUTE OF ARIZONA" (501(c)(3));
  - an independent "PROJECT MANAGEMENT INSTITUTE" in AK.

### Is the identity tie strong enough?

Yes. The proposals describe the tie as "exact legal name and group parentage", and the name half is weaker than they say. The exact NAME is unique only within the Pennsylvania file; across the US, three chapter rows share it. The tie holds because of what only this row has:
1. **PMI's own legal-name statement.** Terms of Use 2.8 and 2.11 say the site and the app are "owned and operated by Project Management Institute, Inc.", and 2.5 says "PMI" "refers to PROJECT MANAGEMENT INSTITUTE, INC." The IRS NAME matches apart from IRS styling.
2. **Structure.** Of the four rows with that NAME, only 231887442 is a central parent (AFFILIATION 6) and only it is a corporation (ORGANIZATION 1). It is the only parent of the group whose 122 subordinates are PMI chapters, and PMI's own footer links "Local Chapters". The other three are subordinate associations, which are chapters.
3. **Place.** PMI's Terms (14.1) and Purchasing Terms choose Pennsylvania law and courts, and its privacy notice gives "Project Management Institute, Inc." a Newtown Square, PA postal address. Only the parent row is in Pennsylvania, and its CITY is NEWTOWN SQ.

pmi.org publishes no EIN on the pages I read, so this is not the EIN chain that batches 50 and 64 used.
- **74c.** The value cannot be wrong under any reading: every row in group 3735, and every row with PMI's exact name, is 06/2.
- **74e.** The value depends on the tie. With points 1 to 3, the parent row is the only candidate, so I accepted it.
- **For maintainers.** Batch 64 said a name-matched IRS row should not be evidence for a legal name. These two fields have no source other than the IRS. If you want an EIN only when the organization publishes one, hold 74e instead; nothing else depends on it.

### Is "501(c)(6)" a sensible value?

Yes. The IRS documentation defines SUBSECTION as the 501(c) paragraph, so 06 is 501(c)(6). This is the first populated `tax_classification` in the dataset. A convention to record: write the IRC section as `501(c)(N)` from the EO BMF SUBSECTION, and put the classification label (here "Business League") and STATUS in the locator, not the value.

### Does a nine-digit EIN belong in registration_id?

Yes.
- `subtype_details.registration_id` is the nonprofit family's only identifier slot. For a US exempt organization, the EIN is the identifier the IRS lists its exemption under.
- The nonprofit `external_ids` enum has no EIN scheme. Its only fallback, `other`, would not name the scheme either.
- Storing the bare nine digits (`231887442`) matches the cited file and keeps joins simple; a display can add the hyphen (23-1887442).
- registration_id has no scheme field, so the scheme must be clear from the evidence. The locator says "EIN", and the applier's `--authority` and `--method` should say "IRS EO BMF … EIN" (wording suggested below).
- A convention to record: for US exempt organizations, registration_id is the IRS EIN, nine digits with no hyphen, as in the EO BMF.
- A schema follow-up, not needed now: if companies will also carry EINs, an `irs_ein` scheme in `external_ids` would be cleaner than `other`.

## Batch 74: the new record

1. **Page.** I read the homepage in tab-3 at about 09:48 UTC.
   - The title is "Home of Project Management | Project Management Institute" and the footer is "© 2026 Project Management Institute". Both match the proposal's locator exactly.
   - The canonical URL is https://www.pmi.org/. The page's WebSite JSON-LD gives `name` "Project Management Institute" and `url` https://www.pmi.org/.
2. **Organization type.** The same JSON-LD `description` reads "The world's leading not-for-profit professional certification and membership organization for Project Professionals."
   - So pmi.org does state an organization type, in page metadata rather than visible text. The earlier lead in `blocked-gaps-and-leads.json` looked at /about, the CAPM page and the leadership page, not this metadata.
   - Together with the IRS exemption (501(c)(6), status 01, batch 74c), it supports the `nonprofit` family.
   - The proposal's evidence summary says the page does not support the type. That understates it; it does not overclaim.
3. **Field state.** I scanned all 3,416 `record.json` files at 6a6b58c and again at 5a18526 (HEAD moved during the review; the new commit touches no target). By the end of the review HEAD was 853e1ce (Azure Administrator Associate; MIT course descriptions). Those two commits touch no PMI path, add no pmi.org or eo_pa source, and leave the CAPM issuer link null and `not_researched`.
   - No record has the ID `project-management-institute`.
   - No organization record has a website_url containing "pmi", or "Project Management" in its display name, legal name or aliases.
   - pmi.org appears only in the READMEs of the CAPM certification and the project-management skill, as cited source links.
4. **Registry.** Neither the new source ID `org-home-project-management-institute` nor the URL `https://www.pmi.org/` is in `dataset/sources.json`. The reuse line, "Organization name and website URL only; no other page text.", is narrow and fits.
5. **Scope.**
   - **What the line sets.** The template carries only structural constants. The line sets display_name and website_url, so the record claims nothing else.
   - **No headquarters.** Leaving it out is right.
     - The convention for postal places that are not municipalities is still open; batches 02, 55 and 57 hold such cities.
     - The only location evidence is the IRS CITY "NEWTOWN SQ", an abbreviated mailing city that the IRS reuse line does not cover. There is also the privacy notice's postal address, which is a correspondence address, not a stated headquarters.
     - The proposer's claim that Newtown Square is a postal place rather than a municipality is not backed by any source in the batch, and I did not verify it from a fetched source. It changes nothing here, because nothing is proposed.
     - A later headquarters line needs a page that states the headquarters and a municipal or Census geography source.
   - **Order.** Apply this batch first; the other four need the record.

## For the applier

1. **Order:** 74, 74b, 74c, 74e, 74d.
   - 74e has no `new-sources.json`. Its URL resolves only after 74c has registered `irs-eo-bmf-pa`, and if 74c is held the applier stops (fail closed).
   - 74d needs the 74 record; the applier checks the reference.
2. **74c and 74e reuse line (required, one of two).** Both locators include `STATUS 01`, and 74c's also quotes the eo-info.pdf label "Business League". The new reuse line lists EIN, name and five code fields, but not status and not the code meanings. Either:
   - **(a) Preferred.** Before applying, edit the `reuse` of `irs-eo-bmf-pa` in `../74c-nonprofit-tax-classification-pmi/new-sources.json` to: "EIN, organization name, and subsection, classification, affiliation, group, organization and status codes only, with code meanings from the IRS EO BMF documentation (eo-info.pdf); no care-of names, street addresses, city, ZIP or financial fields." This follows batch 61, which folded dictionary labels into the data source's line. I used this wording in the dry run.
   - **(b)** Keep the line and pass locator overrides that drop STATUS and the label, for example `eo_pa.csv row EIN 231887442 | NAME PROJECT MANAGEMENT INSTITUTE INC | SUBSECTION 06 | CLASSIFICATION 2000 | AFFILIATION 6 | GROUP 3735 | ORGANIZATION 1`.
3. **74d locator override (required).** The page's breadcrumb has no trailing "Certification". Override text: `CAPM page on pmi.org: breadcrumb "Home / Certifications / Certified Associate in Project Management (CAPM)®"; footer "© 2026 Project Management Institute"`.
4. **Optional overrides:**
   - 74 (display_name and website_url): `page title "Home of Project Management | Project Management Institute"; footer "© 2026 Project Management Institute"; canonical https://www.pmi.org/`.
   - 74b: the `checked_locator` in its verdict, which adds definition 2.5.
5. **`as_of`.**
   - 74c and 74e have `effective_date` null, so `as_of` would default to 2026-12-18. Batch 50 used the IRS file's Last-Modified date. `--as-of 2026-12-07` keeps the two IRS-based passes consistent.
   - For 74b, 2026-12-18 is right: the Terms give no last-updated date.
6. **Suggested `--authority` and `--method`:**
   - 74c: "IRS Exempt Organizations Business Master File (Pennsylvania extract)" / "SUBSECTION code read against the IRS EO BMF documentation; row tied to the organization as the sole parent of its chapter group exemption, with the organization's own legal-name statement; reopened by a separate reviewer".
   - 74e: the same authority / "EIN of that row, stored as nine digits as in the file; same identity tie".
7. **Versioned copy.** The project rule wants a versioned copy of each downloaded data file. If none exists for `eo_pa.csv` (2026-12-07, sha256 above), add one. I made no cluster check.

## Dry run

I made a scratch copy of HEAD 5a18526 with `git archive` in `<scratch>/reviewer-74/dryrun/`, copied in the five batch folders with these verdicts, and ran `apply_reviewed_batch.py` in order:
- 74 with `--mode new_record`;
- 74b, 74c, 74e and 74d with `--mode set`;
- 74c with the widened new-sources file, and 74d with the override above.

Each run applied its one line. Then I ran `regenerate_indexes.py --snapshot-date 2026-12-18`, and `check_public_dataset.py` reported "3418 JSON records, 23 blank templates and 934 evidence sources validated; JSONL matches." The new record has populated display_name, website_url, legal_name, registration_id and tax_classification; everything else is `not_researched`. Nothing in the real repo was written except these notes and the five `verdicts.jsonl` files.
