# Review notes: batch 113 (academic-unit recruiting routes, second pass)

Reviewer: independent reviewer agent (reviewer-113), 2026-12-20. Branch `dataset/2026-12-18-reviewed-batches-2`, HEAD `68d6de5b1c009d6dc1873dd16f93249957bdc006`, which equals the batch's base_commit. I wrote only `verdicts.jsonl` and this file in the repository. I changed no record, `dataset/sources.json`, script or git state.

## Summary

- **1 line: 1 accepted.** No line is rejected, needs more evidence or conflicts.
  - `dana-farber-data-science`: `official_careers_page` / `employer`, route https://ds.dfci.harvard.edu/careers/. The record's Dana-Farber page links the department's own website in its body. That website's own main navigation has "Careers", which leads to a standing careers page with sections by kind of role.
- **Sources.**
  - Add the 1 new source with a wording fix to its title: "own website homepage" becomes "department website homepage".
  - There are no reused sources, so nothing needs widening.
- **Held lines.** I spot-checked 8 of the 16 held lines (more than the 5 required). All 8 holds are right.
  - Each unit's only recruiting link sits in parent site-wide chrome, which is the same on every page of the parent's site:
    - the Brandeis global header menu
    - the Dana-Farber eyebrow header and footer
    - the UMass Boston header and footer
  - Each candidate unit page I opened is student-facing, a people directory, or a contact page.
  - One owner lead: brandeis-chemistry's Contact Us page gives standing instructions for postdoctoral applications, but it has no positions page and the current rules do not count it as a route.

## Method

- **Reading.**
  - I read the reviewer brief and the proposer brief ("Acceptance rules" and "Fetching").
  - I read batch 97's `review-notes.md` and the start of its `verdicts.jsonl`, for the standard and the house style.
  - I read this batch's proposals.jsonl, new-sources.json, reused-sources.json, held.json and notes.md.
  - I read the `recruiting_routes` item definition for `academic_unit` in dataset/record.schema.json.
  - I did not open any `prop-*` folder or any other reviewer's folder.
- **Record at the base.**
  - `dataset/records/organizations/academic-units/dana-farber-data-science/record.json`: `organization_id` is `dana-farber-data-science`, `recruiting_routes` is `[]` and `value_status.recruiting_routes` is `not_researched`.
  - Both match the line's `current_value` and `current_status`.
  - `git diff 68d6de5b -- <record dir>` is empty, and `git status` shows only this batch folder as untracked.
- **Route item.**
  - The keys are route_type, route_url, scope, ats_provider, board_key, link_ownership, verified_on, verification_status and geography_scope. There is no `evidence` or `review_status`; the applier adds those.
  - The enums and the https pattern fit the schema.
  - `python3 scripts/check_proposals.py` printed "1 candidate lines pass format checks."
- **Sources.**
  - I normalised scheme, `www.` and trailing slash before comparing.
  - Neither https://ds.dfci.harvard.edu/ nor https://ds.dfci.harvard.edu/careers/ is in dataset/sources.json, and the id `unit-page-dana-farber-data-science-site-home` is unused.
  - The only registry entry on that host is `unit-page-dana-farber-data-science-contact` (/about-us/contact/). Its title pattern ("Dana-Farber Cancer Institute Department of Data Science: …") is the one the new title follows.
  - Batch 105 names the homepage only inside locator text, not as a source. No other batch folder under 2026-12-18 proposes the id or the URL.
- **No vacancy or contact details.**
  - I grepped the batch files for posting titles, counts, "@" and phone patterns. Nothing turned up apart from the standard reuse and evidence wording.
  - Neither this file nor the verdict records any job title, count or posting detail. Target pages are described only by title, H1 and kind of section.
- **Fetching.**
  - I sent 15 requests with curl (`-L`, max 10 redirects, 30 s timeout), using a generic desktop Chrome User-Agent with only Accept and Accept-Language headers and no contact details in any header.
  - Requests went one at a time, at least 1.3 s apart.
  - All 15 answered HTTP 200, with no 403, 429, challenge page, CAPTCHA or login wall.
  - I contacted none of the excluded hosts, used no browser and submitted nothing.
  - I did not follow posting links on the careers page or any link to careers.dana-farber.org, hr.umb.edu or brandeis.edu/human-resources.
