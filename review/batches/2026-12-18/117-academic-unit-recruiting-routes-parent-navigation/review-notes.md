# Review of batch 117: academic-unit `recruiting_routes` from parent site-wide navigation (Brandeis, Tufts)

Independent reviewer, run 2026-12-21 (fetches 05:43:47 to 05:46:04 UTC). Base commit `b3f29218a13f7f84a579d5d27f245e9af276d9c0`.

## Summary

- **8 proposal lines, 8 accepted.** No rejections, no `needs_more_evidence`, no conflicts.
  - Six Brandeis departments (biochemistry, biology, chemistry, computer science, physics, psychology): Brandeis-wide header menu link "Employment" to https://www.brandeis.edu/human-resources/careers/index.html.
  - tufts-dental-bcts: School of Dental Medicine header/footer link "Careers" to https://dental.tufts.edu/about/careers.
  - tufts-vet-idgh: Cummings School main-navigation link "Working at Cummings School" to https://vet.tufts.edu/working-cummings-school.
  - All are `shared_or_parent_route` / `parent`, `ats_provider` null, `board_key` null. Fields, scopes and locators are right as proposed. No locator overrides and no route-item changes.
- **Sources.** No new sources. All 8 cited pages are registered sources; each needs its reuse line widened. The proposer's old and new texts are exact, and I give them below unchanged.
- **Held lines.** I spot-checked 4 of the 10 holds: umass-boston-biochemistry, umass-boston-physics, umass-boston-mccormack and tufts-medicine. All 4 holds are right.
- **No vacancy details.** I found no job titles, counts, vacancy details or personal data in any batch file. My verdicts and these notes describe target pages only by title, H1 and the kinds of sections they have.

## Method

- **Reading.**
  - I read the reviewer brief and the proposer brief ("What is new", "Acceptance rules", "Fetching").
  - I read batch 111's `review-notes.md` and `verdicts.jsonl` for the recruiting-target standard (the `northeastern-bouve` rejection: an HR office page with a button onward to openings is not a recruiting page).
  - I read this batch's proposals.jsonl, new-sources.json, reused-sources.json, held.json and notes.md, and the targets list `117-parent-route-targets.json` (for the parent record ids only).
  - I did not open any `prop-*` folder or any other reviewer's folder.
- **Records.**
  - For all 8 lines I checked at base `b3f29218` that the record path exists, `organization_id` equals `record_id`, `recruiting_routes` is `[]` and `value_status.recruiting_routes` is `not_researched`.
  - Parent routes at base:
    - brandeis-university has `official_careers_page` https://www.brandeis.edu/human-resources/careers/index.html (verified).
    - tufts-dental has `shared_or_parent_route` https://dental.tufts.edu/about/careers (not_checked).
    - tufts-vet has `shared_or_parent_route` https://vet.tufts.edu/working-cummings-school/faculty-positions (not_checked).
    - umass-boston has https://hr.umb.edu/job-seekers/ and a PageUp board.
  - Both Tufts departments have `host_organization_id` tufts-university; their school records (tufts-dental, tufts-vet) are the immediate parents whose chrome carries the links.
  - **HEAD moved during my run.** Batches 114, 115 and 116 were merged on `dataset/2026-12-18-reviewed-batches-2`, and HEAD is now `9e7a4e0a`. `git diff b3f29218 HEAD` touches none of this batch's 18 records. The 8 source entries are identical at HEAD, so the base checks still hold.
- **Sources.**
  - I compared the 8 cited URLs with base `dataset/sources.json` (1,708 entries), normalising scheme, `www.` and trailing slash. Each is registered under the id in reused-sources.json, with exactly the URL cited.
  - No new ids are proposed. None of the 8 ids appears in batches 114 to 116. Batches 84, 89, 89b and 94 used them earlier, and their texts are already in the base.
  - The widened lines follow the house wording already in the base (for example `org-page-brandeis-mathematics-undergraduate` and `org-home-bc-carroll`).
