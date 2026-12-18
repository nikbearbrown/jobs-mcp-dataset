# Review notes: batch 98, academic-unit `description` from the unit's own About, Mission, Overview or Research page

Independent review, 2026-12-18.

- **HEAD:** `3d3df34` (branch dataset/2026-12-18-reviewed-batches-2). **Proposal base:** `c1b45b9`.
- Since the base, five targets changed: bc-chemistry, bu-cds, bu-sargent, harvard-hbs and harvard-hms-cellbio. All five changes came from batch 97's recruiting routes, and none touches `description`.
- Model agreement is not validation. Every verdict comes from my own fetch and reading of the page. I did not open the proposer's scratch folder or any other reviewer's folder.

## Tally

- **Accepted: 28.**
- **Rejected: 2,** each with an exact reworded sentence (below): harvard-hbs and tufts-vet.
- **Needs more evidence: 0. Conflict: 0. Not reviewed in time: 0.**
- **Locator overrides: 3,** given below and already written as `checked_locator` in verdicts.jsonl.
  - bu-cds: requested. The anchor quoted a year.
  - harvard-government and northeastern-coe: clarity only. Each drops a promotional heading from public evidence.
- **Source corrections: 1** reuse line (bu-cds). There are no title corrections, and there are no reuse lines because `reused-sources.json` is `{}`.

## Method

1. **Fetch.**
   - I fetched each of the 30 record `website_url` pages and each of the 30 cited pages once with curl, in order, one request at a time, about 1.0-1.5 s apart (18:46:11-18:47:23 UTC).
   - Each fetch used a generic desktop Chrome User-Agent with only Accept and Accept-Language headers (no contact details), `-L` and `--compressed`.
   - For the held spot-checks I made 8 more requests (18:47:25-18:47:33 UTC).
   - All 68 returned HTTP 200 with no redirect. None was a challenge page (I scanned for Cloudflare, Incapsula-incident, CAPTCHA and "access denied" strings).
   - I used no browser and did not fetch sec.gov. I did not contact the four hosts that refused in batch 89c.
2. **Link check.** On each `website_url` page I resolved every `<a href>` and matched it to the cited URL, normalising the host's `www` and the trailing slash.
   - All 30 cited pages are linked from the record's own homepage, on the unit's own site.
   - mit-school-of-engineering's homepage links `/about/`, which is the cited `/about` with a trailing slash.
3. **Parsing** (`python3 -I`, BeautifulSoup/lxml, in my scratch folder).
   - I removed script, style, noscript, nav, header, footer, template and svg elements.
   - I counted non-empty `p` elements in source order, skipping any `p` inside h1-h3. The heading is the nearest preceding h1-h3.
   - All 30 locators match on overall position, position under the heading and heading text.
   - Each anchor (the "beginning" words) matches exactly one paragraph, the cited one.
4. **Copying check.** For every value, and for my two reworded sentences, I computed the longest shared word run against the whole page text.
   - The page text was the visible text with nav, header and footer kept, plus every meta `content` and the title.
   - Text was lower-cased, hyphens, slashes and dashes were split, "&" was read as "and", and punctuation was dropped.
   - Every value is at 4 words or fewer. Each line's longest run is in its verdict reason. My figures equal the proposer's for all 30.
5. **Record state at HEAD.** All 30 records have `description.value` null, empty evidence and `value_status.description` `not_researched`.
   - Display names, website_urls and `host_organization_id` fit the pages.
   - Every parent named in a value is named in its cited paragraph, and each fits the host: Harvard Medical School, MIT, Northeastern University, Tufts University and UMass Boston.
6. **Sources.**
   - None of the 30 new IDs or URLs is in `dataset/sources.json` at HEAD. I checked after normalising scheme, `www` and the trailing slash, and also with a looser path match.
   - Each new URL is cited once and equals its proposal URL exactly.
   - Titles are plain and name the host, either in the unit name or in parentheses.
   - `scripts/check_proposals.py` reports "30 candidate lines pass format checks".
7. **Schema.** `dataset/record.schema.json` `unit_kind` enum at HEAD is `school, college, department, faculty, division, other`.
   - **There is no `program` value,** although the brief lists one.
   - So "program" (mit-anthropology) can only be expressed as `other` in the record.
8. **Contact details.** No batch file or verdict quotes an email, phone or street address.
   - Some cited pages carry them: the harvard-eps chair's signature, the hsph-environmental-health banner address, and the bu-vim and umass-boston-school-for-environment contact lines. None is used.

