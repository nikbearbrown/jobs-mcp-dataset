# Batch 114: academic-unit `recruiting_routes` from parent site-wide navigation (Harvard SEAS departments, Harvard Chan School departments, Radcliffe Institute)

Base commit: `b3f29218a13f7f84a579d5d27f245e9af276d9c0` (HEAD of `dataset/2026-12-18-reviewed-batches-2`, equal to `main`; HEAD was unchanged during the run). Proposer run 2026-12-21; fetches 05:33:24 to 05:35:18 UTC.

## Summary

- **Targets:** 15 Harvard academic units from `114-parent-route-targets.json`. All 15 records have `recruiting_routes` `[]` and `value_status.recruiting_routes` `not_researched` at the base. `git diff b3f29218 -- dataset/records/organizations/academic-units/` is empty.
- **Proposed: 8 lines**, one route item each.
  - `shared_or_parent_route` / `parent`: 7. These are the seven SEAS departments: harvard-seas-applied-math, -applied-physics, -bioengineering, -cs, -ece, -ese and -msme. All 7 point to https://seas.harvard.edu/about-us/employment-jobs.
  - `official_careers_page` / `employer`: 1 (harvard-radcliffe, the own-footer case). It points to https://www.radcliffe.harvard.edu/radcliffe-careers.
  - `ats_provider` and `board_key` are null on all 8, because every route URL is on a school or unit host.
- **Held: 7.** These are the seven Harvard Chan School departments. The footer "Jobs" link now counts, but its target is the school's HR office page, which rule 2 excludes. See `held.json`.
- **Sources:**
  - 0 new (`new-sources.json` is `{}`).
  - 8 reused (`reused-sources.json`). Each cited page is the record's `website_url`, already registered. All 8 need the widened reuse line given below.
- **Checker:** `python3 scripts/check_proposals.py review/batches/2026-12-18/114-academic-unit-recruiting-routes-parent-navigation/proposals.jsonl` printed "8 candidate lines pass format checks. Sources and claims remain unverified."
- **Refusals:** none. No host returned a 403, 429, challenge, CAPTCHA or login wall, and no host was stopped.
- **Needs browser rendering:** none. Every page read was full server-rendered HTML.
- **No vacancy details.** No file in this batch records a job title, count or vacancy detail. Scopes say only what kind of page each route is.

## Method

- **Reading.**
  - I read the brief, and batch 111's proposals, sources, held items, notes, review notes and verdicts.
  - I read batch 108's notes and held items for these units, and batch 97's accepted harvard-seas line.
  - I read the `recruiting_routes` item for `academic_unit` in `dataset/record.schema.json`, and `scripts/check_proposals.py`.
  - I read the parent records' routes: harvard-seas and harvard-university.
  - I did not open any other `prop-*` or `reviewer-*` folder.
- **Fetching.**
  - Each request was a `curl -L` GET, with at most 10 redirects and a 30 s timeout.
  - Headers were a generic desktop Chrome User-Agent, Accept and Accept-Language only. No contact details were sent.
  - Requests went one at a time, with a 1.5 s pause before each.
  - The fetch wrapper refused the brief's excluded hosts, and would have stopped a host after a 403, a 429 or a challenge page. None occurred.
  - 18 requests in all.
  - Hosts contacted: seas.harvard.edu, hsph.harvard.edu and www.radcliffe.harvard.edu.
  - Not contacted: hr.harvard.edu (excluded), careers.harvard.edu, academicpositions.harvard.edu, sjobs.brassring.com and every other host.
  - No browser, no login, no form, no terms accepted.
- **Shared targets were fetched once each.** These are the SEAS Employment & Jobs page (7 units) and the Harvard Chan HR page (7 units). Every locator or held reason that uses one cites that single fetch.
- **Parsing.**
  - Pages are saved under `prop-114/pages/` and logged in `prop-114/fetchlog.tsv`.
  - They were parsed with `python3 -I`, using a standard-library HTMLParser script kept in a separate `scripts/` folder.
  - For every anchor the script records its text, its resolved href and its landmark chain (header / nav / main / aside / footer / section, with ids, classes, roles and aria-labels).
  - Menu headings and toggles were read from the raw markup.
  - To show that a block is shared chrome, its markup was hashed on every page read:
    - the SEAS Shortcuts block (`nav#block-shortcuts`) is identical, after whitespace normalisation, on all 8 SEAS pages read (`de87018c2b3d`);
    - the Harvard Chan footer menu (`ul#menu-footer-primary`) is identical on all 7 department pages (`17483d4d3939`). On the HR page it has the same labels and hrefs; the only difference is that "Jobs" is marked as the current page there (`current-menu-item`, `aria-current="page"`).
