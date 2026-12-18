# Issuers and regulator review notes, 2026-12-18

**Summary.** Four of six lines are accepted: the new Massachusetts engineering board record, the new Amazon Web Services record, and the two links that point to them. The proposed `microsoft` company record is a **duplicate**. Microsoft already has a record, `sec-789019` ("MICROSOFT CORP", SEC CIK 0000789019). Because of that, the certification link to `microsoft` is **rejected**. It should be proposed again pointing to `sec-789019`. Every cited page loaded today and showed the quoted text. A dry run of the accepted lines in a scratch copy applied cleanly, and `check_public_dataset.py` passed.

I did not write these proposals, and I did not read the proposer's code. I wrote only the four `verdicts.jsonl` files and this note. I did not change any record, `dataset/sources.json`, receipt, script, branch or git state. I did not push, log in, accept a banner or submit a form.

## Result

| Batch | Lines | Accepted | Duplicate | Rejected |
|---|---|---|---|---|
| 36-government-agency-new-record-ma-pe-board | 1 | 1 | 0 | 0 |
| 37-company-new-records-credential-issuers | 2 | 1 | 1 (`microsoft`) | 0 |
| 38-license-regulator-organization-id | 1 | 1 | 0 | 0 |
| 39-certification-issuer-organization-id | 2 | 1 | 0 | 1 (`microsoft-certified-azure-solutions-architect-expert`) |
| **Total** | **6** | **4** | **1** | **1** |

Apply in the order 36, 37 (with its `new-sources.json`), 38, 39. Lines 38 and 39 point to records that 36 and 37 create, and `apply_reviewed_batch.py` refuses a reference that does not resolve yet.

## Method

1. I read `README.md`, `CONTRIBUTING.md`, `review/PASSES.md`, `proposals/proposal.schema.json`, the government-agency and company templates, the BLS record (house style), the Massachusetts PE license record, and both certification records.
2. I ran `scripts/check_proposals.py` on each batch. All four pass the format checks.
3. I checked IDs and duplicates. I searched every file under `dataset/records/organizations` for Amazon, AWS, Microsoft, "professional engineers", "land surveyors" and "Division of Occupational Licensure". I also searched every review batch, including the new batches 40 to 44, for the three proposed IDs.
4. I checked the targets. In all three target records the field is null and `value_status` is `not_researched`, as each proposal says.
5. I checked sources. `ma-pe-board` is the only registry entry with the board URL. The AWS and Microsoft credentials pages are not registered yet.
6. I reopened every cited page, plus each certification's `official_url` page, in my own tab in the built-in browser. I used text extraction and short read-only page scripts to read headings, breadcrumbs, link targets, footers and JSON-LD.
7. I ran a dry run on a copy of the repo in my scratch folder with these verdicts: applied 36 to 39, ran `regenerate_indexes.py --snapshot-date 2026-12-18`, then ran `check_public_dataset.py`. The result was 2874 records and 471 sources validated, with JSONL matching. The real repo is at 2872 and 470. The difference is the board and AWS records plus the `org-site-aws-certification` source. The Microsoft source is not registered, because no accepted line uses it.

Note on HEAD: the proposals pin `e0cbaa4`. HEAD has since moved to `442c356` (the batch 31 lab-host pass). That commit changed only lab records, indexes, `sources.json` (new lab sources) and batch 31 files. None of the target fields, cited source URLs or proposed IDs changed.

## Pages opened (built-in browser, read only)

Times are 2026-12-18 UTC (EST is UTC−5).