- **Parsing.**
  - Pages were saved in my scratch folder and parsed with `python3 -I` and standard-library HTMLParser scripts kept in a separate scripts folder.
  - For each anchor the scripts read text, resolved href and landmark chain (header, nav, main, aside, footer, menu containers, with ids, classes, roles and aria-labels), plus the page title and h1 to h3.
  - A text scan of visible text for recruiting phrases caught sentence links.

## Fetch log (2026-12-20, UTC)

Keys: `dfds-*` are linking pages for the proposal, `t-*` is the route target, and `h-*` are held spot-checks.

| Fetched (UTC) | Key | URL | HTTP | Redirects → final URL | sha256 (16) |
|---|---|---|---|---|---|
| 21:16:12 | dfds-dfpage | https://www.dana-farber.org/research/departments-centers/data-science | 200 | 0 | `cd7c6ecf28bbfc71` |
| 21:16:14 | dfds-site | http://ds.dfci.harvard.edu/ | 200 | 1 → https://ds.dfci.harvard.edu/ | `0e5e6eef2280a789` |
| 21:16:16 | t-dfds-careers | https://ds.dfci.harvard.edu/careers/ | 200 | 0 | `22b0fbce11e09f27` |
| 21:16:54 | h-dfcb | https://www.dana-farber.org/research/departments-centers/cancer-biology | 200 | 0 | `80f5ba0ae87d74c4` |
| 21:16:56 | h-bchem-index | https://www.brandeis.edu/chemistry/index.html | 200 | 0 | `c5183f493b3fd7f1` |
| 21:16:57 | h-bchem-contact | https://www.brandeis.edu/chemistry/contact-us.html | 200 | 0 | `a99cb698cd0ae4f0` |
| 21:16:59 | h-bphys-index | https://www.brandeis.edu/physics/index.html | 200 | 0 | `08891a003eb53758` |
| 21:17:00 | h-bphys-ugjobs | https://www.brandeis.edu/physics/undergraduate/research-jobs.html | 200 | 0 | `c6d630e3a6f1cb5f` |
| 21:17:02 | h-bpsyc-postdocs | https://www.brandeis.edu/psychology/people/postdocs-researchscientists.html | 200 | 0 | `bddeced8c1f9d449` |
| 21:17:03 | h-bcs-careerguide | https://www.brandeis.edu/computer-science/career-guide/index.html | 200 | 0 | `c401b43cf11dfc5a` |
| 21:17:33 | h-umbphys | https://www.umb.edu/science-mathematics/academic-departments/physics/ | 200 | 0 | `9d3182c736a58d37` |
| 21:17:35 | h-umbphys-careeropp | https://www.umb.edu/science-mathematics/academic-departments/physics/career-opportunities/ | 200 | 0 | `a3de75aa1193f124` |
| 21:17:36 | h-umbmcc | https://www.umb.edu/mccormack/ | 200 | 0 | `b05f1a037da2b846` |
| 21:17:38 | h-umbsfe-facstaff | https://www.umb.edu/environment/faculty-staff/ | 200 | 0 | `8e6f7c3a71d1fa04` |
| 21:18:26 | dfds-site-2 | https://ds.dfci.harvard.edu/ | 200 | 0 | `88b5e46e511c9682` |

Hosts: www.dana-farber.org (2), ds.dfci.harvard.edu (3), www.brandeis.edu (6), www.umb.edu (4).

**Hashes on ds.dfci.harvard.edu.** The hashes there differ from the proposer's (`d7c01742734e3aad` for the homepage, `5f0f99e4ae6eaba3` for the careers page).
- I fetched the homepage a second time (`dfds-site-2`) to test this, and the hash changed again.
- A diff shows per-request inline `<style id="pt-cv-inline-style-…">` ids and a per-request script path.
- The navigation and the "Careers" item are identical in both copies.

Every other page I fetched has the same sha256 prefix as the proposer's fetch log, except the UMB physics Career Opportunities page, which the proposer did not fetch in this pass.

## Per-line findings

