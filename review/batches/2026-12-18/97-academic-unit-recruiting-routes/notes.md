# Batch 97: academic-unit `recruiting_routes` from links on the unit's own site

Base commit: `5d6bff0f813d99652739d3237e9b86430f59dc7b` (branch dataset/2026-12-18-reviewed-batches-2). Proposer run 2026-12-18; fetches 18:06:49 to 18:19:57 UTC.

HEAD moved during the run. At the start it was `161d6a129a56e27630f1929f593dd802ad4242c3`; while this batch was being prepared, merges of description batches 93, 93b, 94, 94b and 94c landed, ending at `5d6bff0f`. Those merges changed academic-unit `description` fields and added sources, but did not touch `recruiting_routes` or its status on any of the 148 targets (rechecked at `5d6bff0f`). Source matching and the current reuse lines below are from `dataset/sources.json` at `5d6bff0f`; four of the reused source IDs (`org-page-bc-*-home`) do not exist at `161d6a1`, so `5d6bff0f` is recorded as base_commit.

## Summary

- Targets: 148 academic units with `recruiting_routes` `[]` and status `not_researched` (all 148 checked at the base before proposing).
- **Proposed: 36 lines**, one route each, append mode: 25 `official_careers_page` (link_ownership `employer`) and 11 `shared_or_parent_route` (link_ownership `parent`).
- **Sources:** 9 new `org-page-<record_id>-<slug>` entries (`new-sources.json`); 27 existing sources reused for the same URL (`reused-sources.json`), each needing the widened reuse line below.
- **Held: 112** (`held.json`). By reason:
  - only a footer link: 34
  - no recruiting link on the unit's pages checked: 29
  - only parent-school navigation or a school-wide page: 27
  - only a parent-wide header link (parent's own route): 8
  - access denied (HTTP 403) on the page or target host: 5
  - rate limit / bot check (HTTP 429) on the target host: 5
  - student-facing link only: 3
  - target unreachable (timeout): 1
- `python3 scripts/check_proposals.py review/batches/2026-12-18/97-academic-unit-recruiting-routes/proposals.jsonl`: "36 candidate lines pass format checks. Sources and claims remain unverified."
- No job titles, counts or vacancy details are recorded in any file of this batch. Scopes say only what kind of page the route is.

## Method

- Read README.md, CONTRIBUTING.md, proposals/README.md, the `recruiting_routes` item definition for `academic_unit` in dataset/record.schema.json, scripts/apply_reviewed_batch.py (append mode; source lookup by exact URL), careers-routes-review-notes.md, org-hosts-routes-review-notes.md and batch 26 (line format). The 54 academic units that already have routes all carry Research Jobs `shared_or_parent_route` items with `link_ownership` null and `not_checked`; the batch 26/27 lines were used for the field style of verified routes.
- Fetching: curl `-L`, max 10 redirects, 25-30 s timeout, a generic desktop Chrome User-Agent with Accept and Accept-Language headers only (no contact details), about 0.6 s between requests. No browser, no sec.gov, no login, no form, no terms accepted. Downloaded pages were parsed with `python3 -I` from a separate scripts folder.
- Pass 1: each record's `website_url` (148 fetches). Every anchor was listed with its text, resolved href and landmark chain (header / nav / main / aside / footer, with ids and classes), and filtered for jobs, careers, employment, positions, openings, hiring and similar words.
- Pass 2: for units without a usable link, up to two About / People / Staff / Contact pages under the unit's own path, linked from its navigation (not footer), were fetched and filtered the same way; candidate targets were fetched to confirm the HTTP status and title.
- Link position: for every proposed link, the enclosing landmarks and the label of the enclosing menu item (for example "About") were read from the HTML, not guessed from the URL.
- Rules applied: a route counts only if the link is in the unit's own navigation or body (or on a unit-owned page of the same site) and its text says it leads to jobs, careers, employment, open positions or faculty/staff positions. Links that exist only in parent chrome (a university- or school-wide header, footer or shortcuts menu shared by every page of the parent's site) were held, even when the target answers, because that chrome is the parent's own route. Footer-only links were held as instructed, including footers of a school's own site. Student career pages, job-market/placement pages and practicum pages were not used.
- Route type: target on the unit's own site → `official_careers_page`, `employer`. Target on a parent's page or the parent university's ATS → `shared_or_parent_route`, `parent`. `ats_provider` is set only for bu-questrom, whose route URL is on a SilkRoad host. `board_key` is null everywhere (see bu-questrom below). `verified_on` 2026-12-18, `verification_status` verified, `geography_scope` []. Route objects omit `evidence` and `review_status`, which the applier adds, as in batch 26.

## Points for the reviewer