| Time | URL | What I saw |
|---|---|---|
| ~06:24 | https://www.mass.gov/orgs/board-of-registration-of-professional-engineers-and-land-surveyors | H1 "Board of Registration of Professional Engineers and Land Surveyors". Top banner "An official website of the Commonwealth of Massachusetts". Breadcrumb: Home icon link (aria-label "Home") > "Division of Occupational Licensure". Header nav "State Organizations". Footer "© 2026 Commonwealth of Massachusetts". The page body says the board sets and enforces standards for engineers and land surveyors, lists the engineering disciplines it licenses, and says the board and its subcommittees act on license applications. Canonical is the same URL. |
| ~06:24 | https://www.mass.gov/how-to/apply-for-a-professional-engineer-or-professional-land-surveyor-license (the license's `official_url`) | "This page ... is offered by" Division of Occupational Licensure and the Board of Registration of Professional Engineers and Land Surveyors, linking to the /orgs page above. |
| ~06:25 | https://aws.amazon.com/certification/ | H1 "AWS Certification". Breadcrumb nav "AWS" > "Certification" (also in the BreadcrumbList JSON-LD). Header link "Click here to return to Amazon Web Services homepage" to https://aws.amazon.com/. Footer "© 2026, Amazon Web Services, Inc. or its affiliates." The page's JSON-LD has `issuedBy`: Organization, name "Amazon Web Services", url https://aws.amazon.com/. |
| ~06:25 | https://aws.amazon.com/certification/certified-cloud-practitioner/ (the certification's `official_url`) | H1 "AWS Certified Cloud Practitioner". JSON-LD `issuedBy` name "Amazon Web Services", url https://aws.amazon.com/. |
| ~06:25 | https://aws.amazon.com/ | Title "Cloud Computing & AI Services - Amazon Web Services (AWS)". Canonical https://aws.amazon.com/. Same footer. |
| ~06:25 | https://learn.microsoft.com/en-us/credentials/ | H1 "Microsoft Credentials". Banner link with aria-label "Microsoft" to https://www.microsoft.com/. Footer "© Microsoft 2026". |
| ~06:26 | https://learn.microsoft.com/en-us/credentials/certifications/azure-solutions-architect/ (the certification's `official_url`) | H1 "Microsoft Certified: Azure Solutions Architect Expert". Footer "© Microsoft 2026". |
| ~06:26 | https://www.microsoft.com/ | Redirects to /en-us. WebSite JSON-LD url https://www.microsoft.com/. Footer "© Microsoft 2026". |
| ~06:26 | https://www.microsoft.com/en-us/investor | Shows "Microsoft Corp (MSFT)". This ties microsoft.com to ticker MSFT. The `sec-789019` record's own display_name evidence (source `sec-ticker-exchange`) reads "CIK 0000789019; MSFT". `receipts/01-sec-identities.json` lists only the record ID and CIK, not the ticker. |
| ~06:26–06:27 | https://www.pmi.org/about, /certifications/certified-associate-capm, /about/leadership-governance, /about/annual-reports | For the PMI lead only (see below). |
| ~06:27 | https://www.mass.gov/how-to/renew-your-professional-engineer-or-land-surveyor-license | Cross-check of the board name. The page also uses the form "Board of Registration of Professional Engineers and of Land Surveyors". |

## Line by line

