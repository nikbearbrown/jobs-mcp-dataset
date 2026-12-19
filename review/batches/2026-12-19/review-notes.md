# Review of the 12 exact-value proposals from the 2026-12-19 queue

**Summary.** On 2026-12-19 I reviewed all 12 `field_value` lines in [review/to-review/2026-12-19](../../to-review/2026-12-19/README.md) and accepted 11. One line is held as needs_evidence: the CSAIL focus area. I narrowed two accepted lines before applying them (Luminous, Balskus). I filled in two schema-required fields on every accepted route. The 16 `source_only` lines were not reviewed and stay in the queue.

| Batch | Field | Proposed | Accepted and applied | Held |
|---|---|---:|---:|---|
| [01-company-recruiting-routes](01-company-recruiting-routes/verdicts.jsonl) | company `recruiting_routes` | 4 | 4 | none |
| [03-lab-recruiting-routes](03-lab-recruiting-routes/verdicts.jsonl) | lab `recruiting_routes` | 3 | 3 | none |
| [05-certification-renewal](05-certification-renewal/verdicts.jsonl) | certification `facts.renewal` | 1 | 1 | none |
| [07-lab-focus-areas](07-lab-focus-areas/verdicts.jsonl) | lab `focus_areas` | 4 | 3 | mit-csail (needs_evidence) |

Queue batches 01 and 02 both propose company routes, so they are reviewed together as batch 01 here. Each verdict line records:
- the reason;
- the locator I checked;
- for routes, the exact value applied and every change from the proposer's line.

Receipts are under `receipts/2026-12-19-*.json`.

## Method

This was an independent review. I did not write these proposals, and I did not open the proposer's scripts, page copies or notes beyond the JSONL lines themselves.

- **Repository checks.** I read CONTRIBUTING.md, review/PASSES.md, the `recruiting_routes`, `focus_areas` and `facts.renewal` definitions in `dataset/record.schema.json`, `scripts/apply_reviewed_batch.py`, and batches 2026-12-18/04, 21, 26 and 97 for house style. origin/main is still 8b9b1aba, the proposals' base commit. No dataset file changed between that commit and this branch before this review. Every target field was empty and had the status the proposal recorded.
- **Fetching.** Every linking page, route target and topic page was fetched once with curl. Settings: `-L`, up to 10 redirects, a 40 s timeout, a generic desktop Chrome User-Agent, Accept and Accept-Language headers only, about 0.6 s between requests. The saved HTML was parsed with `python3 -I` and the standard library HTMLParser. For each page I read the title, the H1 to H3 headings, the meta descriptions and every recruiting-related anchor: its text, its resolved href and the landmark it sits in (header, nav, main, footer). Nothing was logged into, submitted or accepted, and I opened no browser.
- **Sources.** Nine new sources are registered by the batches' `new-sources.json` files. Two sources already in the registry are reused, and their reuse lines are widened, keeping every existing exclusion:
  - `org-page-axoft-about` now also covers a navigation link to a recruiting page.
  - `ms-cert-azure-administrator-associate` now also covers the renewal period restated as a fact.
- **No vacancy details.** No job titles, counts, pay, names or contact details appear in any file of this review.

## Fetch log (UTC, 2026-12-19)

Every URL answered HTTP 200 with no redirect.