## Fetch log (all 68 requests, 2026-12-18, in order)

`__home` = the record's `website_url`; `__cited` = the proposal URL. The final URL equals the requested URL in every row.

| # | Time (UTC) | Key | HTTP | Redirects | sha256 (first 16) |
|---|---|---|---|---|---|
| 1 | 18:46:11 | bc-chemistry__home | 200 | 0 | 3abec40a353980ef |
| 2 | 18:46:12 | bc-chemistry__cited | 200 | 0 | 4e19a72affa71fd6 |
| 3 | 18:46:13 | brandeis-biology__home | 200 | 0 | 57490d16ed0314e8 |
| 4 | 18:46:15 | brandeis-biology__cited | 200 | 0 | 7ea2f34921bc497b |
| 5 | 18:46:16 | bu-cds__home | 200 | 0 | d2e749ad60ac2a5a |
| 6 | 18:46:17 | bu-cds__cited | 200 | 0 | b71038470febb896 |
| 7 | 18:46:18 | bu-dental__home | 200 | 0 | 1ffdba56fe358ebf |
| 8 | 18:46:19 | bu-dental__cited | 200 | 0 | a89b556a0aa58c54 |
| 9 | 18:46:20 | bu-ppb__home | 200 | 0 | b0f23b7bdc672d04 |
| 10 | 18:46:21 | bu-ppb__cited | 200 | 0 | 60c9d765a80f34ca |
| 11 | 18:46:23 | bu-sargent__home | 200 | 0 | 4388576b332fed09 |
| 12 | 18:46:24 | bu-sargent__cited | 200 | 0 | ba98ad702835be75 |
| 13 | 18:46:25 | bu-vim__home | 200 | 0 | b00d2a80e9d2cec0 |
| 14 | 18:46:26 | bu-vim__cited | 200 | 0 | 7150364cbfa2955e |
| 15 | 18:46:27 | harvard-eps__home | 200 | 0 | 8e5bbac1656ce6ad |
| 16 | 18:46:28 | harvard-eps__cited | 200 | 0 | 96c85c02391b1b4c |
| 17 | 18:46:29 | harvard-government__home | 200 | 0 | 4523ae0a7b8bc1ab |
| 18 | 18:46:31 | harvard-government__cited | 200 | 0 | c490343ec2e77b68 |
| 19 | 18:46:32 | harvard-hbs__home | 200 | 0 | bdfeec94d7a86aa7 |
| 20 | 18:46:33 | harvard-hbs__cited | 200 | 0 | 559df11bccd2450f |
| 21 | 18:46:35 | harvard-hls__home | 200 | 0 | fce789c52b4f4ade |
| 22 | 18:46:36 | harvard-hls__cited | 200 | 0 | 03e5bc455f0a5049 |
| 23 | 18:46:37 | harvard-hms-cellbio__home | 200 | 0 | cfc9b59e42cc369e |
| 24 | 18:46:39 | harvard-hms-cellbio__cited | 200 | 0 | 9acf165ff5d3c510 |
| 25 | 18:46:40 | harvard-hms-microbiology__home | 200 | 0 | a072860003d59c18 |
| 26 | 18:46:41 | harvard-hms-microbiology__cited | 200 | 0 | 05b1975785e4e9d0 |
| 27 | 18:46:43 | harvard-hsph-environmental-health__home | 200 | 0 | e71c5af325e7fbcf |
| 28 | 18:46:44 | harvard-hsph-environmental-health__cited | 200 | 0 | 8afdd47db42f8614 |
| 29 | 18:46:45 | mit-aeroastro__home | 200 | 0 | cd58c1e9f80f35f9 |
| 30 | 18:46:46 | mit-aeroastro__cited | 200 | 0 | 3bccd7a89f776a32 |
| 31 | 18:46:47 | mit-anthropology__home | 200 | 0 | c37f206978ad245f |
| 32 | 18:46:48 | mit-anthropology__cited | 200 | 0 | 334216e04c80aeff |
| 33 | 18:46:49 | mit-cee__home | 200 | 0 | e87d4565d57289a2 |
| 34 | 18:46:51 | mit-cee__cited | 200 | 0 | 53ee03e952033884 |
| 35 | 18:46:52 | mit-economics__home | 200 | 0 | f85710161b13a9fd |
| 36 | 18:46:53 | mit-economics__cited | 200 | 0 | 7da3e3d0629ee37f |
| 37 | 18:46:54 | mit-school-of-engineering__home | 200 | 0 | bbb6b50364274968 |
| 38 | 18:46:55 | mit-school-of-engineering__cited | 200 | 0 | e8f0edfe324f8177 |
| 39 | 18:46:56 | northeastern-coe__home | 200 | 0 | c50ba454348ed0e9 |
| 40 | 18:46:57 | northeastern-coe__cited | 200 | 0 | 9acee04054c94cad |
| 41 | 18:46:58 | northeastern-dmsb__home | 200 | 0 | 3d831f750444a030 |
| 42 | 18:47:00 | northeastern-dmsb__cited | 200 | 0 | b43c043d58e0925b |
| 43 | 18:47:01 | northeastern-khoury__home | 200 | 0 | 698c896310d3ee6f |
| 44 | 18:47:02 | northeastern-khoury__cited | 200 | 0 | 3e2f9aa1c82293f6 |
| 45 | 18:47:04 | northeastern-policyschool__home | 200 | 0 | f02fdd412a3b691b |
| 46 | 18:47:05 | northeastern-policyschool__cited | 200 | 0 | cba0fb4a179a03f2 |
| 47 | 18:47:06 | tufts-anthropology__home | 200 | 0 | 766887e2ff72a434 |
| 48 | 18:47:08 | tufts-anthropology__cited | 200 | 0 | 18b12b0b13429c0e |
| 49 | 18:47:09 | tufts-as__home | 200 | 0 | e8d733d39673e189 |
| 50 | 18:47:10 | tufts-as__cited | 200 | 0 | 483561df513067f2 |
| 51 | 18:47:11 | tufts-commhealth__home | 200 | 0 | 5d6f701354f67a07 |
| 52 | 18:47:12 | tufts-commhealth__cited | 200 | 0 | 00483e4f515bbd3d |
| 53 | 18:47:13 | tufts-medicine__home | 200 | 0 | 404dbf96ca49e52a |
| 54 | 18:47:14 | tufts-medicine__cited | 200 | 0 | 98fbaece3d05bff5 |
| 55 | 18:47:18 | tufts-sociology__home | 200 | 0 | 0836508253d55bf4 |
| 56 | 18:47:19 | tufts-sociology__cited | 200 | 0 | 73dec3989c821d60 |
| 57 | 18:47:20 | tufts-vet__home | 200 | 0 | 108916b633f21d53 |
| 58 | 18:47:21 | tufts-vet__cited | 200 | 0 | 51c91d96839eff52 |
| 59 | 18:47:22 | umass-boston-school-for-environment__home | 200 | 0 | a2e87db6892e127b |
| 60 | 18:47:23 | umass-boston-school-for-environment__cited | 200 | 0 | 0f0319ceb1147a82 |
| 61 | 18:47:25 | brandeis-biochemistry__home | 200 | 0 | 6d4e817ff03ad2bb |
| 62 | 18:47:26 | umass-boston-biochemistry__home | 200 | 0 | 933ccbf8dec3eaa0 |
| 63 | 18:47:27 | bu-pardee__home | 200 | 0 | 12ae4768450d08b9 |
| 64 | 18:47:28 | mit-history__home | 200 | 0 | 5698060863bd2c64 |
| 65 | 18:47:29 | tufts-bme__home | 200 | 0 | c9aa3e9ffa34da7e |
| 66 | 18:47:31 | brandeis-biochemistry__depthome | 200 | 0 | abe4e59b39a2a17a |
| 67 | 18:47:32 | bu-pardee__about | 200 | 0 | 8149a268edbb60f4 |
| 68 | 18:47:33 | mit-history__about | 200 | 0 | cc9c5a539d1b30d0 |