**36, the board (accepted).**
- **Right entity:** the page describes the Massachusetts body that licenses professional engineers, and the license's own application page is offered by it.
- **Display name:** "Massachusetts" plus the page heading is acceptable. A bare "Board of Registration of Professional Engineers and Land Surveyors" is a generic name that many states use. The Commonwealth banner supports the prefix. The name matches the license record's source-checked `regulator_name` and the `ma-pe-board` title in `sources.json`, and the proposal's ambiguity note says the state was added.
- **Website:** the mass.gov /orgs page is the board's own main page. It has no separate domain.
- **Government level:** "state" is fair. This is the first populated `government_level` in the dataset (BLS's is still null), so it sets the vocabulary for later values ("federal", "state", "local").
- **ID:** the ID and path collide with nothing. The only government agency is `us-bureau-of-labor-statistics`.
- **Scope:** only `display_name`, `website_url` and `government_level` are claimed.
- **Note for the applier:** `new_record` mode fills value, evidence and review status but leaves `government_level.as_of` and `verification` null (seen in the dry run). Set them by hand if you want them filled.
- **Leads, not claimed:** the bare heading could become an alias. The "and of Land Surveyors" wording on the renewal page could be checked later for `legal_name`.

**37, `amazon-web-services` (accepted).**
- **Name and website:** the credentials page and the certification's own page both name the issuer "Amazon Web Services" with url https://aws.amazon.com/.
- **Not a duplicate:** `sec-1018724` ("AMAZON COM INC") is the parent registrant, a separate entity. The proposal claims no parent or ownership link. A later ownership proposal would need its own evidence.
- **Legal name:** the copyright line is correctly not used as a legal name.

**37, `microsoft` (duplicate).**
- **Page:** the page checks out.
- **Why it is a duplicate:** `dataset/records/organizations/companies/sec-789019/record.json` is Microsoft Corporation. PASSES.md says to hold possible duplicates.
- **What to propose instead:**
  - `website_url` https://www.microsoft.com/ on `sec-789019` (currently null, `not_researched`)
  - optionally the alias "Microsoft"
  - the certification link to `sec-789019`

**38, license regulator (accepted).** This links the license to the board accepted in 36. The board is already named in `regulator_name` from the same source.

**39, AWS certification (accepted).**
- **Evidence:** `issuer_name` "Amazon Web Services" matches. The certification's `official_url` page names the same issuer in JSON-LD.
- **Locator:** the proposal's breadcrumb locator is accurate but thin. If the applier uses a locator override, "JSON-LD issuedBy 'Amazon Web Services' (https://aws.amazon.com/)" is the stronger text.

**39, Microsoft certification (rejected).**
- **Issuer:** Microsoft is the right issuer.
- **Why rejected:** the proposed value `microsoft` names the record held as a duplicate in 37, so it would point to a record that will not exist.
- **Fix:** propose it again as `sec-789019`, with the investor-page and SEC-ticker evidence above.

## Scope: global companies as credential issuers

This fits the dataset as the README and PASSES describe it.
- **The schema expects it:** the record schema gives certifications `facts.issuer_organization_id` and licenses `facts.regulator_organization_id`.
- **PASSES asks for it:** PASSES step 5 says to verify issuer identity before filling credential facts.
- **There is precedent:** the companies folder already holds 45 SEC registrants, including Amazon.com, Microsoft, NVIDIA and ABB.
- **Limit:** an issuer record claims identity only. It says nothing about hiring, matching the SEC records' "does not establish employer status" wording.
- **What to avoid:** a second record for a company the dataset already has. Search the `sec-*` records by name and ticker before creating any issuer record.

## PMI lead (no verdict, not proposed)

- **What pmi.org shows:** I found no statement of organization type on /about, the CAPM page or /about/leadership-governance. Each shows "© 2026 Project Management Institute", and the CAPM page's credential JSON-LD names no issuer.
- **A possible public source:** /about/annual-reports links PMI's "Annual Report & Consolidated Financial Statements" (2024 and earlier), hosted on flipsnack.com. I did not open them. The notes to those statements, or an IRS Tax Exempt Organization Search or Form 990 lookup, would likely state PMI's legal form and tax status.
- **Until then:** `organization_type` "nonprofit" would claim more than pmi.org shows, so leaving PMI out was right. The `draper` record is the precedent: its "nonprofit" type comes from the organization's own "independent nonprofit" wording.

## Not done

- No sec.gov fetch in this first pass. The `sec-789019` and MSFT link relied on the record's own `sec-ticker-exchange` evidence and Microsoft's investor page. The SEC file itself was reopened in the follow-up below.
- I did not open the PMI financial statements or any IRS lookup.
- My browser tab (tab-7) was left open on a mass.gov page. The scratch copy for the dry run is in my reviewer scratch folder, outside the repo.

## Follow-up: Microsoft re-proposals, batches 45 and 46

**Summary.** Both re-proposals are **accepted**. `sec-789019` gets `website_url` https://www.microsoft.com/, and the Azure Solutions Architect Expert certification gets `facts.issuer_organization_id` `sec-789019`. A dry run on a scratch copy of HEAD 92ed0fe applied both lines cleanly. `check_public_dataset.py` passed with 3010 records and 477 sources. The real repo has 475 sources; the two added are the new ones from these batches.

| Batch | Lines | Accepted |
|---|---|---|
| 45-company-website-url-microsoft | 1 | 1 |
| 46-certification-issuer-organization-id-microsoft | 1 | 1 |

**Baseline at HEAD 92ed0fe:**
- Both proposals pin this commit, and `check_proposals.py` passes on both.
- `sec-789019.website_url` is null and `not_researched`.
- The certification's `facts.issuer_organization_id` is null and `not_researched`.
- No `microsoft` organization record exists. `sec-789019` is the only Microsoft organization record.
- Neither new source ID (`org-site-microsoft-investor-relations`, `org-site-microsoft-learn-credentials`) is registered, and neither URL is in `sources.json`.
- The Learn credentials entry is the same one batch 37 offered. It was never registered, because that line was held.

**Pages, 2026-12-18 UTC, built-in browser, read only:**

| Time | URL | What I saw |
|---|---|---|
| ~06:32 | https://www.microsoft.com/en-us/investor/default | Canonical is the same URL. Text "Microsoft Corp (MSFT)". Banner link with aria-label "Microsoft" to https://www.microsoft.com. Footer "© Microsoft 2026". The investor "SEC Filings" page shows no CIK in its text. |
| ~06:32 | https://www.sec.gov/files/company_tickers_exchange.json (the `sec-ticker-exchange` source) | 10,344 rows. The only MSFT row is [789019, "MICROSOFT CORP", "MSFT", "Nasdaq"]. |
| ~06:33 | https://learn.microsoft.com/en-us/credentials/ | Canonical is the same URL. H1 "Microsoft Credentials". Banner link with aria-label "Microsoft" to https://www.microsoft.com. Footer "© Microsoft 2026". |

**Identity chain.** The certification page (Microsoft Learn, © Microsoft) links to microsoft.com. Microsoft's investor site on microsoft.com names "Microsoft Corp (MSFT)". The SEC ticker file maps MSFT to CIK 789019, "MICROSOFT CORP". That CIK is `sec-789019`, whose evidence locator reads "CIK 0000789019; MSFT".

**Apply order:** apply 45 before or together with 46, so the microsoft.com link to `sec-789019` is in the dataset when the certification points to it. Both batches use `set` mode with their own `new-sources.json`.

**Correction to the first pass.** The batch 37 `microsoft` verdict says the ticker MSFT is "in receipts/01-sec-identities.json". That receipt lists only the record ID and CIK. The ticker is in the `sec-789019` record's own `sec-ticker-exchange` evidence locator, and today's SEC file confirms it. The verdict (duplicate) does not change. I corrected the same wording in this note's page table above. I did not edit the committed batch 37 `verdicts.jsonl`.

## Follow-up: technology vendor_id, batch 49

**Summary.** Both lines are **accepted**: TypeScript gets `facts.vendor_id` `sec-789019` (Microsoft), and Swift gets `sec-320193` (Apple Inc.). One packaging fix is needed: **apply without this batch's `new-sources.json`**. Both URLs are already registered. https://www.typescriptlang.org/ is `lex-verified-typescript`, and https://www.swift.org/about/ is `lex-verified-swift-language`. With `new-sources.json`, the apply script stops, because the URL matches two entries; I reproduced this in a dry run. Without it, both lines resolve to the existing entries. A dry run on a scratch copy of HEAD 2965a5e applied both lines, and `check_public_dataset.py` passed with 3010 records and 483 sources, the same as the repo. The React hold is correct.

| Batch | Lines | Accepted |
|---|---|---|
| 49-technology-vendor-id | 2 | 2 |

**Baseline at HEAD 2965a5e:**
- `check_proposals.py` passes.
- Both target fields are null and `not_researched`.
- No technology record has a `vendor_id` yet, so these are the first.
- `sec-789019` is the only Microsoft organization record; batch 45 gave it `website_url` https://www.microsoft.com/.
- `sec-320193` is the only Apple record. Its own evidence: display_name "Apple Inc.", locator "CIK 0000320193; AAPL", source `sec-ticker-exchange`.

**Pages, 2026-12-18 UTC, built-in browser, read only:**

| Time | URL | What I saw |
|---|---|---|
| ~06:40 | https://www.typescriptlang.org/ | Footer renders "© 2012-2026 Microsoft" and "Made with ♥ in Redmond, Boston, SF & Dublin". Footer Privacy and Terms of Use links go to go.microsoft.com. The release blog links to devblogs.microsoft.com/typescript. |
| ~06:41 | https://www.swift.org/about/ | Canonical is the same URL; heading "About Swift". Footer "Copyright © 2026 Apple Inc. All rights reserved." and "Swift and the Swift logo are trademarks of Apple Inc." The body says the project is open source under Apache 2.0 and led by a Core Team. |
| ~06:42 | https://react.dev/ | Footer "Copyright © React a Series of LF Projects, LLC and its contributors." Footer links go to react.foundation and lfprojects.org policies. A page item reads "The React Foundation: A New Home for React Hosted by the Linux Foundation". |
| ~06:43 | https://www.sec.gov/files/company_tickers_exchange.json | [320193, "Apple Inc.", "AAPL", "Nasdaq"], and [1326801, "Meta Platforms, Inc.", "META" / "METAM"]. |

**TypeScript locator.** The proposal quotes "© 2012- 2026 Microsoft" with a space after the hyphen. The page renders "© 2012-2026 Microsoft"; the HTML has comment nodes between the parts. If you use a locator override, use: `site footer: "© 2012-2026 Microsoft" with "Made with ♥ in Redmond, Boston, SF & Dublin"`.

**Is vendor_id a fair reading for open-source languages?** Yes, for these two. Swift is the clearer case: the official site names Apple as both copyright holder and trademark holder. For TypeScript the footer copyright is, strictly, the site's copyright. But Microsoft is the only holder named, and the site uses Microsoft's own privacy statement and terms, so Microsoft runs the official project site. That is enough for "vendor" in the sense of owner and steward. It is not enough for "seller".

**Proposed convention note for `facts.vendor_id`:**
1. **Who it names.** The organization that the technology's own official site names as its copyright holder or trademark holder, when that is a single organization that also runs the site, for example through its privacy statement and terms.
2. **What it does not mean.** It does not mean the technology is sold, proprietary or licensed by that organization. The licence and community governance are separate facts.
3. **Foundations and standards bodies.** If the official site names a foundation, a series LLC, a standards body or a community, use that body only if it has its own organization record. Otherwise leave `not_researched`. Examples: React names LF Projects; SQL is an ISO standard.
4. **No fallback.** Never fall back to the original creator or the largest contributor. React is the example: it is not Meta.
5. **Dates.** Always set `as_of`, and recheck when stewardship moves.

**React hold.** Correct. react.dev now names "React a Series of LF Projects, LLC" (Linux Foundation) as the copyright holder, not Meta, even though `sec-1326801` (Meta Platforms, Inc.) exists. Linking React to Meta would be the creator fallback the convention rules out. I did not check the Docker or "others" holds.