| Time | URL | sha256 (first 16) |
|---|---|---|
| 16:52:38 | https://axoft.us/ | d0bcafc2228366be |
| 16:52:39 | https://axoft.us/about | 4f87ccf4c507a8e7 |
| 16:52:40 | https://www.codemetal.ai/ | 606c5a69baa5ca69 |
| 16:52:41 | https://www.codemetal.ai/company | eecfe1d5c4466268 |
| 16:52:42 | https://dephy.com/ | f2cb27000ae64a84 |
| 16:52:43 | https://dephy.com/about | 8fb5dbc758a78ff5 |
| 16:52:44 | https://apply.workable.com/dephy/ | 193a11d81e166d81 |
| 16:52:45 | https://luminousrobotics.com/ | 5ca612d2c65cef13 |
| 16:52:46 | https://luminousrobotics.com/careers | a6432c7621860d00 |
| 16:52:47 | https://neu-autonomy.github.io/lab_website/ | 7be0f92c0f7a08d2 |
| 16:52:48 | https://neu-autonomy.github.io/lab_website/joinus | b9ef29bff9e97283 |
| 16:52:49 | https://neu-autonomy.github.io/lab_website/research/ | 7f2fd8266a7714a4 |
| 16:52:49 | https://www.microbialchemist.com/ | 913065863bf63542 |
| 16:52:50 | https://www.microbialchemist.com/job-postings | eb340e57a79ab076 |
| 16:52:51 | https://govlab.hks.harvard.edu/ | cbce15a954341ee9 |
| 16:52:53 | https://govlab.hks.harvard.edu/working-at-gpl/ | 0a3cacf4a57741bb |
| 16:52:54 | https://learn.microsoft.com/en-us/credentials/certifications/azure-administrator/ | 9f89f3bb55890994 |
| 16:52:55 | https://www.csail.mit.edu/research/machine-learning | 8379d46343a8f1ba |
| 16:52:56 | https://mrl.mit.edu/about-mrl | f64fd19b0cc37c0f |
| 16:52:57 | https://www.mtl.mit.edu/mission | 2013c28d8d0a1e31 |

## Changes made to the proposer's lines

The original lines are unchanged in the queue folder. The batch `proposals.jsonl` files hold the lines as applied, and each verdict lists its changes in `reviewer_changes`.

1. **verified_on and verification_status on all seven routes.** The schema requires both on every route item, but the queue lines left them out. They are set to `2026-12-19` and `verified`, from this review's own fetch. Batches 26 and 97 use the same convention.
2. **Luminous scope and locator narrowed.**
   - **What was proposed:** the scope "including co-op and internship categories", and a locator citing the page's "Internships" category.
   - **Why it was narrowed:** that category is a filter tab whose count follows the roles listed today. It records current vacancies, not a standing internship or co-op program. Downstream, the Jobs MCP treats intern or co-op words in a route's scope or locator as an official internship-program signal, so leaving them in would publish an unsupported claim.
   - **What was applied:** the scope "Employer careers page on its own domain. Current vacancies not verified." and a locator describing the header-navigation link (`locator-overrides.json`).
3. **Two labs' link_ownership set to employer.** The proposer left it null for the Northeastern Autonomy & Intelligence Laboratory and the Balskus group. Both pages are on the lab's own site, which is the record's `website_url`. Batch 97 recorded a unit's own page as `employer`. A null value would present the lab's own page as ownership not established.
4. **Balskus locator replaced.**
   - **The gap:** the proposer's locator also said the lab site is linked from a Harvard Chemistry faculty profile. I did not recheck that link.
   - **The replacement:** the homepage link "Join our team!", which I did check.

## Held

- **mit-csail `focus_areas` (needs_evidence, not rejected).**
  - **What the page supports:** the cited page is CSAIL's Machine Learning research-area page, so the tag is true.
  - **Why it is held:** CSAIL has many research areas. Marking `focus_areas` populated with this one tag would present machine learning as the laboratory's focus.
  - **Next step:** propose a representative set from CSAIL's own research-area index.

## Leads noticed, not recorded

- **Hosted job boards:** Axoft's and Code Metal's careers pages link to employer boards on Polymer and Ashby. Both routes are recorded as `official_careers_page` with `ats_provider` null, as proposed. Recording the board hosts would be a separate line.
- **Northeastern lab co-op route:** the Join Us page also gives current Northeastern undergraduates a route into the lab as researchers or co-ops. This is a lab-stated joining route, not a co-op program record. It is not recorded here, and a separate pass could judge it.
