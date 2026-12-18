# Review notes: batch 64, healthcare `legal_name` (own-site statement, IRS cross-check)

Reviewed 2026-12-18 by an independent reviewer agent that did not write the proposals. I did not open the proposer's scratch folder. I fetched every page and the IRS file again myself, wrote my own checking code in my own folder, and ran it with `python3 -I`. Verdicts are in `verdicts.jsonl` in this folder, one line per proposal, in proposal order. This review changed no records, sources, receipts, scripts, proposals or git state.

## Result

| Verdict | Count |
|---|---|
| accepted | 4 |
| needs_more_evidence | 0 |
| conflict | 0 |
| rejected | 0 |

All 4 values are right. Each one is stated on the organization's own site and is the record's own legal entity. Each is also tied to the IRS file through an EIN that the organization itself publishes. All 6 holds are sound, and I propose no values for them.

| Record | Value | Own statement (page on the record's own host) | EIN the org publishes → IRS NAME |
|---|---|---|---|
| boston-childrens-hospital | The Children’s Hospital Corporation | Notice of Privacy Practices: "Our full name is, The Children’s Hospital Corporation; we do business as, Boston Children’s Hospital" | 04-2774441 (own CMS charge-file names) → CHILDRENS HOSPITAL CORPORATION |
| dana-farber-cancer-institute | Dana-Farber Cancer Institute, Inc. | Advisors page: "Legal organization name: Dana-Farber Cancer Institute, Inc."; same page and homepage footer: "Copyright © 2026 Dana-Farber Cancer Institute, Inc." | 04-2263040 (same block of the cited page) → DANA-FARBER CANCER INSTITUTE |
| hebrew-seniorlife | Hebrew SeniorLife, Inc. | Bequests page: "to Hebrew SeniorLife, Inc., a qualified 501(c)(3) charitable organization" | 90-0183119 (same sentence block, "HSL’s Federal Tax ID") → HEBREW SENIORLIFE INC |
| mass-general-brigham | Mass General Brigham Incorporated | Terms of use: "We, Mass General Brigham Incorporated (“Mass General Brigham”) and our affiliates"; also the OHCA notice and the site footer | 04-3230035 (gift-planning subdomain) → MASS GENERAL BRIGHAM INCORPORATED |

Things the applier should know (details in "For the applier"):
- 4 entries in `new-sources.json` are cited by no proposal. Do not register them.
- For MGB, the applier's default `as_of` would be 2020-06-29, the date the terms were last updated.

## How I fetched

- **Tools.** I used `curl` with a generic desktop Chrome User-Agent and no contact details. Requests sent `Accept`, `Accept-Language: en-US` and `--compressed`, and followed redirects.
- **Where things went.** Downloads are in `<scratch>/reviewer-64/dl/`. My scripts are in `<scratch>/reviewer-64/bin/`.
- **Text checks.** I parsed HTML into text with my own stdlib parser. I checked every quoted locator as an exact substring of the page text, including the curly quotes and apostrophes (all found).
- **IRS file.** My reader opens the header and keeps only the `EIN` and `NAME` columns. Nothing else from the IRS file was printed or stored.
- **What I did not fetch.** No form was submitted, no challenge page was met, and sec.gov was not fetched.

All times are UTC on 2026-12-18; 09:17 UTC is 04:17 EST.

| Source | Status | Time | Notes |
|---|---|---|---|
| https://www.irs.gov/pub/irs-soi/eo_ma.csv | 200 | 09:17:18 | 7,837,724 bytes. **Last-Modified: Mon, 07 Dec 2026 05:12:24 GMT.** sha256 `0770e34095a966258ed27c1b29baf863c203e64d3182802a1e4f73112e43d135`. This matches the proposals' prefix and the batch 50 receipt. 44,498 rows. |
| https://www.childrenshospital.org/legal/notice-privacy-practices | 200 | 09:17:36 | Full-name sentence found. The page has per-request meta tags (`be:timer`, `be:diag`), so its hash changes on every fetch (mine: `5fc44400…`, then `00d5d3c2…`). The proposer's `c58a3072…` is expected to differ. |
| https://www.childrenshospital.org/patients-families/about-boston-childrens/billing-insurance/resources-self-service/charges-services | 200 | 09:17:36 | Nine charge-file links, all `04-2774441_Boston-Childrens-<site>_StandardCharges.zip`. The hash is dynamic. The zip files were not downloaded. |
| https://www.childrenshospital.org/ ; /legal/terms-use ; /legal/website-privacy-policy | 200 | 09:17:37, 09:22:02 | Footer: "© 2005 - 2026 Boston Children’s Hospital. All rights reserved." The terms and web-privacy pages name no corporation. |
| https://www.dana-farber.org/how-you-can-help/ways-to-give/tax-efficient-gifts/advisors-resources | 200 | 09:17:37 | sha256 `b948977c1d713ded7ecd4d9b178eb2716228f3fd4ea817bf476287110596a45c`, which matches the proposer's prefix. |
| https://www.dana-farber.org/ | 200 | 09:17:38 | Footer: "Copyright © 2026 Dana-Farber Cancer Institute, Inc. All Rights Reserved." |
| https://www.hebrewseniorlife.org/giving/bequests-and-life-income-gifts | 200 | 09:17:38 | sha256 `b97d673cce0095f200f5698a4fcc16f39dca9127e991bf64a640421b051fc0da`, which matches the proposer's prefix. |
| https://www.hebrewseniorlife.org/locations/hebrew-rehabilitation-center/financial-information | 200 | 09:17:38 | sha256 `771408b8edc1766b27403aaaf63c16633dd90f43046f99b5ac242fa078e8d5d0`. The proposal's ambiguity text gives `771408b8edc17665`, which differs at the 16th hex digit; probably a typing slip. The page links `042104298_hebrew-rehabilitation-center-hospital_standardcharges.csv`, which was not downloaded. |
| https://www.hebrewseniorlife.org/ | 200 | 09:17:38 | Footer: "© 2026 Hebrew SeniorLife". |
| https://www.massgeneralbrigham.org/en/notices/terms-of-use | 200 | 09:17:38 | With my headers: `5339480f…`, the same on a second fetch. With plain curl (no Accept headers): `6a64ccd82d95a909…`, which equals the proposer's. The content is the same; the HTML differs with request headers. |
| https://www.massgeneralbrigham.org/en/notices/organized-healthcare-arrangement | 200 | 09:17:39 | With my headers: `de68e67e…`. With plain curl: `7aa947ad0988c383…`, which equals the proposer's. |
| https://www.massgeneralbrigham.org/ and its footer fragment https://www.massgeneralbrigham.org/en/global/footer.plain.html | 200 | 09:17:39, 09:19:03 | The homepage HTML loads its footer from `/en/global/footer` (meta `footer`). The fragment reads "Mass General Brigham Incorporated. All Rights Reserved." |
| https://www.massgeneralbrigham.org/en/notices/hipaa ; /en/notices ; /en/about/giving ; /en/patients-visitors/billing-insurance/billing/cms-required-hospital-charge-data | 200 | 09:20:40–09:20:54 | These pages were for the holds and identity checks (see below). |
| https://giftplanning.massgeneralbrigham.org/for-trustees-and-advisors/ and /sample-language-for-your-will-or-trust/ | 200 | 09:17:39, 09:21:45 | The HTML changes on every fetch. "Legal name: Mass General Brigham, Inc." and "Federal Tax ID number: 04-3230035". The sample will wording says "Mass General Brigham Inc.". DNS: CNAME `cf.microsites.imarketsmart.com`; footer "Powered by MarketSmart". |
| BIDMC, Joslin, MGH, BWH, Mass Eye and Ear and MassRobotics pages | see "The six holds" | 09:19:59–09:23:18 | |

## Checks per line

### 1. boston-childrens-hospital → accepted

1. **Page and host.** The quote is on `childrenshospital.org/legal/notice-privacy-practices`. The record's `website_url` is `https://www.childrenshospital.org/`, so this is the organization's own site.
2. **Exact value.** The page reads "Our full name is, The Children’s Hospital Corporation; we do business as, Boston Children’s Hospital (Boston Children’s)". The value `The Children’s Hospital Corporation` matches it character for character. The apostrophe is U+2019 on the page and in the value, and the record's `display_name` "Boston Children’s Hospital" also uses U+2019.
   - "The" is part of the stated name. The comma after "Our full name is" sets the name off, so this is not a running-text article like Harvard's footer in batch 50.
3. **EIN.** The hospital's own standard-charges page (same host) links nine CMS hospital charge files, all named `04-2774441_…`. `eo_ma.csv` has exactly one row for EIN 042774441: NAME `CHILDRENS HOSPITAL CORPORATION`. The IRS drops "The" and the apostrophe, which is its usual style; otherwise the words match.
4. **Identity.** The d/b/a sentence ties the corporation to the record's hospital (provider_kind `hospital`). The other IRS rows with "CHILDRENS HOSPITAL" in NAME have different EINs and are other entities: the league, the ophthalmology, pathology and radiology foundations, the physicians organization, pediatric associates, and the joint care companies.
5. **Target state.** `legal_name.value` is null with empty evidence, and `value_status.legal_name` is `not_researched`, at HEAD.
6. **Source registry.** The cited URL appears once: in `new-sources.json` as `org-page-boston-childrens-hospital-privacy-notice`. It is not in `dataset/sources.json`.

### 2. dana-farber-cancer-institute → accepted

1. **Page and host.** The cited page is on `dana-farber.org`, the record's host.
2. **Exact value.** The page says "Legal organization name: Dana-Farber Cancer Institute, Inc." and, in the same block, "Federal tax ID number: 04-2263040". The institute writes ", Inc." in three places: the legal-name line, its own sample bequest wording on the same page, and the footer on both the page and the homepage. So the value keeps ", Inc." even though the IRS NAME has none.
3. **EIN.** `eo_ma.csv` has one row for EIN 042263040: NAME `DANA-FARBER CANCER INSTITUTE`.
4. **Identity.** The record's institute publishes this EIN as its own. The other Dana-Farber IRS rows have different EINs:
   - 043102433 Dana-Farber Inc
   - 300195757 Dana-Farber Trust Inc
   - 371613621 Friends of Dana-Farber Cancer Institute
   - 465138314 Dana-Farber Cancer Care Network Inc
   - 043554536 Dana-Farber Childrens Hospital Cancer Care Inc, and the Dana Farber Mass General Brigham Cancer Care Inc row (both joint care companies)
5. **Target state.** Null and `not_researched` at HEAD.
6. **Source registry.** The cited URL appears once, in `new-sources.json`.

### 3. hebrew-seniorlife → accepted

1. **Page and host.** The cited page is on `hebrewseniorlife.org`, the record's host.
2. **Exact value.** Both sample bequests name "Hebrew SeniorLife, Inc., a qualified 501(c)(3) charitable organization", and the general bequest ends "HSL’s Federal Tax ID: 90-0183119." Bequest language has to name the legal entity, so I count it as a legal-name statement. The value `Hebrew SeniorLife, Inc.` matches it.
3. **EIN.** `eo_ma.csv` has one row for EIN 900183119: NAME `HEBREW SENIORLIFE INC`.
4. **Identity.** I looked at this one closely, as asked. The record is the Hebrew SeniorLife organization, not its hospital:
   - its display_name is "Hebrew SeniorLife" and its website is the HSL homepage;
   - its `headquarters_area` evidence is the HSL footer, and its job board is HSL's Workday tenant `HebrewSeniorLifeCareers`.

   The hospital, Hebrew Rehabilitation Center, is a separate corporation. HSL's hospital-pricing page links the file `042104298_hebrew-rehabilitation-center-hospital_standardcharges.csv`, and `eo_ma.csv` EIN 042104298 has NAME `HEBREW REHABILITATION CENTER`. Other HSL-named IRS rows are subsidiaries under other EINs: Hospice Care Inc, Affiliated Medical Group Inc and Solutions Inc. The value belongs to the parent, which is the record's entity.
5. **Target state.** Null and `not_researched` at HEAD.
6. **Source registry.** The cited URL appears once, in `new-sources.json`.

### 4. mass-general-brigham → accepted

1. **Page and host.** The cited terms of use are on `massgeneralbrigham.org`, the record's host. They read "Last Updated: June 29, 2020", and the operator clause and the copyright-agent block are as quoted.
2. **Exact value, "Incorporated" or "Inc.".** I looked at this one closely, as asked. MGB's renderings split by where they appear:
   - **Main site, formal texts.** All say "Mass General Brigham Incorporated": the terms (operator clause, and "Mass General Brigham Incorporated (formerly Partners HealthCare System, Inc.)" in the copyright-agent block), the OHCA notice (first participant listed), and the global footer ("Mass General Brigham Incorporated. All Rights Reserved.").
   - **Gift-planning subdomain.** This is a CNAME to MarketSmart's microsite host and its footer says "Powered by MarketSmart". The advisors page says "Legal name: Mass General Brigham, Inc." and the sample will says "Mass General Brigham Inc.".
   - **IRS.** EIN 043230035, which is the Tax ID on that subdomain, has NAME `MASS GENERAL BRIGHAM INCORPORATED`.

   The organization's own formal legal texts on its main domain and the EIN-tied IRS row agree on "Incorporated". The vendor microsite abbreviates the same entity (same EIN). The value is right.
3. **EIN.** The EIN comes from a subdomain of the organization's domain, so I count it as the organization's own publication, even though a vendor runs the microsite. `eo_ma.csv` has exactly one row for 043230035.
4. **Identity.** The record is the system (provider_kind `health_system`, homepage `massgeneralbrigham.org`), and the value is the parent corporation's name.
   - The NAME `MASS GENERAL BRIGHAM INCORPORATED` appears on 43 EINs in the IRS file. These include the EINs that MGB's own charge-data page gives for MGH (042697983), BWH (042312909) and Mass Eye and Ear (042103591).
   - So the NAME alone does not pick out the parent; the EIN does.
   - MGB's own giving page says "Each Institution maintains its own separate, 501(c)(3) tax-exempt status". This value must not be copied to member hospital records.
5. **Target state.** Null and `not_researched` at HEAD.
6. **Source registry.** The cited URL appears once, in `new-sources.json`.

### Shape and target state, all lines

- **Shape check.** `scripts/check_proposals.py` passes: "4 candidate lines pass format checks".
- **Simulated apply.** I simulated the applier's `set` mode in memory with each line's new source id. All 4 resulting records validate against `dataset/record.schema.json`. Nothing was written.
- **HEAD moved.** It went 8ec7e4e → 9e844ff → 5da8f13 during the review (CPDD commits). `git diff 5c1927f HEAD` touches none of the target records, and none has uncommitted edits. At 5da8f13 all 4 still have `legal_name` null and `not_researched`.

## Source registry check (item 6)

- **Cited URLs.** Each of the 4 cited URLs appears exactly once across `dataset/sources.json` (617 entries at 5da8f13) and this batch's `new-sources.json`. Each is only in `new-sources.json`. All 8 new ids are free in `sources.json`, and none of the 8 URLs is registered there.
- **Entries no proposal cites.** These are supporting pages, and the applier registers only cited sources:
  - `org-page-boston-childrens-hospital-standard-charges`: the EIN leg for Boston Children's.
  - `org-page-hebrew-seniorlife-hrc-pricing`: the hospital-is-separate check.
  - `org-page-mass-general-brigham-ohca-notice`: a second "Incorporated" statement.
  - `org-page-mass-general-brigham-gift-planning-advisors`: the EIN leg for MGB.

  `check_public_dataset.py` requires every registered source to be used by a record, so these four must not be registered unless a record cites them.
- **IRS source.** `irs-eo-bmf-ma` is already registered (`https://www.irs.gov/pub/irs-soi/eo_ma.csv`, reuse "EIN and organization name only…"). The proposals use only EIN and NAME.

## The six holds

All six holds are sound. I checked each reason against fresh fetches and the IRS file (EIN and NAME only).

| Record | Hold reason checked | Agree? |
|---|---|---|
| beth-israel-deaconess-medical-center | bidmc.org footer "© 2026 Beth Israel Deaconess Medical Center" (no Inc). Website terms: "BIDMC is part of Beth Israel Lahey Health, Inc." (the parent). The price-transparency page links `042103881_beth-israel-deaconess-medical-center_standardcharges.json`; a 1.5 KB range read of that file shows `hospital_name` "Beth Israel Deaconess Medical Center", with no corporate form. The BILH privacy-notice PDF linked from bidmc.org (sha256 `ccd4c7a4…`, text via PDFKit) names no entity and only points to the parent's covered-entities list. IRS 042103881 → BETH ISRAEL DEACONESS MEDICAL CENTER INC. | Yes. The IRS leg exists, but BIDMC never states its own corporate rendering, so "Inc" vs ", Inc." is not settled. |
| joslin-diabetes-center | joslin.org footer "© 2026 Joslin Diabetes Center". Terms: "Joslin Diabetes Center is part of Beth Israel Lahey Health, Inc.". The EIN appears only on `giving.bilh.org/joslindiabetescenter/ways-to-give/` ("Joslin Diabetes Center (EIN 04-2203836)"), which is the parent's domain (footer "© 2026 Beth Israel Lahey Health"). IRS 042203836 → JOSLIN DIABETES CENTER INC. | Yes. |
| massachusetts-general-hospital | massgeneral.org redirects to `massgeneralbrigham.org/en/about/massachusetts-general-hospital`. The OHCA notice says "The General Hospital Corporation d/b/a Massachusetts General Hospital", and the HIPAA notice says "The General Hospital Corporation, D/B/A Massachusetts General Hospital". MGB's charge-data page links `042697983_Massachusetts-General-Hospital_StandardCharges.zip`; IRS 042697983 → MASS GENERAL BRIGHAM INCORPORATED. No IRS row contains "GENERAL HOSPITAL CORP". | Yes. The IRS leg names the parent, so it does not confirm the hospital's name. |
| brigham-and-womens-hospital | brighamandwomens.org redirects to MGB's BWH page. The OHCA notice says "The Brigham and Women’s Hospital, Inc.", and the HIPAA notice says "Brigham and Women’s Hospital, Inc.". The charge file is `042312909_Brigham-and-Womens-Hospital_StandardCharges.zip`; IRS 042312909 → MASS GENERAL BRIGHAM INCORPORATED. | Yes. The two own renderings differ on "The", and the IRS names the parent. |
| mass-eye-and-ear | masseyeandear.org redirects to MGB's Mass Eye and Ear page. The OHCA and HIPAA notices both list "Massachusetts Eye and Ear Infirmary". The charge file is `042103591_Massachusetts-Eye-and-Ear_StandardCharges.zip`; IRS 042103591 → MASS GENERAL BRIGHAM INCORPORATED. No IRS row has "INFIRMARY" or "EYE AND EAR" in NAME (confirmed). | Yes. |
| massrobotics | Homepage "© 2026 MassRobotics". `/privacy-policy/` and `/terms-of-use/` return 404. The page sitemap (70 pages) has no legal, privacy, giving or tax page, only `/about-us/`, which says it "was formed as a non-profit" in 2015. IRS name search → 471919574 MASSROBOTICS INC, but MassRobotics publishes no EIN or corporate name. | Yes. Note: massrobotics is a `nonprofit` record, so this hold belongs with the nonprofit family (batch 64b) rather than this healthcare batch. The reason itself is right. |

A note for whoever picks up the MGB member holds: MGB's own giving page says each member institution keeps its own 501(c)(3) status. So the IRS NAME showing the parent for the member EINs most likely reflects how the IRS file labels the system's members, not a merger. I did not confirm why. A Massachusetts corporations-registry source, which I did not use, would settle MGH, BWH (including the leading "The") and Mass Eye and Ear.

## For the applier

1. **Register only the 4 cited new sources**, one per line. Leave the 4 uncited entries out unless the applier also adds them as evidence.
2. **`as_of`.** By default the applier sets `as_of` from `effective_date`:
   - For MGB that gives 2020-06-29, the date the terms were last updated. The name is also current on the live footer, OHCA notice and HIPAA notice read 2026-12-18, so `--as-of 2026-12-18` would be accurate too. The applier can choose; neither is wrong.
   - The other three lines have no effective date, so they default to 2026-12-18.
3. **Optional second evidence item.** Batch 50 added a second evidence item to its records. Here the IRS row could be one, for example `eo_ma.csv row EIN 042263040 | NAME DANA-FARBER CANCER INSTITUTE; EIN stated on the cited page`.
   - For DFCI and HSL the EIN is on the cited page, so this is clean.
   - For BCH and MGB the EIN is on an uncited supporting page. Either cite that page too, which means registering it, or keep the IRS leg in the receipt only.
4. **Receipt locator.** The `checked_locator` in each verdict holds the exact text I saw plus the IRS row (EIN and NAME only).

## Suggested convention for organization legal names

1. **Whose words.** The value is the organization's own formal legal-name statement, written as the organization writes it. That means its casing, punctuation, apostrophe character, corporate-form word and leading "The". Look for:
   - a "legal name:" line;
   - a privacy notice's "our full name is…";
   - a terms-of-use operator clause;
   - bequest or gift wording naming the legatee;
   - bylaws.

   The IRS NAME is a cross-check tied by an EIN that the organization itself publishes. Its all-caps, apostrophe-free style, often without "The", commas or "Inc", never overrides the organization's rendering. Examples: DFCI keeps ", Inc." that the IRS lacks; Boston Children's keeps "The" and "’".
2. **When the organization's own pages disagree,** prefer the formal legal texts on its main domain over a vendor-run subdomain or microsite, and over running text. If they still disagree, use the EIN-tied IRS NAME to choose the corporate-form word. MGB: "Incorporated" over "Inc.". Draper: the comma form over the about page's running "Laboratory Inc.". If neither settles it, hold for a state registry source. BWH: "The" or not.
3. **"The".** Keep it when the organization's legal-name statement includes it as part of the name (Boston Children's, Draper). Drop it when it is only a running-text article (Harvard, batch 50).
4. **Apostrophes.** Keep the character the source prints. The dataset's display names already use U+2019 for Boston Children’s and Brigham and Women’s. Matching and search should fold ’ and ' together; the stored value should not be normalized.
5. **Parent or subsidiary.** `legal_name` is the corporation behind the record's own entity:
   - For a hospital that trades under a d/b/a, use the corporation named in the d/b/a statement.
   - For a system or parent record, use the parent corporation.

   Never copy a parent's name to a member record or the other way round. When the IRS row for a member's EIN shows the parent's NAME, the IRS leg fails, so hold until a state source settles it (MGB members). When a subsidiary's site only says it "is part of" a parent, that says nothing about the subsidiary's own corporate name (BIDMC, Joslin).
6. **No EIN published by the organization.** Accept on an unambiguous own-site statement alone if identity is clear: the defined term matches the record and no parent or sibling competes (Draper). Mention a row found by name search in the receipt only, not as evidence.