### dana-farber-data-science: accepted

1. **Linking path.**
   - The record's website_url page (Dana-Farber site, title "Advancing Cancer Research through Data Science | Dana-Farber Cancer Institute") has one body link to the department's website, inside `main#main-content > article[role=article]`.
   - The link text is "Visit our website to learn more about our team, research, events and careers.", href http://ds.dfci.harvard.edu/.
   - That URL redirects once to https://ds.dfci.harvard.edu/ (document title "Dana Farber Data Science | Powering Cancer Research").
2. **Link position.**
   - The item is in `header#header[role=banner] > nav.main_menu[role=navigation] > div.avia-menu > ul#avia-menu[role=menu] > li#menu-item-50`. It is a top-level menu item, text "Careers", href https://ds.dfci.harvard.edu/careers/.
   - The same item is in the same place on the careers page.
   - This is the department website's own main navigation; the host serves only this department. It is not Dana-Farber site-wide chrome.
   - The Dana-Farber parent chrome "Careers" links (to https://careers.dana-farber.org/) sit in the eyebrow header `nav[aria-label=eyebrow]` and the footer of www.dana-farber.org. The proposal does not use them.
3. **Target.**
   - https://ds.dfci.harvard.edu/careers/ answers HTTP 200 with no redirect, title "Dana Farber Data Science | Careers", H1 "Careers".
   - The H2 sections are Faculty, Research Staff, Biostatistics & Computational Biology Collaborative Team, Postdoctoral Fellows and Administration. An in-page jump list links to each section.
   - It is a standing page for the department's faculty, staff and postdoctoral positions. It is not student-facing, not one dated search or single posting, and not behind a login.
   - The Postdoctoral Fellows section describes a departmental postdoctoral research programme (joining research groups, working as a data scientist with investigators). That is a research position, not a study-admissions programme.
4. **No second parent item.**
   - The page's intro links "career at Dana-Farber Cancer Institute" to careers.dana-farber.org in general mission wording. The main text has no "apply" wording.
   - Rule 1's condition for a second parent item (the unit's page names the parent route as the place to apply) is not met. Leaving it out is right.