## Locator overrides (one JSON object; already the `checked_locator` in verdicts.jsonl)

```json
{"bu-cds": "About CDS page, second paragraph of body text (the second under the heading \"About CDS\"), the one containing \"degree-granting academic unit\"",
 "harvard-government": "Why the Department of Government page, third paragraph of body text (the third under the page's opening banner heading), beginning \"We have strength\"",
 "northeastern-coe": "About page, second paragraph of body text (the second under the page's opening heading), beginning \"The College of\""}
```

- **bu-cds (requested).** The proposed anchor, "Founded in 2019,", puts a year into public evidence.
  - The new anchor is a phrase in the same paragraph, the unit's self-designation.
  - It occurs only in paragraph 2. Paragraph 3 says "this unique academic unit", not "degree-granting".
- **harvard-government (clarity).** The proposed locator quotes the banner heading "World-class resources. A wide range of ...". The override keeps the position and drops the superiority claim.
- **northeastern-coe (clarity).** The proposed locator quotes "We are a leader in experiential ...". The override keeps the position and drops the claim.

The other 27 locators are right as proposed.

## Source corrections (one JSON object: `reuse` replacements in new-sources.json; no title corrections)

```json
{"org-page-bu-cds-about": {"reuse": "Name, link and a short paraphrased self-description (About CDS page, second paragraph under \"About CDS\", the one containing \"degree-granting academic unit\") only; no other page text."}}
```