- **Fetching.**
  - I sent 17 GET requests with `curl -L` (max 10 redirects, 30 s timeout), one at a time, with a 1.5 s pause before each.
  - Each request carried a generic desktop Chrome User-Agent and only Accept and Accept-Language headers. No contact details were sent.
  - A wrapper refused sec.gov, jobs.tufts.edu and every host the brief excludes. It would have stopped a host on its first 403 or 429. None occurred, and no page was a challenge, CAPTCHA or login wall.
  - Hosts contacted: www.brandeis.edu, dental.tufts.edu, vet.tufts.edu, www.umb.edu, hr.umb.edu, medicine.tufts.edu.
  - Not contacted: jobs.tufts.edu (held line, as instructed), apply.interfolio.com, careers-tuftscareers.icims.com, employmentopportunities.umb.edu, hr.umb.edu/job-seekers/ and every excluded host.
  - I used no browser, did not log in, and submitted or accepted nothing.
- **Parsing.**
  - Pages are saved in `<scratch>/reviewer-117/pages/`. They were parsed with `python3 -I`, using standard-library HTMLParser scripts kept in `.../reviewer-117/scripts/`.
  - For each anchor the scripts read the text, the resolved href and the full ancestor chain (tag, id, classes, role, aria-label).
  - Menu group labels were read from the enclosing markup.
  - For Brandeis I also extracted the whole `div.menu.menu--large` block from each of the seven Brandeis pages and hashed it.

## Fetch log (2026-12-21, UTC)

Keys: `t-*` are route targets, and `h-*` are held spot-checks.

| Fetched (UTC) | Key | URL | HTTP | Redirects | sha256 (16) | Same as proposer |
|---|---|---|---|---|---|---|
| 05:43:47 | br-biology | https://www.brandeis.edu/biology/index.html | 200 | 0 | `57490d16ed0314e8` | yes |
| 05:43:49 | br-biochemistry | https://www.brandeis.edu/biochemistry/prospective-majors/bs-biochem.html | 200 | 0 | `6d4e817ff03ad2bb` | yes |
| 05:43:51 | br-chemistry | https://www.brandeis.edu/chemistry/index.html | 200 | 0 | `c5183f493b3fd7f1` | yes |
| 05:43:53 | br-computer-science | https://www.brandeis.edu/computer-science/index.html | 200 | 0 | `15a583df21f4239e` | yes |
| 05:43:55 | br-physics | https://www.brandeis.edu/physics/index.html | 200 | 0 | `08891a003eb53758` | yes |
| 05:43:56 | br-psychology | https://www.brandeis.edu/psychology/index.html | 200 | 0 | `67a6c2c510800788` | yes |
| 05:43:58 | t-brandeis-careers | https://www.brandeis.edu/human-resources/careers/index.html | 200 | 0 | `aaf3bcea4ded779c` | yes |
| 05:44:05 | tufts-dental-bcts | https://dental.tufts.edu/academics-admissions/departments/department-basic-clinical-translational-sciences | 200 | 1 (to /academics/departments/basic-clinical-translational-sciences) | `bed8ef7c69d0d1c6` | yes |
| 05:44:07 | t-tufts-dental-careers | https://dental.tufts.edu/about/careers | 200 | 0 | `0b61710535bd9a53` | yes |
| 05:44:09 | tufts-vet-idgh | https://vet.tufts.edu/infectious-disease-global-health | 200 | 0 | `52eafc577d70aaa2` | yes |
| 05:44:10 | t-tufts-vet-working | https://vet.tufts.edu/working-cummings-school | 200 | 0 | `a62beb719e568e29` | yes |
| 05:44:17 | h-umb-biochemistry | https://www.umb.edu/science-mathematics/academic-departments/biochemistry/ | 200 | 0 | `238cecd404866e28` | yes |
| 05:44:18 | h-umb-physics | https://www.umb.edu/science-mathematics/academic-departments/physics/ | 200 | 0 | `9d3182c736a58d37` | yes |
| 05:44:20 | h-umb-mccormack | https://www.umb.edu/mccormack/ | 200 | 0 | `b05f1a037da2b846` | yes |
| 05:44:22 | t-umb-hr | https://hr.umb.edu/ | 200 | 0 | `54948533f0b62a22` | yes |
| 05:44:24 | h-tufts-med-staff | https://medicine.tufts.edu/information/staff | 200 | 0 | `6338498b0839c362` | yes |
| 05:46:04 | h-umb-physics-careeropps | https://www.umb.edu/science-mathematics/academic-departments/physics/career-opportunities/ | 200 | 0 | `a3de75aa1193f124` | not fetched by proposer |