5. **Classification and fields.** These are right:
   - `official_careers_page` / `employer`
   - `ats_provider` null (the route is on the unit's own host)
   - `board_key` null, `verified_on` 2026-12-20, `verification_status` verified, `geography_scope` []
6. **Scope.** "Unit's own careers page, with sections for faculty, research staff, postdoctoral and administrative roles. Current vacancies not verified." It describes only the kind of page and ends as required. The collaborative-team section is a research-staff team, so "research staff" covers it.
7. **Locator.**
   - It names the cited page, the path from the record's website_url, the landmark and menu, the link text, the href and the target check (HTTP 200, title, heading, no redirect).
   - A third person can find the link from it. It holds no person's name, room, phone or email.
   - I keep it as `checked_locator` unchanged.
8. **Evidence rule.** The cited source is the page that carries the link, the department's own website homepage. Batch 97 accepted the same form for links two clicks from the record's page, citing the second page with the path given in the locator.

## Held spot-checks (8 of 16)

I chose these because the reasons rest on a judgement about parent chrome or a student-facing page, or name a page that could hide a unit-owned positions page.

| Held line | Proposer's reason (short) | Reviewer read (2026-12-20) | Hold right? |
|---|---|---|---|
| dana-farber-cancer-biology | only Dana-Farber header and footer "Careers" | The page has no department navigation and no link to a separate department website. Its body (`main#main-content > article`) links only research-area anchors, "Meet Our Faculty", faculty profiles, a donation button and news items. The only "Careers" links are in the eyebrow header `nav[aria-label=eyebrow]` (desktop and mobile copies) and the footer, the same as on the Data Science page. A text scan finds no recruiting wording outside that chrome. | Yes |
| brandeis-chemistry | only the Brandeis-wide header "Employment"; postdoc accordion has no page | The department's own menu (`div.menu.menu--small[aria-label=global]`) has no positions item. "Employment" sits in `div#header-trap … div.menu.menu--large[aria-label=global] > ul[aria-label="Popular Resources navigation"]` and is the same on the chemistry, physics, psychology and computer science pages. The Contact Us "Postdoctoral Contact Information" accordion tells anyone wishing to apply for a postdoctoral position to contact research faculty directly, and links only the "research faculty list" (a people directory). The page's title and heading are "Contact Us", not positions, so it is not a positions page. | Yes. Owner lead: a standing "how to apply" instruction on a non-positions page that points to a directory is not a route under the current rules. |
| brandeis-physics | header "Employment" only; undergraduate research and careers pages student-facing | The department menu's "Undergraduate Research" (research-jobs.html) and "Careers in Physics and Beyond" sit under Undergraduate Program. The research-jobs page (H2 "Undergraduate Research") covers getting started with research as a student, work-study, funding programmes for students and senior honours presentations. The footer item "Undergraduate Research Jobs" goes to the same page. Its "Employment" link is in the same Brandeis global header position as on the other Brandeis pages. | Yes |
| brandeis-psychology | header "Employment" only; postdocs page is a directory; careers pages student-facing | "Post Docs and Research Scientists" (H2 of that name) is a people listing. The menu's "Career and Education Opportunities" sits under Undergraduate Program > Resources and Forms. "Dissertations and Job Placements" (menu and footer) sits under Doctoral Program and covers graduate outcomes. A text scan finds no positions wording in the body. | Yes |
| brandeis-computer-science | header "Employment" only; "Career Guide" student-facing | The Career Guide page (H2 "Career Guide", H3 "The Checklist") is a job-search checklist addressed to computer science students. It is not a recruiting page for the school. "Employment" is in the same Brandeis global header position. | Yes |
| umass-boston-physics | UMB header "Human Resources" and footer "Employment" only; "Career Opportunities" student-facing | The department sidebar (`main#content-main > div.c-menu-sidebar`) "Career Opportunities" page (H2 "Careers", "Resources", "Example Career Trajectories for Physicists") links the student ACES centre, a careers slide deck and professional-society career resources. It is student career guidance. "Human Resources" sits in the header `nav#nav-main` under "About", and "Employment" in the footer `div#nav-footer > ul.footer__menu`. Both go to https://hr.umb.edu/. | Yes |
| umass-boston-mccormack | UMB header and footer only | The school's sidebar top level is Academics, Research, Conflict Resolution Human Security & Governance, and Public Policy & Public Affairs. The body has events and programme links only. The only recruiting links are the same UMB header "Human Resources" (under About) and footer "Employment". | Yes |
| umass-boston-school-for-environment | UMB header and footer only | "Our Faculty & Staff" is a directory (H3 Dean, Core Faculty, Research and Adjunct Faculty, Instructional Faculty, Affiliated Faculty, Staff, Contact Us) with no positions link. The only recruiting links are the same UMB header and footer chrome. | Yes |

Result: 8 of 8 holds are right.

The parent-chrome positions recorded in held.json match what I found:
- Brandeis global "Popular Resources" menu
- Dana-Farber eyebrow header and footer
- UMB header "About" submenu and footer `div#nav-footer`

Each is the same on pages of different units of the same parent, which is the test for parent chrome.

## Rights and privacy

- All pages are third-party sites with no stated open licence. Copies stay only in my session scratch folder, and only sha256 prefixes are recorded here.
- The reuse basis ("public navigation link to a recruiting page named in the locator only") fits what is taken.
- These notes and the verdict hold no contact details, personal names, job titles, counts or other vacancy details.

## Locator overrides

```json
{}
```

## Source corrections

The title is accurate, but "own website" is internal wording. "Department website homepage" says the same thing plainly. It also keeps the title distinct from `org-page-dana-farber-data-science-home` ("Department of Data Science: homepage", the www.dana-farber.org page) and parallels existing titles such as "Murakami Lab: lab website home page". The url, source_type, checked_on and reuse fields are right as proposed.

```json
{
 "unit-page-dana-farber-data-science-site-home": {
  "title": "Dana-Farber Cancer Institute Department of Data Science: department website homepage"
 }
}
```

## Reused-source reuse replacements

```json
{}
```

## Extra-evidence corrections

```json
{}
```