- The other 29 reuse lines name the page and the paragraph used, and need no change.
- `reused-sources.json` is `{}`, which is right: no cited URL is already registered.

## Rejected lines: reworded sentences

- **harvard-hbs.** "Influencing business and management practice" is the paragraph's claim of influence "worldwide". It describes the school's effect on others, not what it does, so it is promotion under the rules.
  - Reworded from the same paragraph 1, with the year, the Industrial Revolution and "more than a century" dropped. "Working to" keeps the aim an aim.
  - Longest shared run 4: "to educate general managers".
  > A business school, founded to educate general managers for large organizations, that is now a global learning community working to benefit society.
- **tufts-vet.** The paragraph is "committed to serving the needs of Massachusetts and New England through" four activities. The proposed value states that commitment as fact, and limits the school's research and education to the region.
  - Reworded with the commitment kept as an aim.
  - Longest shared run 4: "research clinical care and". "Massachusetts and New England" is a proper name.
  > A Tufts University veterinary school whose teaching, research, clinical care and community service aim to serve Massachusetts and New England.

## Decisions on the proposer's flagged points

**Thin values**

- **harvard-hls: accepted.** Once the superlatives are stripped, the paragraph still says plainly what the school does: it offers learning and scholarship across subjects in law and justice. That is true, describes the whole school and carries no promotion. A mostly promotional paragraph may be used as long as only its facts reach the value.
- **mit-economics: accepted.** The paragraph names economics education, research and public service, once "leading role" is removed. The value is thin but whole-unit and factual.
- **tufts-medicine: accepted.** It trains health care providers and researchers. It is thin and names no research areas, but it is true.
- **harvard-hbs: rejected.** "Influencing business and management practice" is an influence claim, so it is promotion. See the reworded sentence above.

**Student-facing paragraphs**

- **bu-dental: accepted.** The paragraph is third-person and lists every program the school offers (DMD, Advanced Standing, all specialty certificates and degrees). It says what the unit teaches as a whole. Its student-facing heading does not make it admissions text.
- **northeastern-dmsb: accepted, narrow.** It describes the learning model, but it covers all the school's students and says what the school teaches: business, with theory put into practice. A fuller description would need a different paragraph.
- **tufts-commhealth: accepted.** The paragraph lists what every student analyzes through the required courses and internship. That is the department's whole curriculum, so it passes the courses test.
- **tufts-anthropology: accepted.** The paragraph opens with what the department studies as a whole: global human experience across five approaches, with diverse questions and topics. The value's four course topics are explicitly examples ("such as", matching the paragraph's "for example").

**Page choices**