Every page the proposer cites has the same hash in my fetch.

## Tally

| Verdict | Lines |
|---|---|
| accepted | 8 (brandeis-biochemistry, brandeis-biology, brandeis-chemistry, brandeis-computer-science, brandeis-physics, brandeis-psychology, tufts-dental-bcts, tufts-vet-idgh) |
| rejected | 0 |
| needs_more_evidence | 0 |
| conflict | 0 |

By route type: 8 of 8 `shared_or_parent_route` / `parent` lines are accepted. There are no `official_careers_page` lines.

## Per-line findings

### Six Brandeis departments: accepted

- **Link: present on each unit page and qualifies.**
  - Each of the six `website_url` pages has exactly one anchor to the careers page, with the text "Employment". The biochemistry record's `website_url` is its BS in Biochemistry page, and that is the page cited.
  - Its chain is `div#header-trap.header-container > div.menu-container > div.menu.menu--large[role=navigation][aria-label="global"] > ul.menu__list[aria-label="Popular Resources navigation"] > li.menu__item` (label span "Popular Resources") `> ul.menu__list.menu__list--sub > li.menu__item.menu__item--sub > a.menu__link.menu__link--sub`, exactly as the locators give it.
  - The `menu--large` block is byte-identical on all six department pages and on the target page (24,479 bytes, sha256 `2ebc55b2da727d72`). So it is Brandeis-wide chrome, not the department's own `menu--small`, and each locator says so truthfully.
  - "Employment" is one of rule 1's words.
- **The department menus have no qualifying link of their own.**
  - Biology: "Undergraduate Research", "Finding Research Opportunities" (student-facing).
  - Chemistry: "Graduate Students, Postdoctoral Fellows & Research Staff" (a people list).
  - Computer science: "Career Guide" (menu and body) and "Are you a career changer?" (a master's programme page).
  - Physics: "Undergraduate Research" / "Undergraduate Research Jobs" and "Careers in Physics and Beyond" (undergraduate).
  - Psychology: "Career and Education Opportunities" and "Dissertations and Job Placements" (student and doctoral-outcome pages), and "Post Docs and Research Scientists" (under People, path `/psychology/people/`, a people list whose words do not say positions). The proposer's psychology ambiguity omits that last item. It needs no change.
  - None of these changes the line.
- **Target: qualifies.**
  - https://www.brandeis.edu/human-resources/careers/index.html answered HTTP 200 with no redirect. Title "Careers at Brandeis | Office of Human Resources | Brandeis University".
  - The H1 "Office of Human Resources" is the section-title slot (`div.title__text > h1 > a`, linking the HR homepage). The same template slot carries "Department of …" on the unit pages.
  - The first heading in the page content (`div#skip-content.main`) is H2 "Careers at Brandeis". The content is only:
    - "Search Open Positions": links to the Faculty Positions, Staff Positions and Executive Positions pages, plus a student employment page of another office;
    - equal-opportunity and accommodation statements.
  - The remaining links are the HR section sidebar.
  - This is the university's careers landing page that sends applicants to its openings (rule 2's last clause). It is not an office page of the Bouvé kind (mission, team, guidance for hiring managers). It is also the verified `official_careers_page` on brandeis-university.
- **Fields and scope: right.**
  - `ats_provider` is null (brandeis.edu is not an ATS host) and `board_key` is null.
  - The scope "Parent university's careers page (leads to its faculty, staff and executive positions pages), linked from the university's site-wide header menu shown on the unit's pages; covers the whole university, not this unit only. Current vacancies not verified." describes only the page's kind, owner and coverage.
- **Locator.** It lets a third person find the link and names no person, room, phone or email. I keep it.

### tufts-dental-bcts: accepted

- **Link: on the unit page and qualifies.**
  - The record URL redirects once to https://dental.tufts.edu/academics/departments/basic-clinical-translational-sciences.
  - That page has the anchor "Careers" (href `/about/careers`) in `header[role=banner] > div.region.region-header > nav#block-tufts-school-main-menu > … > ul.menu.menu-level-0 > li.menu-item--expanded`, under top item "About", in `ul.menu.menu-level-1`.
  - The same link is in the footer "Quick Links" menu (`nav#block-tufts-school-footergetintouch`) and in `div#off-canvas`.
  - The same header, footer and off-canvas links appear on the target page. They are School of Dental Medicine site-wide chrome, as the locator says.
  - The only other career-worded link is "Career Services", which is for students.