- **Depth.** For each unit I read only its `website_url` page plus the one candidate target. Batch 108 already read the units' People, Faculty & Research, Staff, Training and Fellowships subpages, and its held reasons list them. Re-reading the `website_url` was enough to find and cite the chrome link.

## Rules applied (brief of 2026-12-21)

- **The link.**
  - The link must be on the unit's own page, with text that says jobs, careers, employment, positions, openings, faculty or staff searches, or "work at".
  - A link in a parent's site-wide chrome (header, menu, shortcuts block or footer) now counts, as a parent route.
  - A link in the unit's own site footer to the unit's own careers page also counts, as `official_careers_page` / `employer` (Radcliffe only in this batch).
- **The target.**
  - The target must answer HTTP 200 and be a standing recruiting page: its title or H1 says careers, jobs or employment, or it is the parent's careers landing page.
  - HR office pages, student-facing pages, fellowship or training programmes, single dated searches and pages behind a login do not count.
- **Classification.**
  - A parent page reached from parent chrome is `shared_or_parent_route` / `parent`.
  - `ats_provider` is set only when the route URL is on an applicant-tracking host.
  - Any difference from the parent record's route is reported in `ambiguity`.
- **Scope text** says only the kind of page, whose it is and what it covers, and ends "Current vacancies not verified."

## Per-line link position (proposals)

| Record | Linking page (source) | Fetched UTC | sha256 (16) | Link text | Position | Route URL | Target check | Source ID |
|---|---|---|---|---|---|---|---|---|
| harvard-seas-applied-math | https://seas.harvard.edu/applied-mathematics | 05:33:24 | `3587b149144ec398` | "Employment & Jobs" | SEAS site-wide off-canvas menu (opened by the header "Menu" toggle): `div#inner-wrap > aside#left-off-canvas-menu > div#off-canvas-menu__right > nav#block-shortcuts` (hidden heading "Shortcuts") `> ul.menu > li > a`. Raw href `//seas.harvard.edu/about-us/employment-jobs`. | https://seas.harvard.edu/about-us/employment-jobs | see SEAS target below | org-page-harvard-seas-applied-math-home (reused) |
| harvard-seas-applied-physics | https://seas.harvard.edu/applied-physics | 05:33:46 | `b87abf023b84ca3e` | same | same | same | same | org-page-harvard-seas-applied-physics-home (reused) |
| harvard-seas-bioengineering | https://seas.harvard.edu/bioengineering | 05:33:48 | `302b079a622e507c` | same | same | same | same | org-page-harvard-seas-bioengineering-home (reused) |
| harvard-seas-cs | https://seas.harvard.edu/computer-science | 05:33:50 | `0f59068c14ccd839` | same | same | same | same | org-page-harvard-seas-cs-home (reused) |
| harvard-seas-ece | https://seas.harvard.edu/electrical-computer-engineering | 05:33:51 | `4c3ef542af1c9b96` | same | same | same | same | org-page-harvard-seas-ece-home (reused) |
| harvard-seas-ese | https://seas.harvard.edu/environmental-science-engineering | 05:33:53 | `fb16edaa26e6fbdd` | same | same | same | same | org-page-harvard-seas-ese-home (reused) |
| harvard-seas-msme | https://seas.harvard.edu/materials-science-mechanical-engineering | 05:33:55 | `ae01cd5dcc9e9b68` | same | same | same | same | org-page-harvard-seas-msme-home (reused) |
| harvard-radcliffe | https://www.radcliffe.harvard.edu/ | 05:35:08 | `495d22c5f57ddb70` | "Careers" | Radcliffe's own site footer: `div#a17 > footer.g-footer > div.g-footer__middle > div.g-row > div.g-footer__col > ul.g-footer__nav > li > a` (list: Give Now, Contact, Visit, Careers, Housing, then site-map, accessibility, copyright and policy links). This is the only link to the page in the homepage HTML. | https://www.radcliffe.harvard.edu/radcliffe-careers | HTTP 200 at 05:35:18, no redirect, `b4ccc1f5bd4de8b5`, title 'Radcliffe Careers \| Radcliffe Institute for Advanced Study at Harvard University', H1 'Radcliffe Careers' | org-page-harvard-radcliffe-home (reused) |

**SEAS target.** https://seas.harvard.edu/about-us/employment-jobs was fetched once, at 05:33:56 UTC: HTTP 200, no redirect, `572ccfd2b8c6d1ae`.
- **Title:** 'Employment & Jobs \| Harvard John A. Paulson School of Engineering and Applied Sciences Employment & Jobs \| Harvard SEAS'. The site repeats the words inside its own `<title>`.
- **H1:** 'Employment & Jobs'. The canonical URL is the same page.
- **Body:**
  - an H2 "Positions at SEAS", with one link to the university's academic positions site (academicpositions.harvard.edu) and one to its staff job site (sjobs.brassring.com), plus an equal-opportunity statement;
  - an H2 "Student Recruitment", which tells companies to work with the college career office.
