# Batch 116: academic-unit `recruiting_routes` from parent site-wide navigation (BU Questrom departments, Northeastern College of Science departments, Northeastern Policy School)

Base commit: `b3f29218a13f7f84a579d5d27f245e9af276d9c0` (HEAD of `dataset/2026-12-18-reviewed-batches-2`, equal to `main`; HEAD did not change during the run). Proposer run 2026-12-21. Fetches ran from 05:33:36 to 05:36:36 UTC.

## Summary

- **Targets:** 11 units from `116-parent-route-targets.json`.
  - All 11 records have `recruiting_routes` `[]` and `value_status.recruiting_routes` `not_researched` at the base.
  - `git diff b3f29218 -- dataset/records/organizations/academic-units/` is empty.
- **Proposed: 6 lines**, one route item each. All 6 are `shared_or_parent_route` with `link_ownership` `parent`, and `ats_provider` and `board_key` are null on all 6.
  - Five College of Science departments: northeastern-biology, northeastern-chemistry, northeastern-mes, northeastern-physics and northeastern-psychology. Each route goes to the college's postdoctoral page, https://cos.northeastern.edu/research/postdoctoral-training-program/, linked from the COS site-wide header.
  - northeastern-policyschool. Its route goes to the CSSH faculty hiring page, https://cssh.northeastern.edu/cssh-people/faculty-positions/, linked from the CSSH site-wide "Explore CSSH" dialog.
  - No `official_careers_page` lines. This batch has no own-footer cases.
- **Held: 5** (`held.json`). These are the five BU Questrom departments: bu-questrom-is, bu-questrom-mo, bu-questrom-mppl, bu-questrom-otm and bu-questrom-si. None of the Questrom chrome on their pages carries a qualifying recruiting link (see "Points for the reviewer", item 3).
- **Sources:**
  - 0 new: `new-sources.json` is `{}`.
  - 6 reused (`reused-sources.json`). Each cited page is the unit's own registered `website_url` page. Every one needs the widened reuse line given below.
- **Checker:** `python3 scripts/check_proposals.py review/batches/2026-12-18/116-academic-unit-recruiting-routes-parent-navigation/proposals.jsonl` printed "6 candidate lines pass format checks. Sources and claims remain unverified."
- **No vacancy details.** No file in this batch records a job title, a count or a vacancy detail. No locator or reason names a person or gives a room, phone or email. Scopes say only what kind of page the route is.
- **No refusals.** All 14 requests answered HTTP 200. No host was stopped, and no page was a challenge, CAPTCHA or login wall.
- **Needs browser rendering:** none.

## Method

- **Reading.**
  - I read the brief, the batch 111 folder (proposals, new and reused sources, held items, notes, review notes and verdicts) and the batch 109 Questrom lines.
  - I read the `recruiting_routes` item definition for `academic_unit` in `dataset/record.schema.json` and `scripts/check_proposals.py`.
  - For consistency I read the parent records' routes (bu-questrom, northeastern-cos and northeastern-cssh) and the existing verified `parent` routes on academic units.
  - I did not open any other `prop-*` or `reviewer-*` folder.
- **Fetching.**
  - Each request was a `curl -L` GET with at most 10 redirects and a 30 s timeout.
  - Headers were a generic desktop Chrome User-Agent plus Accept and Accept-Language only. No email or other contact detail was sent.
  - Requests went one at a time, at least 2 s apart.
  - A wrapper refused the excluded hosts and would have stopped a host on its first 403, 429 or challenge page. None occurred.
  - There were 14 requests in all, at most 2 per unit (see "Fetch log").
  - Hosts contacted: `www.bu.edu`, `cos.northeastern.edu` and `cssh.northeastern.edu`.
  - Not contacted: `northeastern.wd1.myworkdayjobs.com`, `bu.silkroad.com`, `sec.gov` and the other excluded hosts.
  - No browser, no login, no form submitted and no terms accepted.
- **Shared targets.** Each shared target was fetched once and cited in every locator that uses it:
  - the COS postdoctoral page, for the five COS departments;
  - the Questrom Faculty page, read for the five Questrom holds.
- **Parsing.**
  - Pages are saved under `prop-116/pages/` and logged in `prop-116/fetchlog.tsv` in the session scratch folder.
  - They were parsed with `python3 -I`, using a standard-library HTMLParser script kept in a separate `scripts/` folder. For each anchor the script records the link text, the resolved href and the landmark chain from the HTML (header, nav, main, footer, dialog and div containers, with ids, classes, roles and aria-labels).
  - The menu label above each proposed link was checked in the raw HTML. For COS it is the `button` "Research" inside `li#menu-item-47229`. For CSSH it is the `div.toc__list-header` "People" in the TOC dialog.