- **Target: qualifies.**
  - https://dental.tufts.edu/about/careers answered HTTP 200 with no redirect. Title "Careers | Tufts University School of Dental Medicine", H1 "Careers".
  - It is a standing school careers page:
    - a recruiting introduction;
    - a "Faculty Positions" section linking individual postings on apply.interfolio.com;
    - a "Staff Employment Opportunities" section whose "View Jobs" button runs a keyword search on jobs.tufts.edu.
  - I did not follow those onward links.
- **Fields: right.**
  - `shared_or_parent_route` / `parent` is right: the school is the department's parent.
  - `ats_provider` is null, because the route URL is on dental.tufts.edu.
  - The ambiguity correctly says the route equals the tufts-dental record's not_checked route.
  - The scope is accurate.
- **Locator.** I keep it.

### tufts-vet-idgh: accepted

- **Link: on the unit page and qualifies.**
  - The anchor is "Working at Cummings School", href `/working-cummings-school`.
  - Its chain is `div#header__menus > div#primary-menu > nav[role=navigation][aria-label="Main Navigation"] > ul.primary-menu__items[role=menubar] > li.primary-menu__item--with-megamenu`, under top item "About", then `div.megamenu`, column 1, group "Cummings School", `li.megamenu__group-item[role=menuitem] > a.item`.
  - The same link is in the target page's Main Navigation. The department page has a breadcrumb but no menu of its own.
  - "Working at" is one of rule 1's words.
  - The school footer's "Careers" goes to a Grafton-filtered search on jobs.tufts.edu. It was rightly not used: it is a filtered search, and the host is not checkable today.
- **Target: qualifies.**
  - https://vet.tufts.edu/working-cummings-school answered HTTP 200 with no redirect. Title "Working at Cummings School | Cummings School of Veterinary Medicine", H1 "Working at Cummings School".
  - It is an applicant-facing landing page:
    - a welcome statement to prospective faculty and staff;
    - cards to `/working-cummings-school/staff-positions` and `/working-cummings-school/faculty-positions`;
    - benefits, "Who We Are" and local-area sections;
    - an HR contact block.
  - It is titled as a recruiting page, not as an office, so it passes rule 2.
- **Fields: right.**
  - `ats_provider` is null.
  - The ambiguity rightly says the tufts-vet record lists the faculty-only sub-page instead.
  - The scope is accurate.
- **Locator.** I keep it.

## Held spot-checks (4 of 10)

| Held line | Proposer's reason (short) | Reviewer read (2026-12-21) | Hold right? |
|---|---|---|---|
| umass-boston-biochemistry | UMass Boston site-wide footer "Employment" → https://hr.umb.edu/, an HR office homepage | On https://www.umb.edu/science-mathematics/academic-departments/biochemistry/ (same hash as proposer), two links go to hr.umb.edu. One is "Employment" in the site-wide footer (`footer.footer > … > div#nav-footer.footer__additional.cluster > ul.footer__menu > li > a`). The other is "Human Resources" in the header About subnav. There is no other career-worded link. https://hr.umb.edu/ (same hash) has title "Human Resources - UMass Boston" and H1 "UMass Boston" (site name). Its main content is a "Welcome" mission statement, an "In This Section" audience menu (Job Seekers, Employees, Supervisors), cards (Employment Opportunities, Benefits at a Glance, New Employees, Employee Assistance Program, Holidays, Collective Bargaining Agreements), Training & Development, Wellness, Resources and an HR contact block. | Yes. The link position now counts, but the target is an HR office homepage that only forwards job seekers to its Job Seekers page. That is the Bouvé ground (rule 2, first exclusion). |
| umass-boston-physics | Same footer/HR ground; the department's own "Career Opportunities" is student career advising | Same footer "Employment" and header "Human Resources" links on the physics page (same hash). The department's own sidebar item "Career Opportunities" goes to https://www.umb.edu/science-mathematics/academic-departments/physics/career-opportunities/ (I fetched it; title "Career Opportunities - UMass Boston"). Its content is a "Careers" section that points students to the university's academic and career advising centre and describes careers open to physics graduates, then resources and example career paths for physicists. It is student-facing, not a positions page. | Yes. The link text qualifies, but the target fails rule 2 as a student-facing page, and the footer link fails on the HR-homepage ground. |
| umass-boston-mccormack | Same footer/HR ground | On https://www.umb.edu/mccormack/ (same hash), the only career-worded links are the same footer "Employment" and header "Human Resources" to https://hr.umb.edu/. The school's own sidebar has no positions item. | Yes |
| tufts-medicine | Staff page body link "Careers at Tufts" → https://jobs.tufts.edu/, which timed out | On https://medicine.tufts.edu/information/staff (same hash), the link "Careers at Tufts" (href https://jobs.tufts.edu/) is in the page body (`main … > div#paragraph-30966.text > div.text__body > p > a`), under the text "Working at Tufts School of Medicine". The page's other employee links go to access.tufts.edu resources for current staff. The megamenu "… Career Pathways & Outcomes" items are programme pages. I did not contact jobs.tufts.edu, as instructed. | Yes. The link qualifies, but its target cannot be checked. The lead in the hold reason stands for when the host answers. |