- **Kind of page:** a standing school recruiting landing page, not an HR office page.

## Reused sources: current and widened reuse lines

All eight cited pages are the records' `website_url` pages. They are already in `dataset/sources.json`, with the same URL after normalising. No current reuse line covers a navigation link, so each needs widening to accept its line. Every existing exclusion is kept.

No pending batch under `review/batches/2026-12-18/` lists these IDs in a `reused-sources.json` or `new-sources.json`. Batches 84, 89 and 94 mention them, but those batches registered or widened them earlier, and their reuse text is already in `dataset/sources.json`.

| Source ID(s) | Current reuse (exact, at base) | Widened reuse |
|---|---|---|
| org-page-harvard-seas-applied-math-home, org-page-harvard-seas-applied-physics-home, org-page-harvard-seas-bioengineering-home, org-page-harvard-seas-cs-home, org-page-harvard-seas-ece-home, org-page-harvard-seas-ese-home, org-page-harvard-seas-msme-home (all seven have the same text) | Name, link and a short paraphrased self-description (homepage paragraph named in the locator) only; no other page text. | Name, link, a short paraphrased self-description (homepage paragraph named in the locator), and a public navigation link to a recruiting page named in the locator only; no other page text. |
| org-page-harvard-radcliffe-home | Name, link, the unit's city and state, and a short paraphrased self-description (page meta description) only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |

## Points for the reviewer (look here first)

1. **The seven SEAS lines rest only on the owner's 2026-12-21 decision about parent chrome.**
   - The link sits in the SEAS off-canvas Shortcuts menu, which is shared across seas.harvard.edu. Its markup is identical on every SEAS page read.
   - The departments' own local navigation (`div#block-seasgroupmenu` in `main`), page bodies and the SEAS footer have no jobs, careers, employment or positions link.
   - Computer Science's local-nav "Careers" link goes to https://seas.harvard.edu/computer-science/undergraduate-program/careers. That is a student page, so it is not used.
   - The off-canvas "Information For" menu link "Industry Partners & Recruiters" goes to the SEAS industry-research office. It is for companies, not job seekers, so it is not used.
   - The route URL equals the `official_careers_page` route already on the harvard-seas record (accepted in batch 97). There is no difference to report.
2. **The SEAS target is a positions landing page, not an HR office page.**
   - Its title and H1 say "Employment & Jobs".
   - Its body is only a "Positions at SEAS" section linking to the university's academic and staff job sites, plus a note for companies recruiting students.
   - It has no HR mission, team, benefits or hiring-manager guidance.
   - The two onward sites were not fetched. `ats_provider` stays null because the route URL is on seas.harvard.edu.
3. **harvard-radcliffe (own-footer case).**
   - The footer is Radcliffe's own site footer (`footer.g-footer` on www.radcliffe.harvard.edu), not Harvard-wide chrome.
   - The target's title and H1 name the unit, so the line is `official_careers_page` / `employer`.
   - The page lists no positions. Its buttons send applicants to the Harvard Careers website (careers.harvard.edu, not fetched) and tell them how to search there for the Institute's roles.
   - It also has a short section on a research programme for Harvard College students. The scope does not claim it.
   - The header "Opportunities" menu has only For Students, For Researchers and For Educators.
4. **Why the seven Harvard Chan departments are held.**
   - The footer "Jobs" link (`footer#footer.site__footer > ul#menu-footer-primary`) now counts by position.
   - Its target, https://hsph.harvard.edu/office/human-resources/ (05:34:32 UTC, `f2fc5e40790fd447`), has title 'Human Resources \| Harvard T.H. Chan School of Public Health' and H1 'Human Resources'.
   - The page is the school's HR office page:
     - an office mission statement and an office contact block;
     - a statement on service to employees;
     - a subpages menu: About Us, Apply for Jobs, Benefits and Perks, Employment Verification.
   - Its "Apply for Jobs" button under the H1 goes to hr.harvard.edu, an excluded host.
   - On the HR page itself, the footer marks "Jobs" as the current page. The school plainly sends job seekers here, but the page is still an HR office page.
   - The brief names this kind of page as one that stays held, on the same ground as the northeastern-bouve rejection in batch 111.
   - **Lead for a later pass:** the HR subpage https://hsph.harvard.edu/office/human-resources/applying-for-jobs/, labelled "Apply for Jobs" in the HR subpages menu. It was not fetched, because it is not linked from any unit page and rule 1 needs the link on the unit's page. It could serve only if a second hop through the parent's HR page is accepted.