- **Depth.** For each unit I read its `website_url` page, then each candidate target. For the Questrom holds I also read the Faculty page that the lead names. The COS department sites are single pages whose in-page navigation links only to anchors on the same page. The Questrom department pages' section navigation lists the sibling departments and, under MPPL, two seminar pages. No unit subpage is linked with recruiting words, so none was read.

## Rules applied

Brief rules 1 to 7, with the owner's decision of 2026-12-21.

- **The link.** It must be on the unit's own page. A link in the parent's site-wide chrome on that page now counts, recorded as a `parent` route. The link text must say jobs, careers, employment, positions, openings, faculty or staff searches, or "work at".
- **The target.** It must answer HTTP 200 and be a standing recruiting page or the parent's careers landing page that sends applicants to its openings. These do not count: HR office pages, student-facing pages, single dated searches, and pages behind a login.
- **Where a link sits.** A link one click further on, in the body of a parent page that is reached through parent chrome, is not on a page of the unit. It was not used.
- **Workday.** Workday links are on an excluded host. They were not fetched and are not proposed.

## Per-line link position and target

| Record | Linking page (source, fetched UTC, sha256) | Link text | Position (whose chrome) | Route URL | Target check |
|---|---|---|---|---|---|
| northeastern-biology | https://cos.northeastern.edu/biology/ (website_url `…/biology` → 1 redirect), 05:34:48Z, `08f05f9bdf621c48` | "Postdoctoral Training" | COS site-wide header: `header.site-header > div.site-header__inner > nav.site-header__navigation > div.primary-menu-container > ul#primary-nav > li#menu-item-47229` (menu button "Research") `> ul.sub-menu > li.sub-menu--1 > ul > li#menu-item-56344 > a` | https://cos.northeastern.edu/research/postdoctoral-training-program/ | 200 at 05:36:11Z, no redirect, `88c9877b66c366ff` (same as batch 111), title "Postdoctoral Training Program - Northeastern University College of Science", H1 "Postdoctoral Training Program", canonical equal to the URL |
| northeastern-chemistry | https://cos.northeastern.edu/chemistry-chemical-biology/, 05:35:47Z, `23cc29961ce8c65f` | "Postdoctoral Training" | same COS header chain | same | same single fetch |
| northeastern-mes | https://cos.northeastern.edu/marine-environmental-sciences/, 05:35:50Z, `6fa0b84fbb27710b` | "Postdoctoral Training" | same COS header chain | same | same single fetch |
| northeastern-physics | https://cos.northeastern.edu/physics/, 05:35:52Z, `4e7159b5698dbf99` | "Postdoctoral Training" | same COS header chain | same | same single fetch |
| northeastern-psychology | https://cos.northeastern.edu/psychology/ (website_url `…/psychology` → 1 redirect), 05:35:54Z, `0579cd6e20eb909c` | "Postdoctoral Training" | same COS header chain | same | same single fetch |
| northeastern-policyschool | https://cssh.northeastern.edu/policyschool/, 05:36:17Z, `1af966a38d20613c` | "Faculty Hiring" | CSSH site-wide "Explore CSSH" table-of-contents dialog, opened by the "Explore CSSH" button in the page's top navigation bar: `div.base__flex > div.base__nav > nav.toc.js--toc[role="dialog"] > ul.toc__list > li` (list header "People") `> div.basic-list > div.js--cursor > ul.basic-list__list > li.basic-list__list-item > a`. The same dialog is on the CSSH target page. | https://cssh.northeastern.edu/cssh-people/faculty-positions/ | 200 at 05:36:36Z, no redirect, `91d60411c988d00b`, title "Faculty Hiring - College of Social Sciences and Humanities - Northeastern University", H1 "Faculty Hiring", canonical equal to the URL |

The COS header menu, including `li#menu-item-56344` "Postdoctoral Training" under the "Research" button, is the same on all five department pages and on the postdoctoral page itself. Batch 111 also saw it on the COS homepage. It is the college's chrome, so for the departments it is the parent's chrome.

## Points for the reviewer (look here first)