1. **Parent-chrome holds are a judgement call.** Seven SEAS departments, two Carroll School departments, Tufts Dental BCTS, the Northeastern policy school, five Questrom departments, five Tufts medical departments and six BU SPH departments were held because their only candidate link sits in the parent school's site-wide navigation or on a school-wide page. If parent-school navigation is acceptable, each held reason names the exact link and target as a lead.
2. **HBS academic units (10 lines).** The cited link is a call-to-action card in the body of each unit page ("More on Faculty Positions"), and the HBS Faculty & Research local navigation has "Faculty Positions" to the same URL. The target is the school-wide faculty positions page, so these are `shared_or_parent_route` / `parent` with a faculty-only scope. The card looks the same on every unit page; please confirm you accept a shared body card as the unit's own body.
3. **harvard-hbs.** The linking page is the HBS Faculty & Research page (https://www.hbs.edu/faculty), which the HBS homepage links in its local navigation, not the homepage itself. The route is faculty-only. A broader page, https://www.hbs.edu/employment (HTTP 200, title "Employment"), is linked only from the HBS footer ("Jobs"), so it was not proposed.
4. **bu-questrom.** The linking page is the Questrom Faculty page (linked as "Faculty" from the homepage main navigation). Its body button "Open Full-Time FACULTY POSITIONS" points to `https://bu.silkroad.com/epostings/index.cfm?fuseaction=app.allpositions&company_id=15509&version=1` (HTTP 200, title "Human Resources » Open Job Opportunities", Boston University Human Resources branding). `ats_provider` "SilkRoad" follows the host. `board_key` is null: the existing SilkRoad routes on boston-university key boards by the jobs.silkroad.com path (`BU/External`, `BU/Faculty`); this older ePostings URL has only a query parameter (`company_id=15509`). Decide whether to set a key or keep null.
5. **bu-cds.** Two steps from the homepage: the homepage main navigation links "Join Us" (under "People") to the CDS Join Us page, whose title is "Open Positions". That page's banner button "Faculty Positions" goes to the unit's own faculty positions page. The Join Us page is the cited source; only the faculty positions page is proposed, because the Join Us page also promotes student jobs, the PhD program and fellowships.
6. **harvard-gsd.** The header link "Open Faculty Positions" (faculty only) was chosen over the footer link "Careers" to https://www.gsd.harvard.edu/about/careers-at-the-gsd/ (HTTP 200, title "Careers at the GSD"), because footer-only links are excluded. A reviewer may prefer the broader page if the GSD footer is treated as the unit's own.
7. **bu-sargent and bu-ssw.** The link text is "Work with Us" (under "About Us"). The target pages are titled "Work with Us" and are split into open faculty and open staff/research sections; no titles are recorded.
8. **bc-psychology-neuroscience.** The link text is just "Openings"; the target's title and heading are "Openings". A neighbouring "Job Postings" link to an external file-sharing folder was not used.
9. **brandeis-mathematics.** The record's `website_url` is the department's Undergraduate Degree Programs page; the cited link is in the department's own section menu on that page, and that URL is the reused source.
10. **Source collision with batch 95.** The new source `org-page-harvard-hms-cellbio-home` has URL https://cellbio.hms.harvard.edu/, the same URL as batch 95's pending new source `org-page-harvard-hms-cellbio-location` (not in dataset/sources.json at this base). If batch 95 is applied first, reuse that ID with a widened reuse line instead of adding a second entry; otherwise `apply_reviewed_batch.py` will find two registry entries for the URL and needs `--source-map`.
11. **Reused sources may also be widened by other pending batches.** The widened lines below are computed from the reuse text in dataset/sources.json at the base. If another batch widens the same entry first, merge the two additions.
12. **Existing route worth a second look (outside this batch).** bu-sph already carries a Research Jobs route to https://www.bu.edu/sph/careers/for-faculty-staff/. Fetched today, that page tells SPH faculty and staff how to post practicums and jobs for students (Handshake); it does not look like a recruiting page for SPH positions. This is why the six SPH departments were held.
13. **Fetch-etiquette notes.** (a) The five Northeastern Workday URLs were queued in one run; the host answered 429 with a 'Security Check' page to the first, and the script went on to send the other four (one second apart) before stopping. No further requests went to that host. (b) as.tufts.edu answered 403 for https://as.tufts.edu/resources-staff at 18:12:42; one already-queued request to https://as.tufts.edu/politicalscience/about followed (HTTP 200), then nothing more was sent to that host. (c) jobs.tufts.edu was tried once (timeout, 25 s), matching batch 26.
14. **HBS unit sources.** Each HBS unit's `website_url` (`/faculty/units/<x>/Pages/default.aspx`) answers one 301 to `/faculty/academic-units/<name>`; the cited source is the final URL, which is already registered (`org-page-harvard-hbs-*-unit-page`). The locator says so.

## Reused sources: current and widened reuse lines

To accept a line that reuses a source, widen that source's `reuse` line exactly as shown (every existing exclusion kept).

| Source ID | Record | Current reuse | Widened reuse |
|---|---|---|---|
| org-page-bc-biology-home | bc-biology | Name, link and a short paraphrased self-description (homepage paragraph named in the locator) only; no other page text. | Name, link, a short paraphrased self-description (homepage paragraph named in the locator), and a public navigation link to a recruiting page named in the locator only; no other page text. |
| org-home-bc-carroll | bc-carroll | Name, link and a short paraphrased self-description (page meta description) only; no other page text. | Name, link, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no other page text. |
| org-page-bc-computer-science-home | bc-computer-science | Name, link and a short paraphrased self-description (homepage paragraph named in the locator) only; no other page text. | Name, link, a short paraphrased self-description (homepage paragraph named in the locator), and a public navigation link to a recruiting page named in the locator only; no other page text. |
| org-home-bc-eesc | bc-eesc | Name, link and a short paraphrased self-description (page meta description) only; no other page text. | Name, link, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no other page text. |
| org-home-bc-engineering | bc-engineering | Name, link, a short paraphrased self-description (page meta description), and the unit's city and state (and street address as location evidence) only; no other page text. | Name, link, a short paraphrased self-description (page meta description), the unit's city and state (and street address as location evidence), and a public navigation link to a recruiting page named in the locator only; no other page text. |
| org-page-bc-psychology-neuroscience-home | bc-psychology-neuroscience | Name, link and a short paraphrased self-description (homepage paragraph named in the locator) only; no other page text. | Name, link, a short paraphrased self-description (homepage paragraph named in the locator), and a public navigation link to a recruiting page named in the locator only; no other page text. |
| org-page-bc-sociology-home | bc-sociology | Name, link and a short paraphrased self-description (homepage paragraph named in the locator) only; no other page text. | Name, link, a short paraphrased self-description (homepage paragraph named in the locator), and a public navigation link to a recruiting page named in the locator only; no other page text. |
| org-page-brandeis-mathematics-undergraduate | brandeis-mathematics | Name, link, and the unit's city and state only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-page-bu-sargent-home | bu-sargent | Name, link, and the unit's city and state only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-home-bu-ssw | bu-ssw | Name, link and a short paraphrased self-description (page meta description) only; no other page text. | Name, link, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no other page text. |
| org-page-dana-farber-cancer-immunology-virology-home | dana-farber-cancer-immunology-virology | Name, link, the unit's city and state, and a short paraphrased self-description (homepage, opening paragraph under "Department of Cancer Immunology and Virology") only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, a short paraphrased self-description (homepage, opening paragraph under "Department of Cancer Immunology and Virology"), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-page-harvard-eps-home | harvard-eps | Name, link, and the unit's city and state only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-page-harvard-gse-home | harvard-gse | Name, link, and the unit's city and state only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-page-harvard-hbs-am-unit-page | harvard-hbs-am | Name, link, the unit's city and state, and a short paraphrased self-description (unit page, opening paragraph under "Overview") only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, a short paraphrased self-description (unit page, opening paragraph under "Overview"), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-page-harvard-hbs-bgie-unit-page | harvard-hbs-bgie | Name, link, the unit's city and state, and a short paraphrased self-description (unit page, opening paragraph under "Overview") only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, a short paraphrased self-description (unit page, opening paragraph under "Overview"), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-page-harvard-hbs-em-unit-page | harvard-hbs-em | Name, link, the unit's city and state, and a short paraphrased self-description (unit page, opening paragraph under "Overview") only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, a short paraphrased self-description (unit page, opening paragraph under "Overview"), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-page-harvard-hbs-finance-unit-page | harvard-hbs-finance | Name, link, and the unit's city and state only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-page-harvard-hbs-gm-unit-page | harvard-hbs-gm | Name, link, the unit's city and state, and a short paraphrased self-description (unit page, opening paragraph under "Overview") only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, a short paraphrased self-description (unit page, opening paragraph under "Overview"), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-page-harvard-hbs-marketing-unit-page | harvard-hbs-marketing | Name, link, the unit's city and state, and a short paraphrased self-description (unit page, second paragraph under "About the Unit") only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, a short paraphrased self-description (unit page, second paragraph under "About the Unit"), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-page-harvard-hbs-nom-unit-page | harvard-hbs-nom | Name, link, the unit's city and state, and a short paraphrased self-description (unit page, opening paragraph under "Overview") only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, a short paraphrased self-description (unit page, opening paragraph under "Overview"), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-page-harvard-hbs-ob-unit-page | harvard-hbs-ob | Name, link, the unit's city and state, and a short paraphrased self-description (unit page, opening paragraph under "Overview") only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, a short paraphrased self-description (unit page, opening paragraph under "Overview"), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-page-harvard-hbs-strategy-unit-page | harvard-hbs-strategy | Name, link, the unit's city and state, and a short paraphrased self-description (unit page, opening paragraph under "Overview") only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, a short paraphrased self-description (unit page, opening paragraph under "Overview"), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-page-harvard-hbs-tom-unit-page | harvard-hbs-tom | Name, link, the unit's city and state, and a short paraphrased self-description (unit page, opening paragraph under "Overview") only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, a short paraphrased self-description (unit page, opening paragraph under "Overview"), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-page-harvard-hms-dbmi-home | harvard-hms-dbmi | Name, link, and the unit's city and state only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-page-harvard-hms-hcp-home | harvard-hms-hcp | Name, link, and the unit's city and state only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-page-harvard-hsph-biostatistics-home | harvard-hsph-biostatistics | Name, link, the unit's city and state, and a short paraphrased self-description (page meta description) only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-page-harvard-hsph-ghp-home | harvard-hsph-ghp | Name, link, the unit's city and state, and a short paraphrased self-description (page meta description) only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |

## New sources

| Source ID | URL | Title |
|---|---|---|
| org-page-bc-chemistry-home | https://www.bc.edu/content/bc-web/schools/morrissey/departments/chemistry.html | Department of Chemistry: Homepage |
| org-page-bc-math-home | https://www.bc.edu/content/bc-web/schools/morrissey/departments/math.html | Department of Mathematics: Homepage |
| org-page-bc-physics-home | https://www.bc.edu/content/bc-web/schools/morrissey/departments/physics.html | Department of Physics: Homepage |
| org-page-bu-cds-join-us | https://www.bu.edu/cds-faculty/culture-community/join-us/ | Faculty of Computing & Data Sciences: Join Us page |
| org-page-bu-questrom-faculty | https://www.bu.edu/questrom/faculty/ | Questrom School of Business: Faculty page |
| org-page-harvard-gsd-home | https://www.gsd.harvard.edu/ | Harvard Graduate School of Design: Homepage |
| org-page-harvard-hbs-faculty-research | https://www.hbs.edu/faculty | Harvard Business School: Faculty & Research page |
| org-page-harvard-hms-cellbio-home | https://cellbio.hms.harvard.edu/ | Department of Cell Biology (Harvard HMS): Homepage |
| org-page-harvard-seas-home | https://seas.harvard.edu/ | Harvard John A. Paulson School of Engineering and Applied Sciences: Homepage |

## Page choice per line

| Record | Linking page (source) | Fetched UTC | sha256 (16) | Link text | Position | Route URL | Target HTTP | Target redirects | Route type | Source ID |
|---|---|---|---|---|---|---|---|---|---|---|
| bc-biology | https://www.bc.edu/content/bc-web/schools/morrissey/departments/biology.html | 2026-12-18T18:06:49Z | `6cc77acb5179cb5f` | "Open Positions" | main navigation (site header), under "About" | https://www.bc.edu/content/bc-web/schools/morrissey/departments/biology/about/open-positions.html | 200 (2026-12-18T18:13:06Z) | no redirect | official_careers_page | org-page-bc-biology-home |
| bc-carroll | https://www.bc.edu/content/bc-web/schools/carroll-school.html | 2026-12-18T18:07:16Z | `7bb280c7025b92ff` | "Faculty Openings" | main navigation (school header), under "Faculty" | https://www.bc.edu/content/bc-web/schools/carroll-school/faculty-research/jobs.html | 200 (2026-12-18T18:13:07Z) | no redirect | official_careers_page | org-home-bc-carroll |
| bc-chemistry | https://www.bc.edu/content/bc-web/schools/morrissey/departments/chemistry.html | 2026-12-18T18:07:22Z | `3abec40a353980ef` | "Open Positions" | main navigation (site header), under "About"; the same link also appears in the page body | https://www.bc.edu/content/bc-web/schools/morrissey/departments/chemistry/about/open-positions.html | 200 (2026-12-18T18:13:07Z) | no redirect | official_careers_page | org-page-bc-chemistry-home |
| bc-computer-science | https://www.bc.edu/content/bc-web/schools/morrissey/departments/computer-science.html | 2026-12-18T18:07:29Z | `f23363d1dc245ae0` | "Job Openings" | main navigation (site header), under "About" | https://www.bc.edu/content/bc-web/schools/morrissey/departments/computer-science/about/job-openings.html | 200 (2026-12-18T18:13:08Z) | no redirect | official_careers_page | org-page-bc-computer-science-home |
| bc-eesc | https://www.bc.edu/content/bc-web/schools/morrissey/departments/eesc.html | 2026-12-18T18:07:36Z | `6443c1c30d5ad4e6` | "Job Openings" | main navigation (site header), under "About" | https://www.bc.edu/content/bc-web/schools/morrissey/departments/eesc/about/openings.html | 200 (2026-12-18T18:13:09Z) | no redirect | official_careers_page | org-home-bc-eesc |
| bc-engineering | https://www.bc.edu/content/bc-web/schools/morrissey/departments/engineering.html | 2026-12-18T18:07:45Z | `6fac68748fce853f` | "Open Positions" | main navigation (site header), under "About" | https://www.bc.edu/content/bc-web/schools/morrissey/departments/engineering/about/open-positions.html | 200 (2026-12-18T18:13:10Z) | no redirect | official_careers_page | org-home-bc-engineering |
| bc-math | https://www.bc.edu/content/bc-web/schools/morrissey/departments/math.html | 2026-12-18T18:07:52Z | `61c1e60f142e742b` | "Open Positions" | main navigation (site header), under "About" | https://www.bc.edu/content/bc-web/schools/morrissey/departments/math/about/open-positions.html | 200 (2026-12-18T18:13:11Z) | no redirect | official_careers_page | org-page-bc-math-home |
| bc-physics | https://www.bc.edu/content/bc-web/schools/morrissey/departments/physics.html | 2026-12-18T18:07:58Z | `c5689a55ad00a31a` | "Open Positions" | main navigation (site header), under "About" | https://www.bc.edu/content/bc-web/schools/morrissey/departments/physics/about/open-positions.html | 200 (2026-12-18T18:13:11Z) | no redirect | official_careers_page | org-page-bc-physics-home |
| bc-psychology-neuroscience | https://www.bc.edu/content/bc-web/schools/morrissey/departments/psychology-neuroscience.html | 2026-12-18T18:08:05Z | `bcb9e6309a10291b` | "Openings" | main navigation (site header), under "About" | https://www.bc.edu/content/bc-web/schools/morrissey/departments/psychology-neuroscience/about/openings.html | 200 (2026-12-18T18:13:12Z) | no redirect | official_careers_page | org-page-bc-psychology-neuroscience-home |
| bc-sociology | https://www.bc.edu/content/bc-web/schools/morrissey/departments/sociology.html | 2026-12-18T18:08:11Z | `4f4c14b51766d8a9` | "Open Positions" | main navigation (site header), under "About" | https://www.bc.edu/content/bc-web/schools/morrissey/departments/sociology/about/open-positions.html | 200 (2026-12-18T18:13:13Z) | no redirect | official_careers_page | org-page-bc-sociology-home |
| brandeis-mathematics | https://www.brandeis.edu/mathematics/undergraduate/index.html | 2026-12-18T18:07:23Z | `6c5cffc2f145a97d` | "Open Positions" | the department's own section menu | https://www.brandeis.edu/mathematics/jobs-open/index.html | 200 (2026-12-18T18:13:14Z) | no redirect | official_careers_page | org-page-brandeis-mathematics-undergraduate |
| bu-cds | https://www.bu.edu/cds-faculty/culture-community/join-us/ | 2026-12-18T18:13:15Z | `8d319a6042f70f2a` | "Faculty Positions" | banner button at the top of the page; the page body also links it as "Join us: Faculty Positions" | https://www.bu.edu/cds-faculty/culture-community/join-us/faculty-positions/ | 200 (2026-12-18T18:19:57Z) | no redirect | official_careers_page | org-page-bu-cds-join-us |
| bu-questrom | https://www.bu.edu/questrom/faculty/ | 2026-12-18T18:11:42Z | `74b579f8ada6b164` | "Open Full-Time FACULTY POSITIONS" | button in the body of the Questrom Faculty page | https://bu.silkroad.com/epostings/index.cfm?fuseaction=app.allpositions&company_id=15509&version=1 | 200 (2026-12-18T18:15:57Z) | no redirect | shared_or_parent_route | org-page-bu-questrom-faculty |
| bu-sargent | https://www.bu.edu/sargent/ | 2026-12-18T18:08:30Z | `d252a5c9661f3642` | "Work with Us" | primary navigation (site header), under "About Us" | https://www.bu.edu/sargent/about-us/work-with-us/ | 200 (2026-12-18T18:13:16Z) | no redirect | official_careers_page | org-page-bu-sargent-home |
| bu-ssw | https://www.bu.edu/ssw/ | 2026-12-18T18:08:45Z | `ff865965cd662642` | "Work with Us" | primary navigation (site header), under "About Us" | https://www.bu.edu/ssw/about/work-with-us/ | 200 (2026-12-18T18:13:17Z) | no redirect | official_careers_page | org-home-bu-ssw |
| dana-farber-cancer-immunology-virology | https://www.dana-farber.org/research/departments-centers/cancer-immunology-virology | 2026-12-18T18:07:03Z | `f7f0f8fe9fc77daf` | "Careers" | the department's own navigation menu; the page body also links it as "Explore Career Opportunities" | https://www.dana-farber.org/research/departments-centers/cancer-immunology-virology/careers | 200 (2026-12-18T18:13:19Z) | no redirect | official_careers_page | org-page-dana-farber-cancer-immunology-virology-home |
| harvard-eps | https://eps.harvard.edu/ | 2026-12-18T18:06:56Z | `8e5bbac1656ce6ad` | "Employment Opportunities" | main navigation (site header), under "About" | https://eps.harvard.edu/about/employment-opportunities/ | 200 (2026-12-18T18:13:20Z) | no redirect | official_careers_page | org-page-harvard-eps-home |
| harvard-gsd | https://www.gsd.harvard.edu/ | 2026-12-18T18:07:12Z | `68bc536011da7a82` | "Open Faculty Positions" | header secondary navigation; the header menu also has a button "View Open Faculty Positions" to the same URL | https://www.gsd.harvard.edu/offices-and-facilities/faculty-affairs/open-positions/ | 200 (2026-12-18T18:13:21Z) | no redirect | official_careers_page | org-page-harvard-gsd-home |
| harvard-gse | https://www.gse.harvard.edu/ | 2026-12-18T18:07:18Z | `a5c6458abc18521b` | "Careers at HGSE" | site header menu (HGSE global header, secondary menu panel); the HGSE footer also links "Careers" to the same URL | https://www.gse.harvard.edu/about/careers | 200 (2026-12-18T18:13:22Z) | no redirect | official_careers_page | org-page-harvard-gse-home |
| harvard-hbs | https://www.hbs.edu/faculty | 2026-12-18T18:15:58Z | `9fd4b6f2a908acda` | "Faculty Positions" | Faculty & Research local navigation (site header), under "Faculty"; the page body also links it as "More on Faculty Positions" | https://www.hbs.edu/faculty/positions | 200 (2026-12-18T18:13:23Z) | no redirect | official_careers_page | org-page-harvard-hbs-faculty-research |
| harvard-hbs-am | https://www.hbs.edu/faculty/academic-units/accounting-and-management | 2026-12-18T18:07:25Z | `a938790018af174d` | "More on Faculty Positions" | call-to-action card in the page body; the HBS Faculty & Research local navigation also links "Faculty Positions" to the same URL | https://www.hbs.edu/faculty/positions | 200 (2026-12-18T18:13:23Z) | no redirect | shared_or_parent_route | org-page-harvard-hbs-am-unit-page |
| harvard-hbs-bgie | https://www.hbs.edu/faculty/academic-units/business-government-and-the-international-economy | 2026-12-18T18:07:31Z | `7f121642b62f55a8` | "More on Faculty Positions" | call-to-action card in the page body; the HBS Faculty & Research local navigation also links "Faculty Positions" to the same URL | https://www.hbs.edu/faculty/positions | 200 (2026-12-18T18:13:23Z) | no redirect | shared_or_parent_route | org-page-harvard-hbs-bgie-unit-page |
| harvard-hbs-em | https://www.hbs.edu/faculty/academic-units/entrepreneurial-management | 2026-12-18T18:07:39Z | `854eb49be9cc7bbd` | "More on Faculty Positions" | call-to-action card in the page body; the HBS Faculty & Research local navigation also links "Faculty Positions" to the same URL | https://www.hbs.edu/faculty/positions | 200 (2026-12-18T18:13:23Z) | no redirect | shared_or_parent_route | org-page-harvard-hbs-em-unit-page |
| harvard-hbs-finance | https://www.hbs.edu/faculty/academic-units/finance | 2026-12-18T18:07:47Z | `18aed6c8e0b5415f` | "More on Faculty Positions" | call-to-action card in the page body; the HBS Faculty & Research local navigation also links "Faculty Positions" to the same URL | https://www.hbs.edu/faculty/positions | 200 (2026-12-18T18:13:23Z) | no redirect | shared_or_parent_route | org-page-harvard-hbs-finance-unit-page |
| harvard-hbs-gm | https://www.hbs.edu/faculty/academic-units/general-management | 2026-12-18T18:07:53Z | `0810d64412f61aab` | "More on Faculty Positions" | call-to-action card in the page body; the HBS Faculty & Research local navigation also links "Faculty Positions" to the same URL | https://www.hbs.edu/faculty/positions | 200 (2026-12-18T18:13:23Z) | no redirect | shared_or_parent_route | org-page-harvard-hbs-gm-unit-page |
| harvard-hbs-marketing | https://www.hbs.edu/faculty/academic-units/marketing | 2026-12-18T18:08:00Z | `6ce9aec6219da6db` | "More on Faculty Positions" | call-to-action card in the page body; the HBS Faculty & Research local navigation also links "Faculty Positions" to the same URL | https://www.hbs.edu/faculty/positions | 200 (2026-12-18T18:13:23Z) | no redirect | shared_or_parent_route | org-page-harvard-hbs-marketing-unit-page |
| harvard-hbs-nom | https://www.hbs.edu/faculty/academic-units/negotiation-organization-and-markets | 2026-12-18T18:08:06Z | `9be6ba7810fd2b3e` | "More on Faculty Positions" | call-to-action card in the page body; the HBS Faculty & Research local navigation also links "Faculty Positions" to the same URL | https://www.hbs.edu/faculty/positions | 200 (2026-12-18T18:13:23Z) | no redirect | shared_or_parent_route | org-page-harvard-hbs-nom-unit-page |
| harvard-hbs-ob | https://www.hbs.edu/faculty/academic-units/organizational-behavior | 2026-12-18T18:08:12Z | `9ce07f344eeab7e9` | "More on Faculty Positions" | call-to-action card in the page body; the HBS Faculty & Research local navigation also links "Faculty Positions" to the same URL | https://www.hbs.edu/faculty/positions | 200 (2026-12-18T18:13:23Z) | no redirect | shared_or_parent_route | org-page-harvard-hbs-ob-unit-page |
| harvard-hbs-strategy | https://www.hbs.edu/faculty/academic-units/strategy | 2026-12-18T18:08:18Z | `b6e8c2e5b98fe13c` | "More on Faculty Positions" | call-to-action card in the page body; the HBS Faculty & Research local navigation also links "Faculty Positions" to the same URL | https://www.hbs.edu/faculty/positions | 200 (2026-12-18T18:13:23Z) | no redirect | shared_or_parent_route | org-page-harvard-hbs-strategy-unit-page |
| harvard-hbs-tom | https://www.hbs.edu/faculty/academic-units/technology-and-operations-management | 2026-12-18T18:08:23Z | `7781b1518c8775df` | "More on Faculty Positions" | call-to-action card in the page body; the HBS Faculty & Research local navigation also links "Faculty Positions" to the same URL | https://www.hbs.edu/faculty/positions | 200 (2026-12-18T18:13:23Z) | no redirect | shared_or_parent_route | org-page-harvard-hbs-tom-unit-page |
| harvard-hms-cellbio | https://cellbio.hms.harvard.edu/ | 2026-12-18T18:08:36Z | `61142d306abcbf02` | "Careers" | main navigation, under "About Us" | https://cellbio.hms.harvard.edu/about-us/careers | 200 (2026-12-18T18:13:26Z) | no redirect | official_careers_page | org-page-harvard-hms-cellbio-home |
| harvard-hms-dbmi | https://dbmi.hms.harvard.edu/ | 2026-12-18T18:08:39Z | `7ac66330d0e564ac` | "Careers" | main navigation | https://dbmi.hms.harvard.edu/careers | 200 (2026-12-18T18:13:27Z) | no redirect | official_careers_page | org-page-harvard-hms-dbmi-home |
| harvard-hms-hcp | https://hcp.hms.harvard.edu/ | 2026-12-18T18:08:44Z | `7315a504b79858b5` | "Employment Opportunities" | main navigation, under "About" | https://hcp.hms.harvard.edu/about/employment-opportunities | 200 (2026-12-18T18:13:29Z) | no redirect | official_careers_page | org-page-harvard-hms-hcp-home |
| harvard-hsph-biostatistics | https://hsph.harvard.edu/department/biostatistics/ | 2026-12-18T18:08:52Z | `18ec79c261cbb1e6` | "Job Openings" | the department's sub-pages menu in the page body | https://hsph.harvard.edu/department/biostatistics/job-openings/ | 200 (2026-12-18T18:13:30Z) | no redirect | official_careers_page | org-page-harvard-hsph-biostatistics-home |
| harvard-hsph-ghp | https://hsph.harvard.edu/department/global-health-population/ | 2026-12-18T18:08:54Z | `41fa9992324d0224` | "Open Positions" | button in the page body | https://hsph.harvard.edu/department/global-health-population/faculty-academic-and-staff-open-positions/ | 200 (2026-12-18T18:13:31Z) | no redirect | official_careers_page | org-page-harvard-hsph-ghp-home |
| harvard-seas | https://seas.harvard.edu/ | 2026-12-18T18:09:07Z | `be901b22a5210b8e` | "Employment & Jobs" | site menu (off-canvas "Shortcuts" block) | https://seas.harvard.edu/about-us/employment-jobs | 200 (2026-12-18T18:13:33Z) | no redirect | official_careers_page | org-page-harvard-seas-home |

## Fetch log (UTC, 2026-12-18)

Keys: record IDs are pass-1 homepage fetches; `p2-*` are pass-2 pages and candidate targets; `p3-*`/`p4-*` are later checks. "Redirects" is curl's count; the final URL is shown when it differs.

| Fetched | Key | Purpose | URL | HTTP | Redirects → final URL |
|---|---|---|---|---|---|
| 18:06:49 | bc-biology | homepage (record website_url) | https://www.bc.edu/content/bc-web/schools/morrissey/departments/biology.html | 200 | 0 |
| 18:06:50 | brandeis-biochemistry | homepage (record website_url) | https://www.brandeis.edu/biochemistry/prospective-majors/bs-biochem.html | 200 | 0 |
| 18:06:51 | bu-anatneuro | homepage (record website_url) | https://www.bumc.bu.edu/anatneuro/ | 200 | 0 |
| 18:06:52 | dana-farber-cancer-biology | homepage (record website_url) | https://www.dana-farber.org/research/departments-centers/cancer-biology | 200 | 0 |
| 18:06:56 | harvard-eps | homepage (record website_url) | https://eps.harvard.edu/ | 200 | 0 |
| 18:06:57 | mit-anthropology | homepage (record website_url) | https://anthropology.mit.edu/ | 200 | 0 |
| 18:06:58 | northeastern-applied-psych | homepage (record website_url) | https://bouve.northeastern.edu/academics/school-of-community-health-and-behavioral-sciences/applied-psychology/ | 200 | 0 |
| 18:06:59 | tufts-as | homepage (record website_url) | https://as.tufts.edu | 200 | 0 → https://as.tufts.edu/ |
| 18:06:59 | umass-boston-biochemistry | homepage (record website_url) | https://www.umb.edu/science-mathematics/academic-departments/biochemistry/ | 200 | 0 |
| 18:07:00 | bc-carroll-bls | homepage (record website_url) | https://www.bc.edu/content/bc-web/schools/carroll-school/academic-departments/business-law-and-society.html | 200 | 0 |
| 18:07:01 | brandeis-biology | homepage (record website_url) | https://www.brandeis.edu/biology/index.html | 200 | 0 |
| 18:07:02 | bu-astronomy | homepage (record website_url) | https://www.bu.edu/astronomy/ | 200 | 0 |
| 18:07:03 | dana-farber-cancer-immunology-virology | homepage (record website_url) | https://www.dana-farber.org/research/departments-centers/cancer-immunology-virology | 200 | 0 |
| 18:07:04 | harvard-government | homepage (record website_url) | https://www.gov.harvard.edu/ | 200 | 0 |
| 18:07:05 | mit-cmsw | homepage (record website_url) | https://cmsw.mit.edu/ | 200 | 0 |
| 18:07:06 | northeastern-biology | homepage (record website_url) | https://cos.northeastern.edu/biology | 200 | 1 → https://cos.northeastern.edu/biology/ |
| 18:07:07 | tufts-dental-bcts | homepage (record website_url) | https://dental.tufts.edu/academics-admissions/departments/department-basic-clinical-translational-sciences | 200 | 1 → https://dental.tufts.edu/academics/departments/basic-clinical-translational-sciences |
| 18:07:08 | umass-boston-biology | homepage (record website_url) | https://www.umb.edu/science-mathematics/academic-departments/biology/ | 200 | 0 |
| 18:07:08 | bc-carroll-mo | homepage (record website_url) | https://www.bc.edu/content/bc-web/schools/carroll-school/academic-departments/Management-and-Organization.html | 200 | 0 |
| 18:07:09 | brandeis-chemistry | homepage (record website_url) | https://www.brandeis.edu/chemistry/index.html | 200 | 0 |
| 18:07:10 | bu-cas | homepage (record website_url) | https://www.bu.edu/cas/ | 200 | 0 |
| 18:07:11 | dana-farber-data-science | homepage (record website_url) | https://www.dana-farber.org/research/departments-centers/data-science | 200 | 0 |
| 18:07:12 | harvard-gsd | homepage (record website_url) | https://www.gsd.harvard.edu/ | 200 | 0 |
| 18:07:13 | mit-economics | homepage (record website_url) | https://economics.mit.edu/ | 200 | 0 |
| 18:07:13 | northeastern-bouve | homepage (record website_url) | https://bouve.northeastern.edu/ | 200 | 0 |
| 18:07:14 | tufts-dmcb | homepage (record website_url) | https://medicine.tufts.edu/about/departments-offices/academic-departments/developmental-molecular-chemical-biology | 200 | 0 |
| 18:07:15 | umass-boston-chemistry | homepage (record website_url) | https://www.umb.edu/science-mathematics/academic-departments/chemistry/ | 200 | 0 |
| 18:07:16 | bc-carroll | homepage (record website_url) | https://www.bc.edu/content/bc-web/schools/carroll-school.html | 200 | 0 |
| 18:07:17 | brandeis-computer-science | homepage (record website_url) | https://www.brandeis.edu/computer-science/index.html | 200 | 0 |
| 18:07:17 | bu-cds | homepage (record website_url) | https://www.bu.edu/cds-faculty/ | 200 | 0 |
| 18:07:18 | harvard-gse | homepage (record website_url) | https://www.gse.harvard.edu/ | 200 | 0 |
| 18:07:19 | mit-history | homepage (record website_url) | https://history.mit.edu/ | 200 | 0 |
| 18:07:20 | northeastern-chemistry | homepage (record website_url) | https://cos.northeastern.edu/chemistry-chemical-biology/ | 200 | 0 |
| 18:07:21 | tufts-friedman | homepage (record website_url) | https://nutrition.tufts.edu/ | 200 | 0 |
| 18:07:22 | umass-boston-computer-science | homepage (record website_url) | https://www.umb.edu/science-mathematics/academic-departments/computer-science/ | 200 | 0 |
| 18:07:22 | bc-chemistry | homepage (record website_url) | https://www.bc.edu/content/bc-web/schools/morrissey/departments/chemistry.html | 200 | 0 |
| 18:07:23 | brandeis-mathematics | homepage (record website_url) | https://www.brandeis.edu/mathematics/undergraduate/index.html | 200 | 0 |
| 18:07:24 | bu-dental | homepage (record website_url) | https://www.bu.edu/dental/ | 200 | 0 |
| 18:07:25 | harvard-hbs-am | homepage (record website_url) | https://www.hbs.edu/faculty/units/am/Pages/default.aspx | 200 | 1 → https://www.hbs.edu/faculty/academic-units/accounting-and-management |
| 18:07:26 | mit-hst | homepage (record website_url) | https://hst.mit.edu | 200 | 0 → https://hst.mit.edu/ |
| 18:07:27 | northeastern-cos | homepage (record website_url) | https://cos.northeastern.edu/ | 200 | 0 |
| 18:07:28 | tufts-gsbs | homepage (record website_url) | https://gsbs.tufts.edu/ | 200 | 0 |
| 18:07:28 | umass-boston-engineering | homepage (record website_url) | https://www.umb.edu/science-mathematics/academic-departments/engineering/ | 200 | 0 |
| 18:07:29 | bc-computer-science | homepage (record website_url) | https://www.bc.edu/content/bc-web/schools/morrissey/departments/computer-science.html | 200 | 0 |
| 18:07:30 | brandeis-physics | homepage (record website_url) | https://www.brandeis.edu/physics/index.html | 200 | 0 |
| 18:07:31 | bu-gms | homepage (record website_url) | https://www.bumc.bu.edu/gms/ | 200 | 0 |
| 18:07:31 | harvard-hbs-bgie | homepage (record website_url) | https://www.hbs.edu/faculty/units/bgie/Pages/default.aspx | 200 | 1 → https://www.hbs.edu/faculty/academic-units/business-government-and-the-international-economy |
| 18:07:33 | mit-linguistics | homepage (record website_url) | https://linguistics.mit.edu/ | 403 | 0 |
| 18:07:34 | northeastern-csd | homepage (record website_url) | https://bouve.northeastern.edu/academics/school-of-clinical-and-rehabilitation-sciences/communication-sciences-and-disorders/ | 200 | 0 |
| 18:07:35 | tufts-immunology | homepage (record website_url) | https://medicine.tufts.edu/about/departments-offices/academic-departments/immunology | 200 | 0 |
| 18:07:36 | umass-boston-mathematics | homepage (record website_url) | https://www.umb.edu/science-mathematics/academic-departments/mathematics/ | 200 | 0 |
| 18:07:36 | bc-eesc | homepage (record website_url) | https://www.bc.edu/content/bc-web/schools/morrissey/departments/eesc.html | 200 | 0 |
| 18:07:37 | brandeis-psychology | homepage (record website_url) | https://www.brandeis.edu/psychology/index.html | 200 | 0 |
| 18:07:38 | bu-pardee | homepage (record website_url) | https://www.bu.edu/pardeeschool/ | 200 | 0 |
| 18:07:39 | harvard-hbs-em | homepage (record website_url) | https://www.hbs.edu/faculty/units/em/Pages/default.aspx | 200 | 1 → https://www.hbs.edu/faculty/academic-units/entrepreneurial-management |
| 18:07:40 | mit-literature | homepage (record website_url) | https://lit.mit.edu/ | 200 | 0 |
| 18:07:43 | northeastern-dmsb | homepage (record website_url) | https://damore-mckim.northeastern.edu/ | 200 | 0 |
| 18:07:43 | tufts-mbm | homepage (record website_url) | https://medicine.tufts.edu/about/departments-offices/academic-departments/molecular-biology-and-microbiology | 200 | 0 |
| 18:07:44 | umass-boston-mccormack | homepage (record website_url) | https://www.umb.edu/mccormack/ | 200 | 0 |
| 18:07:45 | bc-engineering | homepage (record website_url) | https://www.bc.edu/content/bc-web/schools/morrissey/departments/engineering.html | 200 | 0 |
| 18:07:46 | bu-physics | homepage (record website_url) | https://www.bu.edu/physics/ | 200 | 0 |
| 18:07:47 | harvard-hbs-finance | homepage (record website_url) | https://www.hbs.edu/faculty/units/finance/Pages/default.aspx | 200 | 1 → https://www.hbs.edu/faculty/academic-units/finance |
| 18:07:49 | mit-mta | homepage (record website_url) | https://mta.mit.edu/ | 200 | 0 |
| 18:07:49 | northeastern-mes | homepage (record website_url) | https://cos.northeastern.edu/marine-environmental-sciences/ | 200 | 0 |
| 18:07:50 | tufts-medicine | homepage (record website_url) | https://medicine.tufts.edu/ | 200 | 0 |
| 18:07:51 | umass-boston-physics | homepage (record website_url) | https://www.umb.edu/science-mathematics/academic-departments/physics/ | 200 | 0 |
| 18:07:52 | bc-math | homepage (record website_url) | https://www.bc.edu/content/bc-web/schools/morrissey/departments/math.html | 200 | 0 |
| 18:07:53 | bu-ppb | homepage (record website_url) | https://www.bumc.bu.edu/ppb/ | 200 | 0 |
| 18:07:53 | harvard-hbs-gm | homepage (record website_url) | https://www.hbs.edu/faculty/units/gm/Pages/default.aspx | 200 | 1 → https://www.hbs.edu/faculty/academic-units/general-management |
| 18:07:55 | mit-philosophy | homepage (record website_url) | https://philosophy.mit.edu/ | 200 | 0 |
| 18:07:56 | northeastern-nursing | homepage (record website_url) | https://bouve.northeastern.edu/academics/school-of-nursing/ | 200 | 0 |
| 18:07:57 | tufts-neuroscience | homepage (record website_url) | https://medicine.tufts.edu/about/departments-offices/academic-departments/neuroscience | 200 | 0 |
| 18:07:58 | umass-boston-school-for-environment | homepage (record website_url) | https://www.umb.edu/environment/ | 200 | 0 |
| 18:07:58 | bc-physics | homepage (record website_url) | https://www.bc.edu/content/bc-web/schools/morrissey/departments/physics.html | 200 | 0 |
| 18:07:59 | bu-questrom-is | homepage (record website_url) | https://www.bu.edu/questrom/faculty/academic-departments/information-systems/ | 200 | 0 |
| 18:08:00 | harvard-hbs-marketing | homepage (record website_url) | https://www.hbs.edu/faculty/units/marketing/Pages/default.aspx | 200 | 1 → https://www.hbs.edu/faculty/academic-units/marketing |
| 18:08:02 | mit-polisci | homepage (record website_url) | https://polisci.mit.edu/ | 200 | 0 |
| 18:08:03 | northeastern-pharm-sci | homepage (record website_url) | https://bouve.northeastern.edu/academics/school-of-pharmacy-and-pharmaceutical-sciences/pharmaceutical-sciences/ | 200 | 1 → https://bouve.northeastern.edu/academics/school-of-pharmacy-and-pharmaceutical-sciences/pharmaceutical-and-biomedical-sciences/ |
| 18:08:04 | tufts-phcm | homepage (record website_url) | https://medicine.tufts.edu/about/departments-offices/academic-departments/public-health-community-medicine | 200 | 0 |
| 18:08:05 | bc-psychology-neuroscience | homepage (record website_url) | https://www.bc.edu/content/bc-web/schools/morrissey/departments/psychology-neuroscience.html | 200 | 0 |
| 18:08:05 | bu-questrom-mo | homepage (record website_url) | https://www.bu.edu/questrom/faculty/academic-departments/management-organizations/ | 200 | 0 |
| 18:08:06 | harvard-hbs-nom | homepage (record website_url) | https://www.hbs.edu/faculty/units/nom/Pages/default.aspx | 200 | 1 → https://www.hbs.edu/faculty/academic-units/negotiation-organization-and-markets |
| 18:08:08 | mit-shass | homepage (record website_url) | https://shass.mit.edu/ | 200 | 0 |
| 18:08:09 | northeastern-physics | homepage (record website_url) | https://cos.northeastern.edu/physics/ | 200 | 0 |
| 18:08:10 | tufts-polisci | homepage (record website_url) | https://as.tufts.edu/politicalscience | 200 | 0 |
| 18:08:11 | bc-sociology | homepage (record website_url) | https://www.bc.edu/content/bc-web/schools/morrissey/departments/sociology.html | 200 | 0 |
| 18:08:11 | bu-questrom-mppl | homepage (record website_url) | https://www.bu.edu/questrom/faculty/academic-departments/markets-public-policy-law/ | 200 | 0 |
| 18:08:12 | harvard-hbs-ob | homepage (record website_url) | https://www.hbs.edu/faculty/units/ob/Pages/default.aspx | 200 | 1 → https://www.hbs.edu/faculty/academic-units/organizational-behavior |
| 18:08:14 | mit-sloan-applied-economics | homepage (record website_url) | https://mitsloan.mit.edu/faculty/academic-groups/applied-economics/about-applied-economics | 200 | 0 |
| 18:08:14 | northeastern-policyschool | homepage (record website_url) | https://cssh.northeastern.edu/policyschool/ | 200 | 0 |
| 18:08:16 | tufts-tisch | homepage (record website_url) | https://tischcollege.tufts.edu/ | 200 | 0 |
| 18:08:17 | bu-questrom-otm | homepage (record website_url) | https://www.bu.edu/questrom/faculty/academic-departments/operations-technology-management/ | 200 | 0 |
| 18:08:18 | harvard-hbs-strategy | homepage (record website_url) | https://www.hbs.edu/faculty/units/strategy/Pages/default.aspx | 200 | 1 → https://www.hbs.edu/faculty/academic-units/strategy |
| 18:08:19 | mit-sloan-gem | homepage (record website_url) | https://mitsloan.mit.edu/faculty/academic-groups/global-economics-management/about-us | 200 | 0 |
| 18:08:20 | northeastern-psychology | homepage (record website_url) | https://cos.northeastern.edu/psychology | 200 | 1 → https://cos.northeastern.edu/psychology/ |
| 18:08:21 | tufts-vet-idgh | homepage (record website_url) | https://vet.tufts.edu/infectious-disease-global-health | 200 | 0 |
| 18:08:22 | bu-questrom-si | homepage (record website_url) | https://www.bu.edu/questrom/faculty/academic-departments/strategy-innovation/ | 200 | 0 |
| 18:08:23 | harvard-hbs-tom | homepage (record website_url) | https://www.hbs.edu/faculty/units/tom/Pages/default.aspx | 200 | 1 → https://www.hbs.edu/faculty/academic-units/technology-and-operations-management |
| 18:08:24 | mit-sloan-it | homepage (record website_url) | https://mitsloan.mit.edu/faculty/academic-groups/information-technology/about-us | 200 | 0 |
| 18:08:25 | northeastern-pt | homepage (record website_url) | https://bouve.northeastern.edu/academics/school-of-clinical-and-rehabilitation-sciences/physical-therapy-movement-and-rehabilitation-sciences/ | 200 | 0 |
| 18:08:26 | bu-questrom | homepage (record website_url) | https://www.bu.edu/questrom | 200 | 1 → https://www.bu.edu/questrom/ |
| 18:08:27 | harvard-hbs | homepage (record website_url) | https://www.hbs.edu/ | 200 | 0 |
| 18:08:28 | mit-sloan-ties | homepage (record website_url) | https://mitsloan.mit.edu/faculty/academic-groups/ties/about-us | 200 | 0 |
| 18:08:29 | northeastern-public-health | homepage (record website_url) | https://bouve.northeastern.edu/academics/school-of-community-health-and-behavioral-sciences/public-health-and-health-sciences/ | 200 | 0 |
| 18:08:30 | bu-sargent | homepage (record website_url) | https://www.bu.edu/sargent/ | 200 | 0 |
| 18:08:31 | harvard-hls | homepage (record website_url) | https://hls.harvard.edu/ | 200 | 0 |
| 18:08:32 | mit-sloan-wos | homepage (record website_url) | https://mitsloan.mit.edu/faculty/academic-groups/work-and-organization-studies/about-us | 200 | 0 |
| 18:08:33 | bu-sph-biostatistics | homepage (record website_url) | https://www.bu.edu/sph/departments/biostatistics/ | 200 | 0 |
| 18:08:33 | harvard-hms-bcmp | homepage (record website_url) | https://bcmp.hms.harvard.edu/ | 200 | 0 |
| 18:08:35 | mit-sloan | homepage (record website_url) | https://mitsloan.mit.edu/ | 200 | 0 |
| 18:08:35 | bu-sph-chs | homepage (record website_url) | https://www.bu.edu/sph/departments/community-health-sciences/ | 200 | 0 |
| 18:08:36 | harvard-hms-cellbio | homepage (record website_url) | https://cellbio.hms.harvard.edu/ | 200 | 0 |
| 18:08:37 | mit-sts | homepage (record website_url) | https://sts-program.mit.edu/ | 200 | 0 |
| 18:08:38 | bu-sph-envhealth | homepage (record website_url) | https://www.bu.edu/sph/departments/environmental-health/ | 200 | 0 |
| 18:08:39 | harvard-hms-dbmi | homepage (record website_url) | https://dbmi.hms.harvard.edu/ | 200 | 0 |
| 18:08:40 | bu-sph-epi | homepage (record website_url) | https://www.bu.edu/sph/departments/epidemiology/ | 200 | 0 |
| 18:08:40 | harvard-hms-genetics | homepage (record website_url) | https://genetics.hms.harvard.edu/ | 200 | 0 |
| 18:08:41 | bu-sph-globalhealth | homepage (record website_url) | https://www.bu.edu/sph/departments/global-health/ | 200 | 0 |
| 18:08:42 | harvard-hms-ghsm | homepage (record website_url) | https://ghsm.hms.harvard.edu/ | 200 | 0 |
| 18:08:43 | bu-sph-hlpm | homepage (record website_url) | https://www.bu.edu/sph/departments/health-law-policy-and-management/ | 200 | 0 |
| 18:08:44 | harvard-hms-hcp | homepage (record website_url) | https://hcp.hms.harvard.edu/ | 200 | 0 |
| 18:08:45 | bu-ssw | homepage (record website_url) | https://www.bu.edu/ssw/ | 200 | 0 |
| 18:08:46 | harvard-hms-immunology | homepage (record website_url) | https://immunology.hms.harvard.edu/ | 200 | 0 |
| 18:08:47 | bu-vim | homepage (record website_url) | https://www.bumc.bu.edu/virol-immunol-microbio/ | 200 | 0 |
| 18:08:48 | harvard-hms-microbiology | homepage (record website_url) | https://micro.hms.harvard.edu/ | 200 | 0 |
| 18:08:49 | bu-wheelock | homepage (record website_url) | https://www.bu.edu/sed/ | 200 | 2 → https://www.bu.edu/wheelock/ |
| 18:08:50 | harvard-hms-neurobiology | homepage (record website_url) | https://neuro.hms.harvard.edu/ | 200 | 0 |
| 18:08:51 | harvard-hms-sysbio | homepage (record website_url) | https://sysbio.med.harvard.edu/ | 200 | 0 |
| 18:08:52 | harvard-hsph-biostatistics | homepage (record website_url) | https://hsph.harvard.edu/department/biostatistics/ | 200 | 0 |
| 18:08:52 | harvard-hsph-environmental-health | homepage (record website_url) | https://hsph.harvard.edu/department/environmental-health/ | 200 | 0 |
| 18:08:53 | harvard-hsph-epidemiology | homepage (record website_url) | https://hsph.harvard.edu/department/epidemiology/ | 200 | 0 |
| 18:08:54 | harvard-hsph-ghp | homepage (record website_url) | https://hsph.harvard.edu/department/global-health-population/ | 200 | 0 |
| 18:08:55 | harvard-hsph-hpm | homepage (record website_url) | https://hsph.harvard.edu/department/health-policy-management/ | 200 | 0 |
| 18:08:56 | harvard-hsph-iid | homepage (record website_url) | https://hsph.harvard.edu/department/immunology-infectious-diseases/ | 200 | 0 |
| 18:08:56 | harvard-hsph-molecular-metabolism | homepage (record website_url) | https://hsph.harvard.edu/department/molecular-metabolism/ | 200 | 0 |
| 18:08:57 | harvard-hsph-nutrition | homepage (record website_url) | https://hsph.harvard.edu/department/nutrition/ | 200 | 0 |
| 18:08:58 | harvard-hsph-sbs | homepage (record website_url) | https://hsph.harvard.edu/department/social-behavioral-sciences/ | 200 | 0 |
| 18:08:59 | harvard-math | homepage (record website_url) | https://www.math.harvard.edu/ | 403 | 0 |
| 18:09:00 | harvard-radcliffe | homepage (record website_url) | https://www.radcliffe.harvard.edu/ | 200 | 0 |
| 18:09:00 | harvard-scrb | homepage (record website_url) | https://hscrb.harvard.edu/ | 200 | 0 |
| 18:09:02 | harvard-seas-applied-math | homepage (record website_url) | https://seas.harvard.edu/applied-mathematics | 200 | 0 |
| 18:09:03 | harvard-seas-applied-physics | homepage (record website_url) | https://seas.harvard.edu/applied-physics | 200 | 0 |
| 18:09:03 | harvard-seas-bioengineering | homepage (record website_url) | https://seas.harvard.edu/bioengineering | 200 | 0 |
| 18:09:04 | harvard-seas-cs | homepage (record website_url) | https://seas.harvard.edu/computer-science | 200 | 0 |
| 18:09:05 | harvard-seas-ece | homepage (record website_url) | https://seas.harvard.edu/electrical-computer-engineering | 200 | 0 |
| 18:09:06 | harvard-seas-ese | homepage (record website_url) | https://seas.harvard.edu/environmental-science-engineering | 200 | 0 |
| 18:09:07 | harvard-seas-msme | homepage (record website_url) | https://seas.harvard.edu/materials-science-mechanical-engineering | 200 | 0 |
| 18:09:07 | harvard-seas | homepage (record website_url) | https://seas.harvard.edu/ | 200 | 0 |
| 18:11:26 | p2-000 | p2:bu-anatneuro | https://www.bumc.bu.edu/anatneuro/faculty | 200 | 1 → https://www.bumc.bu.edu/anatneuro/faculty/ |
| 18:11:27 | p2-001 | p2:bu-astronomy | https://www.bu.edu/astronomy/people/ | 200 | 0 |
| 18:11:29 | p2-002 | p2:bu-astronomy | https://www.bu.edu/astronomy/people/faculty/ | 200 | 0 |
| 18:11:30 | p2-003 | p2:bu-cas | https://www.bu.edu/cas/faculty-staff/ | 200 | 0 |
| 18:11:31 | p2-004 | p2:bu-cas | https://www.bu.edu/cas/contact-information/ | 200 | 0 |
| 18:11:32 | p2-005 | p2:bu-dental | https://www.bu.edu/dental/about/ | 200 | 0 |
| 18:11:33 | p2-006 | p2:bu-dental | https://www.bu.edu/dental/community/ | 200 | 0 |
| 18:11:34 | p2-007 | p2:bu-pardee | https://www.bu.edu/pardeeschool/academics/faculty/core-faculty/ | 200 | 1 → https://www.bu.edu/pardeeschool/academics/core-faculty/ |
| 18:11:36 | p2-008 | p2:bu-pardee | https://www.bu.edu/pardeeschool/about/ | 200 | 0 |
| 18:11:37 | p2-009 | p2:bu-physics | https://www.bu.edu/physics/people/ | 200 | 0 |
| 18:11:38 | p2-010 | p2:bu-physics | https://www.bu.edu/physics/people/faculty-lecturers/ | 200 | 0 |
| 18:11:39 | p2-011 | p2:bu-ppb | https://www.bumc.bu.edu/ppb/about/ | 200 | 0 |
| 18:11:40 | p2-012 | p2:bu-ppb | https://www.bumc.bu.edu/ppb/about/map-directions/ | 200 | 0 |
| 18:11:41 | p2-013 | p2:bu-questrom | https://www.bu.edu/questrom/about/ | 200 | 0 |
| 18:11:42 | p2-014 | p2:bu-questrom | https://www.bu.edu/questrom/faculty/ | 200 | 0 |
| 18:11:43 | p2-015 | p2:bu-vim | https://www.bumc.bu.edu/virol-immunol-microbio/about/ | 200 | 0 |
| 18:11:44 | p2-016 | p2:bu-vim | https://www.bumc.bu.edu/virol-immunol-microbio/people/faculty/ | 200 | 0 |
| 18:11:45 | p2-017 | p2:bu-wheelock | https://www.bu.edu/wheelock/about/contact/ | 200 | 0 |
| 18:11:46 | p2-018 | p2:bu-wheelock | https://www.bu.edu/wheelock/news/ | 200 | 0 |
| 18:11:47 | p2-019 | p2:bu-gms | https://www.bumc.bu.edu/gms/about/ | 200 | 0 |
| 18:11:48 | p2-020 | p2:bu-gms | https://www.bumc.bu.edu/gms/about/contact-us/ | 200 | 0 |
| 18:11:49 | p2-021 | p2:harvard-government | https://www.gov.harvard.edu/people/ | 200 | 0 |
| 18:11:50 | p2-022 | p2:harvard-government | https://www.gov.harvard.edu/undergraduate/ | 200 | 0 |
| 18:11:51 | p2-023 | p2:harvard-hms-bcmp | https://bcmp.hms.harvard.edu/about-us | 200 | 0 |
| 18:11:53 | p2-024 | p2:harvard-hms-bcmp | https://bcmp.hms.harvard.edu/people | 200 | 0 |
| 18:11:54 | p2-025 | p2:harvard-hms-ghsm | https://ghsm.hms.harvard.edu/about | 200 | 0 |
| 18:11:55 | p2-026 | p2:harvard-hms-ghsm | https://ghsm.hms.harvard.edu/about/contact-us | 200 | 0 |
| 18:11:56 | p2-027 | p2:harvard-hms-immunology | https://immunology.hms.harvard.edu/welcome | 200 | 0 |
| 18:11:57 | p2-028 | p2:harvard-hms-immunology | https://immunology.hms.harvard.edu/people/faculty | 200 | 0 |
| 18:11:58 | p2-029 | p2:harvard-hms-neurobiology | https://neuro.hms.harvard.edu/people | 200 | 0 |
| 18:11:59 | p2-030 | p2:harvard-hms-neurobiology | https://neuro.hms.harvard.edu/life-department/about-us | 200 | 0 |
| 18:12:00 | p2-031 | p2:harvard-hms-sysbio | https://sysbio.med.harvard.edu/community | 200 | 0 |
| 18:12:00 | p2-032 | p2:harvard-hms-sysbio | https://sysbio.med.harvard.edu/contact-us | 200 | 0 |
| 18:12:01 | p2-033 | p2:harvard-hsph-environmental-health | https://hsph.harvard.edu/department/environmental-health/about/ | 200 | 0 |
| 18:12:02 | p2-034 | p2:harvard-hsph-epidemiology | https://hsph.harvard.edu/department/epidemiology/staff/ | 200 | 0 |
| 18:12:03 | p2-035 | p2:harvard-hsph-hpm | https://hsph.harvard.edu/department/health-policy-management/staff/ | 200 | 0 |
| 18:12:04 | p2-036 | p2:harvard-hsph-iid | https://hsph.harvard.edu/department/immunology-infectious-diseases/staff/ | 200 | 0 |
| 18:12:05 | p2-037 | p2:harvard-hsph-molecular-metabolism | https://hsph.harvard.edu/department/molecular-metabolism/faculty/ | 200 | 0 |
| 18:12:07 | p2-038 | p2:harvard-hsph-nutrition | https://hsph.harvard.edu/department/nutrition/staff/ | 200 | 0 |
| 18:12:07 | p2-039 | p2:harvard-hsph-sbs | https://hsph.harvard.edu/department/social-behavioral-sciences/staff/ | 200 | 0 |
| 18:12:08 | p2-040 | p2:harvard-radcliffe | https://www.radcliffe.harvard.edu/about-the-institute | 200 | 0 |
| 18:12:10 | p2-041 | p2:harvard-scrb | https://hscrb.harvard.edu/people/ | 200 | 0 |
| 18:12:11 | p2-042 | p2:harvard-scrb | https://hscrb.harvard.edu/labs/administration/ | 200 | 0 |
| 18:12:12 | p2-043 | p2:harvard-hbs | https://www.hbs.edu/faculty/directory?audience=Current | 200 | 0 |
| 18:12:13 | p2-044 | p2:harvard-hbs | https://www.hbs.edu/about | 200 | 0 |
| 18:12:15 | p2-045 | p2:mit-anthropology | https://anthropology.mit.edu/about | 200 | 0 |
| 18:12:15 | p2-046 | p2:mit-anthropology | https://anthropology.mit.edu/people/faculty | 200 | 0 |
| 18:12:16 | p2-047 | p2:mit-cmsw | https://cmsw.mit.edu/contact/ | 200 | 0 |
| 18:12:17 | p2-048 | p2:mit-cmsw | https://cmsw.mit.edu/about/ | 200 | 0 |
| 18:12:18 | p2-049 | p2:mit-economics | https://economics.mit.edu/contact | 200 | 0 |
| 18:12:19 | p2-050 | p2:mit-economics | https://economics.mit.edu/about | 200 | 0 |
| 18:12:20 | p2-051 | p2:mit-history | https://history.mit.edu/faculty/ | 200 | 0 |
| 18:12:21 | p2-052 | p2:mit-history | https://history.mit.edu/administration/ | 200 | 0 |
| 18:12:22 | p2-053 | p2:mit-hst | https://hst.mit.edu/about/contact-us | 200 | 0 |
| 18:12:23 | p2-054 | p2:mit-hst | https://hst.mit.edu/about | 200 | 0 |
| 18:12:24 | p2-055 | p2:mit-literature | https://lit.mit.edu/about/ | 200 | 0 |
| 18:12:25 | p2-056 | p2:mit-literature | https://lit.mit.edu/our-people/ | 200 | 0 |
| 18:12:26 | p2-057 | p2:mit-polisci | https://polisci.mit.edu/graduate/opportunities | 200 | 0 |
| 18:12:27 | p2-058 | p2:mit-polisci | https://polisci.mit.edu/people/faculty | 200 | 0 |
| 18:12:28 | p2-059 | p2:mit-shass | https://shass.mit.edu/meet-our-community/staff/ | 200 | 0 |
| 18:12:29 | p2-060 | p2:mit-shass | https://shass.mit.edu/for-faculty-staff/resources/ | 200 | 0 |
| 18:12:29 | p2-061 | p2:mit-sts | https://sts-program.mit.edu/people/ | 200 | 1 → https://sts-program.mit.edu/people/sts-faculty/ |
| 18:12:33 | p2-062 | p2:mit-sts | https://sts-program.mit.edu/about-us/ | 200 | 0 |
| 18:12:34 | p2-063 | p2:mit-sloan | https://mitsloan.mit.edu/faculty/faculty-directory | 200 | 0 |
| 18:12:34 | p2-064 | p2:mit-sloan | https://mitsloan.mit.edu/about/why-mit-sloan | 200 | 0 |
| 18:12:35 | p2-065 | p2:northeastern-cos | https://cos.northeastern.edu/about/contact-information/ | 200 | 0 |
| 18:12:36 | p2-066 | p2:northeastern-cos | https://cos.northeastern.edu/about/ | 200 | 0 |
| 18:12:37 | p2-067 | p2:northeastern-bouve | https://bouve.northeastern.edu/about/ | 200 | 0 |
| 18:12:38 | p2-068 | p2:northeastern-bouve | https://bouve.northeastern.edu/directory/ | 200 | 0 |
| 18:12:39 | p2-069 | p2:tufts-as | https://as.tufts.edu/about | 200 | 0 |
| 18:12:39 | p2-070 | p2:tufts-as | https://as.tufts.edu/about/contact-us | 200 | 0 |
| 18:12:40 | p2-071 | p2:tufts-dmcb, p2:tufts-immunology, p2:tufts-mbm, p2:tufts-medicine, p2:tufts-neuroscience, p2:tufts-phcm | https://medicine.tufts.edu/information/faculty | 200 | 0 |
| 18:12:41 | p2-072 | p2:tufts-dmcb, p2:tufts-immunology, p2:tufts-mbm, p2:tufts-medicine, p2:tufts-neuroscience, p2:tufts-phcm | https://medicine.tufts.edu/information/staff | 200 | 0 |
| 18:12:42 | p2-073 | p2:tufts-polisci | https://as.tufts.edu/resources-staff | 403 | 0 |
| 18:12:43 | p2-074 | p2:tufts-polisci | https://as.tufts.edu/politicalscience/about | 200 | 0 |
| 18:12:43 | p2-075 | p2:tufts-tisch | https://tischcollege.tufts.edu/about | 200 | 0 |
| 18:12:44 | p2-076 | p2:tufts-tisch | https://tischcollege.tufts.edu/about/staff | 200 | 0 |
| 18:12:45 | p2-077 | p2:tufts-gsbs | https://gsbs.tufts.edu/about | 200 | 0 |
| 18:12:46 | p2-078 | p2:tufts-gsbs | https://gsbs.tufts.edu/about/staff | 200 | 0 |
| 18:12:47 | p2-079 | p2:tufts-friedman | https://nutrition.tufts.edu/alumni/resources | 200 | 0 |
| 18:12:48 | p2-080 | p2:tufts-friedman | https://nutrition.tufts.edu/alumni/contact | 200 | 0 |
| 18:12:49 | p2-081 | p2:tufts-vet-idgh | https://vet.tufts.edu/people/faculty | 200 | 1 → https://vet.tufts.edu/faculty |
| 18:12:50 | p2-082 | p2:tufts-vet-idgh | https://vet.tufts.edu/faculty-resources | 200 | 0 |
| 18:12:51 | p2-083 | p2:brandeis-biology | https://www.brandeis.edu/biology/faculty/index.html | 200 | 0 |
| 18:12:52 | p2-084 | p2:brandeis-biology | https://www.brandeis.edu/biology/contact.html | 200 | 0 |
| 18:12:52 | p2-085 | p2:brandeis-chemistry | https://www.brandeis.edu/chemistry/resources/index.html | 200 | 0 |
| 18:12:53 | p2-086 | p2:brandeis-chemistry | https://www.brandeis.edu/chemistry/faculty/index.html | 200 | 0 |
| 18:12:54 | p2-087 | p2:brandeis-physics | https://www.brandeis.edu/physics/people/index.html | 200 | 0 |
| 18:12:55 | p2-088 | p2:brandeis-physics | https://www.brandeis.edu/physics/people/staff.html | 200 | 0 |
| 18:12:56 | p2-089 | p2:brandeis-psychology | https://www.brandeis.edu/psychology/masters/resources.html | 200 | 0 |
| 18:12:56 | p2-090 | p2:brandeis-psychology | https://www.brandeis.edu/psychology/people/index.html | 200 | 0 |
| 18:12:57 | p2-091 | p2:brandeis-computer-science | https://www.brandeis.edu/computer-science/people/index.html | 200 | 0 |
| 18:12:58 | p2-092 | p2:brandeis-computer-science | https://www.brandeis.edu/computer-science/contact.html | 200 | 0 |
| 18:12:59 | p2-093 | p2:umass-boston-biochemistry | https://www.umb.edu/science-mathematics/academic-departments/biochemistry/faculty-staff/ | 200 | 0 |
| 18:13:00 | p2-094 | p2:umass-boston-biology | https://www.umb.edu/science-mathematics/academic-departments/biology/faculty-staff/ | 200 | 0 |
| 18:13:01 | p2-095 | p2:umass-boston-chemistry | https://www.umb.edu/science-mathematics/academic-departments/chemistry/faculty-staff/ | 200 | 0 |
| 18:13:02 | p2-096 | p2:umass-boston-computer-science | https://www.umb.edu/science-mathematics/academic-departments/computer-science/faculty-staff/ | 200 | 0 |
| 18:13:03 | p2-097 | p2:umass-boston-engineering | https://www.umb.edu/science-mathematics/academic-departments/engineering/faculty-staff/ | 200 | 0 |
| 18:13:04 | p2-098 | p2:umass-boston-mathematics | https://www.umb.edu/science-mathematics/academic-departments/mathematics/faculty-staff/ | 200 | 0 |
| 18:13:04 | p2-099 | p2:umass-boston-physics | https://www.umb.edu/science-mathematics/academic-departments/physics/about/ | 200 | 0 |
| 18:13:05 | p2-100 | p2:umass-boston-physics | https://www.umb.edu/science-mathematics/academic-departments/physics/contact/ | 200 | 0 |
| 18:13:06 | p2-101 | t:bc-biology | https://www.bc.edu/content/bc-web/schools/morrissey/departments/biology/about/open-positions.html | 200 | 0 |
| 18:13:07 | p2-102 | t:bc-carroll | https://www.bc.edu/content/bc-web/schools/carroll-school/faculty-research/jobs.html | 200 | 0 |
| 18:13:07 | p2-103 | t:bc-chemistry | https://www.bc.edu/content/bc-web/schools/morrissey/departments/chemistry/about/open-positions.html | 200 | 0 |
| 18:13:08 | p2-104 | t:bc-computer-science | https://www.bc.edu/content/bc-web/schools/morrissey/departments/computer-science/about/job-openings.html | 200 | 0 |
| 18:13:09 | p2-105 | t:bc-eesc | https://www.bc.edu/content/bc-web/schools/morrissey/departments/eesc/about/openings.html | 200 | 0 |
| 18:13:10 | p2-106 | t:bc-engineering | https://www.bc.edu/content/bc-web/schools/morrissey/departments/engineering/about/open-positions.html | 200 | 0 |
| 18:13:11 | p2-107 | t:bc-math | https://www.bc.edu/content/bc-web/schools/morrissey/departments/math/about/open-positions.html | 200 | 0 |
| 18:13:11 | p2-108 | t:bc-physics | https://www.bc.edu/content/bc-web/schools/morrissey/departments/physics/about/open-positions.html | 200 | 0 |
| 18:13:12 | p2-109 | t:bc-psychology-neuroscience | https://www.bc.edu/content/bc-web/schools/morrissey/departments/psychology-neuroscience/about/openings.html | 200 | 0 |
| 18:13:13 | p2-110 | t:bc-sociology | https://www.bc.edu/content/bc-web/schools/morrissey/departments/sociology/about/open-positions.html | 200 | 0 |
| 18:13:14 | p2-111 | t:brandeis-mathematics | https://www.brandeis.edu/mathematics/jobs-open/index.html | 200 | 0 |
| 18:13:15 | p2-112 | t:bu-cds | https://www.bu.edu/cds-faculty/culture-community/join-us/ | 200 | 0 |
| 18:13:16 | p2-113 | t:bu-sargent | https://www.bu.edu/sargent/about-us/work-with-us/ | 200 | 0 |
| 18:13:17 | p2-114 | t:bu-ssw | https://www.bu.edu/ssw/about/work-with-us/ | 200 | 0 |
| 18:13:18 | p2-115 | t:bu-sph-x | https://www.bu.edu/sph/careers/for-faculty-staff/ | 200 | 0 |
| 18:13:19 | p2-116 | t:dana-farber-cancer-immunology-virology | https://www.dana-farber.org/research/departments-centers/cancer-immunology-virology/careers | 200 | 0 |
| 18:13:20 | p2-117 | t:harvard-eps | https://eps.harvard.edu/about/employment-opportunities/ | 200 | 0 |
| 18:13:21 | p2-118 | t:harvard-gsd | https://www.gsd.harvard.edu/offices-and-facilities/faculty-affairs/open-positions/ | 200 | 0 |
| 18:13:22 | p2-119 | t:harvard-gsd-2 | https://www.gsd.harvard.edu/about/careers-at-the-gsd/ | 200 | 0 |
| 18:13:22 | p2-120 | t:harvard-gse | https://www.gse.harvard.edu/about/careers | 200 | 0 |
| 18:13:23 | p2-121 | t:harvard-hbs-x | https://www.hbs.edu/faculty/positions | 200 | 0 |
| 18:13:25 | p2-122 | t:harvard-hbs-emp | https://www.hbs.edu/employment | 200 | 0 |
| 18:13:26 | p2-123 | t:harvard-hms-cellbio | https://cellbio.hms.harvard.edu/about-us/careers | 200 | 0 |
| 18:13:27 | p2-124 | t:harvard-hms-dbmi | https://dbmi.hms.harvard.edu/careers | 200 | 0 |
| 18:13:28 | p2-125 | t:harvard-hms-genetics | https://postdoc.hms.harvard.edu/postdocopps | 403 | 0 |
| 18:13:29 | p2-126 | t:harvard-hms-hcp | https://hcp.hms.harvard.edu/about/employment-opportunities | 200 | 0 |
| 18:13:30 | p2-127 | t:harvard-hms-microbiology | https://micro.hms.harvard.edu/academics/research-positions | 200 | 0 |
| 18:13:30 | p2-128 | t:harvard-hsph-biostatistics | https://hsph.harvard.edu/department/biostatistics/job-openings/ | 200 | 0 |
| 18:13:31 | p2-129 | t:harvard-hsph-ghp | https://hsph.harvard.edu/department/global-health-population/faculty-academic-and-staff-open-positions/ | 200 | 0 |
| 18:13:33 | p2-130 | t:harvard-seas | https://seas.harvard.edu/about-us/employment-jobs | 200 | 0 |
| 18:13:34 | p2-131 | t:northeastern-biology | https://northeastern.wd1.myworkdayjobs.com/careers?q=biology | 429 | 0 |
| 18:13:34 | p2-132 | t:northeastern-chemistry | https://northeastern.wd1.myworkdayjobs.com/careers?q=chemistry | 429 | 0 |
| 18:13:35 | p2-133 | t:northeastern-mes | https://northeastern.wd1.myworkdayjobs.com/careers?q=marine+science | 429 | 0 |
| 18:13:36 | p2-134 | t:northeastern-physics | https://northeastern.wd1.myworkdayjobs.com/careers?q=physics | 429 | 0 |
| 18:13:37 | p2-135 | t:northeastern-psychology | https://northeastern.wd1.myworkdayjobs.com/careers?q=psychology | 429 | 0 |
| 18:13:37 | p2-136 | t:northeastern-policyschool | https://cssh.northeastern.edu/cssh-people/faculty-positions/ | 200 | 0 |
| 18:13:38 | p2-137 | t:tufts-dental-bcts | https://dental.tufts.edu/about/careers | 200 | 0 |
| 18:13:39 | p2-138 | t:tufts-friedman | https://careers.nutrition.tufts.edu | 200 | 0 → https://careers.nutrition.tufts.edu/ |
| 18:13:40 | p2-139 | t:umass-boston-physics | https://www.umb.edu/science-mathematics/academic-departments/physics/career-opportunities/ | 200 | 0 |
| 18:13:41 | p2-140 | t:harvard-scrb | https://hscrb.harvard.edu/jobs/ | 200 | 0 |
| 18:13:42 | p2-141 | t:harvard-radcliffe | https://www.radcliffe.harvard.edu/radcliffe-careers | 200 | 0 |
| 18:13:43 | p2-142 | t:mit-sloan | https://mitsloan.mit.edu/work-mit-sloan | 200 | 0 |
| 18:13:44 | p2-143 | t:northeastern-bouve | https://bouve.northeastern.edu/about/bouve-human-resources/ | 200 | 0 |
| 18:13:45 | p2-144 | t:harvard-hbs-faculty | https://www.hbs.edu/faculty/Pages/default.aspx | 200 | 1 → https://www.hbs.edu/faculty |
| 18:15:31 | p3-jobs-tufts | target check (tufts-medicine) | https://jobs.tufts.edu/ | timeout | 0 |
| 18:15:57 | p3-bu-silkroad | target (bu-questrom) | https://bu.silkroad.com/epostings/index.cfm?fuseaction=app.allpositions&company_id=15509&version=1 | 200 | 0 |
| 18:15:58 | p3-hbs-faculty | linking page (harvard-hbs) | https://www.hbs.edu/faculty | 200 | 0 |
| 18:19:57 | p4-cds-faculty-positions | target (bu-cds) | https://www.bu.edu/cds-faculty/culture-community/join-us/faculty-positions/ | 200 | 0 |