- **harvard-government, "Why the Department of Government": accepted.** The page sits under `/about/` and is linked from the homepage. The cited paragraph is third-person and lists the department's fields of teaching and research. It is not admissions or a welcome. A clarity locator override is given above.
- **tufts-vet, Welcome page: acceptable page** (a third-person overview, not a dean's letter). The line is rejected on wording, not on the page.
- **northeastern-dmsb, "Introduction" (`/explore/`): acceptable.** It is the school's own overview page.
- **brandeis-biology, Mission Statement on the Department Values page: accepted.** A mission paragraph describes the whole unit, and the value keeps its aims as aims.

**Unit-kind words**

- **mit-anthropology, "program": accepted.** The cited paragraph says "Our program" and paragraph 4 says "The Anthropology program", the same precedent as STS in 89f.
  - Record `unit_kind` is `department`, and the schema has no `program`.
  - Whether the record should become `other` is a separate identity item, not part of this batch.
- **bu-cds, "faculty": accepted.** It is the unit's own name ("Faculty of Computing & Data Sciences") and its record `unit_kind`. The paragraph also says "academic unit".
- **northeastern-policyschool, "school": accepted.** It is the unit's own designation in the paragraph and display name.
  - Record `unit_kind` is `department`. Under the 2026-12-18 owner rule (use the unit's own designation when the schema supports it), `unit_kind` should probably become `school` in a separate field batch.
  - **The same applies to umass-boston-school-for-environment** (description says "school", `unit_kind` `department`), which the proposer did not flag.
- **mit-economics, "department": accepted.** The record display name is "Department of Economics", and paragraph 3 of the same page says "The department's work".
- **bu-sargent ("college", "health and rehabilitation sciences") and northeastern-khoury ("computer sciences college"): accepted.** The words come from the unit's own name, which is already its record identity and its designation; nothing in the paragraphs contradicts them.
  - Note for consistency: the proposer held bu-pardee because its About paragraph "names no subject". By the same name-based reasoning, a later pass could use it (see the held spot-checks below).

**Later paragraphs**

- **bu-ppb, paragraph 5: accepted.** Paragraph 1 is a mission with no subject, and paragraphs 2-4 are promotion and community text. Paragraph 5 is the first to name the department's sciences and its training programs.
- **harvard-hsph-environmental-health, paragraph 7: accepted.** Paragraph 6 is promotion.
  - Paragraph 12 ("The Department pursues innovative research and offers interdisciplinary training in environmental health ...") would also cover teaching. That is an option, not a requirement.
- **harvard-eps, "Our Mission" paragraph: accepted.** It is correctly chosen over the chair's signed welcome letter on the same page. "Addressing societal issues through research and education" plainly says what the department does; it is not an influence claim.

**bu-cds anchor:** replaced with the year-free anchor "the one containing \"degree-granting academic unit\"", with a matching reuse line (above).

**Other wording notes on accepted lines** (none is a material change):

- bu-vim: "harmful" for "aberrant"; "abnormal" would be closer.
- harvard-hms-cellbio: "translating findings into therapies" for "dedicated to translating their discoveries for therapeutic benefit".
- mit-cee: "educates" for "Our goal is to educate and train". This is the plain activity of a degree-granting department, not an outcome.

## Held lines: spot-check of 5 (fetched 18:47:25-18:47:33 UTC, all HTTP 200, no redirect)

| Record | Finding | Hold |
|---|---|---|
| brandeis-biochemistry | The record `website_url` is the BS in Biochemistry page (degree requirements and course advice only), and it links no unit About, Mission or Overview page. Its "About" links go to brandeis.edu/about (university-wide). The department's own homepage, `/biochemistry/index.html`, has a field definition, a faculty-honours paragraph and program lines, but no whole-unit description. | Correct. The `website_url` should probably point to `/biochemistry/index.html`; that is a separate identity fix. |
| umass-boston-biochemistry | The page is headed "Welcome to the Biochemistry Program". The program is offered by the Departments of Biology and Chemistry, and it offers a BS and a certificate. The record is "Department of Biochemistry", `department`. The only unit link is the program's Research & Impact page. | Correct: identity conflict; keep in review. |
| bu-pardee | The About page's paragraph 1 is an aim ("improving the human condition") delivered through education, research and initiatives, with promotion ("path-breaking", "real-world difference"). The rest is an invitation, dean, benefactor, faculty and staff blurbs. | Correct under the proposer's rule. A later pass could use the paragraph with "global studies" taken from the unit's name, as bu-sargent and northeastern-khoury do, if the owner accepts name-derived subjects. |
| mit-history | The About page has contact details, a blurb for the journal, a support line and a diversity link. The homepage has news and video items. Neither has a unit description. | Correct |
| tufts-bme | The department page has only program and track blurbs. Its About and Mission links are the School of Engineering's (`/about`, `/about/mission`), not the department's. | Correct |

## Not checked or changed

- I did not review the other 26 held lines. The four 403-host holds (harvard-math, mit-be, mit-linguistics, mit-physics) were not refetched, and I sent no request to those hosts.
- I did not apply the `unit_kind` questions (mit-anthropology, northeastern-policyschool, umass-boston-school-for-environment) or the brandeis-biochemistry `website_url` fix. Each belongs in its own batch.
- **Read only:** I changed no records, sources, receipts, scripts or git state. In this folder I wrote only `verdicts.jsonl` and `review-notes.md`.
- **Scratch:** `<scratch>/reviewer-98/` holds the fetched HTML (`html/`), `fetchlog.jsonl`, `jobs.json` and the parsing scripts (`scripts/`).