1. **COS link wording (5 lines).**
   - The header link text is "Postdoctoral Training". Read literally, it contains none of rule 1's words.
   - I propose the lines anyway, for two reasons:
     - batch 111's reviewer accepted the target as a standing recruiting page for postdoctoral positions in the college (northeastern-cos's own route);
     - the brief's model scope for "a college-wide postdoctoral positions page, linked from the college's site-wide header" describes exactly this case.
   - If the wording test is applied literally, hold all five lines with that reason. There is no alternative: every other recruiting link on these pages is a body button to a Workday keyword search on the excluded host.
   - The scope follows the parent record's wording and adds the parent-route coverage: postdoctoral roles only, the whole college.
2. **Policy School (1 line).**
   - "Faculty Hiring" is read as naming faculty searches.
   - The target's title and H1 are "Faculty Hiring". Its body is a short invitation to candidates and one button, "CSSH Positions in Workday", which goes to a CSSH keyword search on the Workday board (not contacted).
   - It is not an HR office page: it has no mission, team, benefits or guidance for hiring managers. That is why I treat it as the college's careers landing page that sends applicants to its openings (rule 2).
   - The scope does not claim faculty-only coverage, because the Workday button searches all CSSH positions.
   - The parent record northeastern-cssh carries the same URL as an unverified Research Jobs route (`link_ownership` null). It is not changed.
3. **Questrom (5 holds).**
   - The lead and the brief's adjunct model scope expect the adjunct recruitment link to be in Questrom's site-wide navigation. It is not.
   - The Questrom header, main menu, mobile menu and footer on the department pages have no link with recruiting words to a faculty or staff recruiting page.
   - The only path is two steps: the parent chrome item "Faculty" leads to the Faculty overview page, and the body of that page has a "Join Questrom" section (`main#main > div#recruit`) with the button "Adjunct faculty Recruitment".
   - That is a link in the body of a parent page, not a link on the unit's page. "Faculty" alone does not qualify as link text.
   - Accepting these units would need a further owner decision covering links one click away on a parent page. The held reasons give the exact lead.
4. **Northeastern university-wide global elements.**
   - Both Northeastern sites load Northeastern's `global-elements` script and stylesheet from `global-packages.cdn.northeastern.edu`, which may add university-wide page elements. That script layer was not read: no browser was used, and the script was not fetched.
   - No line relies on it. Every proposed link is in each site's server-rendered HTML.

## Reused sources: current and widened reuse lines

All six are the units' own `website_url` pages. Each was registered by an earlier batch for name, link or description. I checked the base `dataset/sources.json` (1,708 entries), normalising scheme, `www.` and trailing slash. No other source ID has these URLs. The only other batch folders under `review/batches/2026-12-18/` that mention these IDs are 84b and 94, and their reuse texts are the current ones below.

To accept a line, widen its source's `reuse` exactly as shown. Every existing exclusion is kept.

```json
{
 "org-page-northeastern-biology-home": {
  "old": "Name, link, the unit's city and state, and a short paraphrased self-description (homepage, opening paragraph under \"Biology\") only; no street address, room, other page text or contact details.",
  "new": "Name, link, the unit's city and state, a short paraphrased self-description (homepage, opening paragraph under \"Biology\"), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details."
 },
 "org-page-northeastern-chemistry-home": {
  "old": "Name, link, the unit's city and state, and a short paraphrased self-description (homepage, second body paragraph, under \"Research in Chemistry and Chemical Biology\") only; no street address, room, other page text or contact details.",
  "new": "Name, link, the unit's city and state, a short paraphrased self-description (homepage, second body paragraph, under \"Research in Chemistry and Chemical Biology\"), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details."
 },
 "org-page-northeastern-mes-home": {
  "old": "Name, link and a short paraphrased self-description (homepage paragraph named in the locator) only; no other page text.",
  "new": "Name, link, a short paraphrased self-description (homepage paragraph named in the locator), and a public navigation link to a recruiting page named in the locator only; no other page text."
 },
 "org-page-northeastern-physics-home": {
  "old": "Name, link, the unit's city and state, and a short paraphrased self-description (homepage, second body paragraph, under \"Research Opportunities\") only; no street address, room, other page text or contact details.",
  "new": "Name, link, the unit's city and state, a short paraphrased self-description (homepage, second body paragraph, under \"Research Opportunities\"), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details."
 },
 "org-page-northeastern-psychology-home": {
  "old": "Name, link, the unit's city and state, and a short paraphrased self-description (homepage, second body paragraph, under \"Research in Psychology\") only; no street address, room, other page text or contact details.",
  "new": "Name, link, the unit's city and state, a short paraphrased self-description (homepage, second body paragraph, under \"Research in Psychology\"), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details."
 },
 "org-page-northeastern-policyschool-home": {
  "old": "Name, link, and the unit's city and state only; no street address, room, other page text or contact details.",
  "new": "Name, link, the unit's city and state, and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details."
 }
}
```