5. **harvard-hsph-iid.** "Postdoctoral Training" in the department's own subpages menu fails rule 1's wording test: the link text does not say jobs, careers, employment, positions or openings. Batch 108 read the page (H1 'Postdoctoral Training'). It was not re-read here.
6. **Hashes differ from earlier fetches of the same URLs.** The SEAS target was `42c7109b57c0ec0e` in batch 97's review, and the Radcliffe careers page was `c65fb4e11d65c51e` in batch 108. The pages have changed or carry per-request markup. I did not diff them; the titles, H1s and links I rely on are as described.

## Hold counts by reason

| Reason | Count | Records |
|---|---|---|
| Parent (Harvard Chan School) site-wide footer link "Jobs" whose target is the school's HR office page, not a recruiting page (rule 2) | 7 | harvard-hsph-environmental-health, harvard-hsph-epidemiology, harvard-hsph-hpm, harvard-hsph-iid, harvard-hsph-molecular-metabolism, harvard-hsph-nutrition, harvard-hsph-sbs |

Every held reason names the department page read (URL, UTC time, sha256 prefix) and the single fetch of the HR target. It names the department's own programme links and why each does not qualify: fellowship, training-grant or residency programmes, or link text that fails rule 1. It also names the school-header student links.

Every target is either proposed (8) or held (7).

## Fetch log (2026-12-21, UTC)

All 18 requests answered HTTP 200 with no redirect. There were no 403s, 429s, challenge pages, timeouts or TLS errors.

| Fetched (UTC) | Key | URL | HTTP | Redirects | sha256 (16) |
|---|---|---|---|---|---|
| 05:33:24 | seas-applied-math | https://seas.harvard.edu/applied-mathematics | 200 | 0 | `3587b149144ec398` |
| 05:33:46 | seas-applied-physics | https://seas.harvard.edu/applied-physics | 200 | 0 | `b87abf023b84ca3e` |
| 05:33:48 | seas-bioengineering | https://seas.harvard.edu/bioengineering | 200 | 0 | `302b079a622e507c` |
| 05:33:50 | seas-cs | https://seas.harvard.edu/computer-science | 200 | 0 | `0f59068c14ccd839` |
| 05:33:51 | seas-ece | https://seas.harvard.edu/electrical-computer-engineering | 200 | 0 | `4c3ef542af1c9b96` |
| 05:33:53 | seas-ese | https://seas.harvard.edu/environmental-science-engineering | 200 | 0 | `fb16edaa26e6fbdd` |
| 05:33:55 | seas-msme | https://seas.harvard.edu/materials-science-mechanical-engineering | 200 | 0 | `ae01cd5dcc9e9b68` |
| 05:33:56 | t-seas-employment | https://seas.harvard.edu/about-us/employment-jobs | 200 | 0 | `572ccfd2b8c6d1ae` |
| 05:34:21 | hsph-eh | https://hsph.harvard.edu/department/environmental-health/ | 200 | 0 | `6229f62d8bf6150d` |
| 05:34:32 | t-hsph-hr | https://hsph.harvard.edu/office/human-resources/ | 200 | 0 | `f2fc5e40790fd447` |
| 05:34:47 | hsph-epi | https://hsph.harvard.edu/department/epidemiology/ | 200 | 0 | `2f3fbeed059794cb` |
| 05:34:48 | hsph-hpm | https://hsph.harvard.edu/department/health-policy-management/ | 200 | 0 | `1c13b39e23a5f185` |
| 05:34:50 | hsph-iid | https://hsph.harvard.edu/department/immunology-infectious-diseases/ | 200 | 0 | `f7b93d86ef23e86b` |
| 05:34:52 | hsph-mm | https://hsph.harvard.edu/department/molecular-metabolism/ | 200 | 0 | `a9de0101236a5c49` |
| 05:34:54 | hsph-nutrition | https://hsph.harvard.edu/department/nutrition/ | 200 | 0 | `69d8eeff2e73dd03` |
| 05:34:55 | hsph-sbs | https://hsph.harvard.edu/department/social-behavioral-sciences/ | 200 | 0 | `871c2967fe1e70e1` |
| 05:35:08 | radcliffe-home | https://www.radcliffe.harvard.edu/ | 200 | 0 | `495d22c5f57ddb70` |
| 05:35:18 | t-radcliffe-careers | https://www.radcliffe.harvard.edu/radcliffe-careers | 200 | 0 | `b4ccc1f5bd4de8b5` |

Requests per unit:
- **SEAS departments:** 1 each, plus the shared SEAS target fetched once for all seven.
- **Harvard Chan departments:** 1 each, plus the shared HR target fetched once for all seven.
- **Radcliffe:** 2.
- No unit exceeded the 4-request cap.

## Rights and privacy

- Page copies are kept only in the session scratch folder; this folder records only sha256 prefixes.
- The reuse basis ("public navigation link to a recruiting page named in the locator only") fits what is taken.
- No person's names, rooms, phone numbers or emails appear in locators, reasons or these notes. The HR page's contact block was not copied.