Result: 4 of 4 holds are right. The other five UMass Boston holds rest on the same footer link and the same HR homepage target (one shared fetch), so the same finding applies to them.

## Other observations (no action in this batch)

- `org-page-brandeis-computer-science-home` is titled "Department of Computer Science (Brandeis University): unit web page", while the page calls itself the "Michtom School of Computer Science". This title predates this batch and is outside this review.

## Rights and privacy

- All pages are third-party university sites with no stated open licence. Copies are kept only in my session scratch folder, and only sha256 prefixes are recorded here.
- The reuse basis ("public navigation link to a recruiting page named in the locator only") fits what is taken.
- No person's names, rooms, phone numbers, emails, job titles, counts or other vacancy details are recorded in the verdicts or these notes.

## Locator overrides

All 8 accepted lines keep the proposer's locator.

```json
{}
```

## Source corrections

The batch has no new sources.

```json
{}
```

## Reused-source reuse replacements

All 8 cited pages are registered sources. The current texts below match base `dataset/sources.json` exactly, and they are unchanged at the moved HEAD. Each widened text keeps every existing item and exclusion and adds only "a public navigation link to a recruiting page named in the locator". This is the same as the proposer's table in notes.md.

```json
{
 "org-page-brandeis-biochemistry-bs-biochem": {
  "old": "Name, link, and the unit's city and state only; no street address, room, other page text or contact details.",
  "new": "Name, link, the unit's city and state, and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details."
 },
 "org-page-brandeis-biology-home": {
  "old": "Name, link, and the unit's city and state only; no street address, room, other page text or contact details.",
  "new": "Name, link, the unit's city and state, and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details."
 },
 "org-page-brandeis-chemistry-home": {
  "old": "Name, link, the unit's city and state, and a short paraphrased self-description (homepage, second body paragraph, under \"A tradition of innovation and excellence\", beginning \"As a chemistry\") only; no street address, room, other page text or contact details.",
  "new": "Name, link, the unit's city and state, a short paraphrased self-description (homepage, second body paragraph, under \"A tradition of innovation and excellence\", beginning \"As a chemistry\"), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details."
 },
 "org-page-brandeis-computer-science-home": {
  "old": "Name, link, and the unit's city and state only; no street address, room, other page text or contact details.",
  "new": "Name, link, the unit's city and state, and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details."
 },
 "org-page-brandeis-physics-home": {
  "old": "Name, link, and the unit's city and state only; no street address, room, other page text or contact details.",
  "new": "Name, link, the unit's city and state, and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details."
 },
 "org-page-brandeis-psychology-home": {
  "old": "Name, link, the unit's city and state, and a short paraphrased self-description (page meta description) only; no street address, room, other page text or contact details.",
  "new": "Name, link, the unit's city and state, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details."
 },
 "org-home-tufts-dental-bcts": {
  "old": "Name, link and a short paraphrased self-description (page meta description) only; no other page text.",
  "new": "Name, link, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no other page text."
 },
 "org-home-tufts-vet-idgh": {
  "old": "Name, link and a short paraphrased self-description (page meta description) only; no other page text.",
  "new": "Name, link, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no other page text."
 }
}
```

## Extra-evidence corrections

```json
{}
```