## Hold counts by reason

| Reason | Count | Records |
|---|---|---|
| No qualifying recruiting link in the parent (Questrom) chrome on the unit's page. The adjunct recruitment link is only in the body of the parent's Faculty page. | 5 | bu-questrom-is, bu-questrom-mo, bu-questrom-mppl, bu-questrom-otm, bu-questrom-si |

No hold rests on a refusal, an excluded host or browser rendering.

## Needs browser rendering

None. Every page read was server-rendered HTML, with its navigation and body links present.

## Fetch log (2026-12-21, UTC)

All 14 requests answered HTTP 200. Two had one redirect each (a trailing slash added). There were no 403s, 429s, challenge pages, timeouts or TLS errors, and no host was stopped.

| Fetched (UTC) | Key | URL | HTTP | Redirects | sha256 (16) |
|---|---|---|---|---|---|
| 05:33:36 | q-is | https://www.bu.edu/questrom/faculty/academic-departments/information-systems/ | 200 | 0 | `365de6f4bc1f9420` |
| 05:34:15 | q-mo | https://www.bu.edu/questrom/faculty/academic-departments/management-organizations/ | 200 | 0 | `6579718d69e620a0` |
| 05:34:17 | q-mppl | https://www.bu.edu/questrom/faculty/academic-departments/markets-public-policy-law/ | 200 | 0 | `457affcbcc126a21` |
| 05:34:20 | q-otm | https://www.bu.edu/questrom/faculty/academic-departments/operations-technology-management/ | 200 | 0 | `15061d422f23418c` |
| 05:34:24 | q-si | https://www.bu.edu/questrom/faculty/academic-departments/strategy-innovation/ | 200 | 0 | `b1711f60231df9e2` |
| 05:34:40 | q-faculty | https://www.bu.edu/questrom/faculty/ | 200 | 0 | `9db1902ee15feee6` |
| 05:34:48 | cos-bio | https://cos.northeastern.edu/biology | 200 | 1 → https://cos.northeastern.edu/biology/ | `08f05f9bdf621c48` |
| 05:35:47 | cos-chem | https://cos.northeastern.edu/chemistry-chemical-biology/ | 200 | 0 | `23cc29961ce8c65f` |
| 05:35:50 | cos-mes | https://cos.northeastern.edu/marine-environmental-sciences/ | 200 | 0 | `6fa0b84fbb27710b` |
| 05:35:52 | cos-phys | https://cos.northeastern.edu/physics/ | 200 | 0 | `4e7159b5698dbf99` |
| 05:35:54 | cos-psych | https://cos.northeastern.edu/psychology | 200 | 1 → https://cos.northeastern.edu/psychology/ | `0579cd6e20eb909c` |
| 05:36:11 | t-cos-postdoc | https://cos.northeastern.edu/research/postdoctoral-training-program/ | 200 | 0 | `88c9877b66c366ff` |
| 05:36:17 | policy-home | https://cssh.northeastern.edu/policyschool/ | 200 | 0 | `1af966a38d20613c` |
| 05:36:36 | t-cssh-faculty | https://cssh.northeastern.edu/cssh-people/faculty-positions/ | 200 | 0 | `91d60411c988d00b` |

Requests per unit:

- **Questrom departments:** 1 each, plus the shared Faculty page.
- **COS departments:** 1 each, plus the shared postdoctoral target.
- **Policy School:** 2.

The biology and MES hashes match batch 111's, and so does the postdoctoral page's. The chemistry, physics and psychology hashes differ from batch 111's. I did not compare those copies, but the header menu read today is as described above.

## Rights and privacy

- Page copies are kept only in the session scratch folder. Only sha256 prefixes are recorded here.
- The reuse basis ("public navigation link to a recruiting page named in the locator only") fits what is taken.
- No person's names, rooms, phone numbers, emails, job titles, counts or other vacancy details appear in the locators, reasons or these notes.

## Orchestrator clarification before review (2026-12-21)

The brief's rule 1 wording test is there to keep out generic office links ("Human Resources", "Staff", "Resources") whose targets are not recruiting pages. The brief's own model scope ("College-wide postdoctoral positions page, linked from the college's site-wide header") was written for the College of Science link. A link whose text names a kind of position (here "Postdoctoral Training") and whose target is a standing recruiting page for that kind of position passes rule 1. The target must still pass rule 2 on its own. The reviewer checks that independently, and the scope must say "postdoctoral roles only".
