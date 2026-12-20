# Batch 113: academic-unit `recruiting_routes`, second pass (UMass Boston, Brandeis and Dana-Farber units)

Base commit: `68d6de5b1c009d6dc1873dd16f93249957bdc006` (branch dataset/2026-12-18-reviewed-batches-2, equal to `main`; HEAD unchanged at the end of the run). Proposer run 2026-12-20; fetches 21:08:32 to 21:12:20 UTC.

## Summary

- **Targets:** 17 academic units that batch 97 held (6 Brandeis, 2 Dana-Farber, 9 UMass Boston). All 17 have `recruiting_routes` `[]` and `value_status.recruiting_routes` `not_researched` at the base. The proposed record (dana-farber-data-science) was rechecked at the base: `recruiting_routes` `[]`, `not_researched`, and no diff in the working tree.
- **Proposed: 1 line**, one route: 1 `official_careers_page` / `employer` (dana-farber-data-science). No `shared_or_parent_route` lines.
- **Held: 16** (`held.json`). Every target is either proposed or held. By reason:
  - only a parent-wide header link: 6 (all Brandeis units: the Brandeis-wide header "Employment" link)
  - only parent-wide header and footer links: 10
    - 9 UMass Boston units: UMB site-wide header "Human Resources" and site-wide footer "Employment", both to https://hr.umb.edu/
    - 1 Dana-Farber unit (dana-farber-cancer-biology): Dana-Farber site-wide header and footer "Careers"
  - access refused (403/429/challenge): 0
  - needs browser rendering: 0
  - student-facing only, single posting, or login: 0 as the sole reason. Student-facing pages seen along the way are named in the held reasons.
- **Sources:** 1 new source (`unit-page-dana-farber-data-science-site-home`, `new-sources.json`). No reused sources (`reused-sources.json` is `{}`), so no reuse lines need widening.
- `python3 scripts/check_proposals.py review/batches/2026-12-18/113-academic-unit-recruiting-routes-second-pass/proposals.jsonl` printed "1 candidate lines pass format checks. Sources and claims remain unverified."
- No job titles, counts or other vacancy details appear in any file of this batch. Scopes say only what kind of page the route is.

## Method

- **Reading.** I read the brief, batch 97's proposals, notes, new-sources.json, reused-sources.json and held.json, its review-notes.md, and the `recruiting_routes` item definition for `academic_unit` in dataset/record.schema.json. I did not open any other proposer's or reviewer's scratch folder.
- **Fetching.**
  - curl `-L` GET, max 10 redirects, 30 s timeout. I used a generic desktop Chrome User-Agent and only Accept and Accept-Language headers, with no contact details in any header.
  - Requests went one at a time, 1.3 s apart, with no more than 7 per unit. The two College of Science and Mathematics pages count once against each of the 7 CSM departments.
  - There was no browser, login, form or terms acceptance. I fetched none of the excluded hosts, and did not follow the "honeypot link" (an execute-api.amazonaws.com URL) present in the UMass Boston page template.
  - Pages are saved in the proposer scratch folder `prop-113/pages/` with `prop-113/fetchlog.tsv`.
- **Parsing.** I parsed the pages with `python3 -I` and a standard-library HTMLParser script, kept in a separate scripts folder. For every anchor the script records its text, resolved href, landmark chain (header / nav / main / aside / footer and role attributes, with ids and classes) and the label of each enclosing menu item. Visible text was also scanned for recruiting phrases (open positions, faculty search, employment, apply for, and similar) to catch sentence links.
- **Depth.** This pass went beyond batch 97:
  - On each unit, I read the website_url page plus 1 to 5 more pages from the unit's own navigation, sidebar or body. Where batch 97 had already read a page (for example, Faculty and Contact pages), I chose pages it had not read: Research, Research & Impact, Staff, Research Scientists, Postdocs, Department Values and Contact pages.
  - For Dana-Farber Data Science, I followed the body link on its Dana-Farber page to the department's own website.
- **Rules applied** (brief, rules 1 to 6):
  - A link in a university-wide header, menu strip or footer shared by every page of the parent's site is held, even when the target answers.
  - Student-facing pages (undergraduate research, student career guides, graduate outcomes and admissions) are not routes.
  - A unit's own standing careers page is `official_careers_page` / `employer`.
  - Route items omit `evidence` and `review_status`; `ats_provider` and `board_key` are null. The route URL is on the unit's own site, not an applicant-tracking host.

## Points for the reviewer

1. **dana-farber-data-science: the cited page is on a second official host.**
   - The record's website_url (https://www.dana-farber.org/research/departments-centers/data-science) links in its page body (inside `article[role=article]`, a primary text call-to-action) "Visit our website to learn more about our team, research, events and careers." to http://ds.dfci.harvard.edu/, which redirects once to https://ds.dfci.harvard.edu/.
   - That site's header main navigation (`header#header > … > nav.main_menu[role=navigation] > ul#avia-menu > li#menu-item-50`) has the top-level item "Careers" to https://ds.dfci.harvard.edu/careers/.
   - The target has title "Dana Farber Data Science | Careers" and H1 "Careers". Its H2 sections are by kind of role: faculty, research staff, a collaborative team, postdoctoral fellows and administration.
   - The cited source is the ds.dfci.harvard.edu homepage, because that page carries the link. The homepage's title names the unit ("Dana Farber Data Science | Powering Cancer Research"). The locator also gives the path from the record's website_url.
   - The same host is already registered for this unit as `unit-page-dana-farber-data-science-contact` (https://ds.dfci.harvard.edu/about-us/contact/, from batch 105). That supports treating ds.dfci.harvard.edu as the department's own site.
2. **No second (parent) route for Data Science.**
   - The careers page's intro sentence links "career at Dana-Farber Cancer Institute" to https://careers.dana-farber.org/ in general terms, not as the place to apply. Rule 1 allows a second parent item only when the unit's page names the parent route as the place to apply.
   - Any posting links inside the page were not used. Rule 3 applies: no posting content is recorded.
3. **UMass Boston: the parent link is in the header as well as the footer.** Batch 97 recorded only the site-wide footer "Employment" link for the 9 UMB units. The UMB site-wide header also links "Human Resources" (under "About") to the same https://hr.umb.edu/. Both are parent chrome shared by every umb.edu page, so the holds stand, and the reasons now name both positions.
4. **UMass Boston CSM departments.**
   - Each department's own items are nested inside the College of Science and Mathematics sidebar. The college-level items (Research, Student Success Center, Student Resources, Faculty & Staff, Alumni, Dean's Office) are the same on every CSM page.
   - I read the college "Faculty & Staff" and "Dean's Office" pages once: neither has a recruiting link.
   - No CSM department has a positions page in its own submenu.
5. **Brandeis.** Unlike brandeis-mathematics (accepted in batch 97 with its "jobs-open" page), none of these six departments has a positions item in its own navigation.
   - brandeis-chemistry's Contact Us page has a "Postdoctoral Contact Information" accordion section. It tells postdoctoral enquirers to contact research faculty directly and gives no page or link, so it is not a route.
6. **dana-farber-cancer-biology.** The page has no department navigation menu (Cancer Immunology and Virology, accepted in batch 97, has one with "Careers"). It also has no link to a separate department website. Holding is the only option from the pages linked.
7. **No refusals.** All 54 requests answered HTTP 200. There were no 403s, 429s, challenge pages, timeouts or login walls, and no host was blocked.

## New sources

| Source ID | URL | Title |
|---|---|---|
| unit-page-dana-farber-data-science-site-home | https://ds.dfci.harvard.edu/ | Dana-Farber Cancer Institute Department of Data Science: own website homepage |

The ID and URL are not in dataset/sources.json at the base, after normalising scheme, `www.` and trailing slash. No pending batch folder under review/batches/2026-12-18 proposes the same homepage URL. Batch 105 cites only the contact page, now registered as `unit-page-dana-farber-data-science-contact`.

## Reused sources

None. `reused-sources.json` is `{}`.

## Page choice per line

| Record | Linking page (source) | Fetched UTC | sha256 (16) | Link text | Position | Route URL | Target HTTP | Target redirects | Route type | Source ID |
|---|---|---|---|---|---|---|---|---|---|---|
| dana-farber-data-science | https://ds.dfci.harvard.edu/ (reached from http://ds.dfci.harvard.edu/, 1 redirect) | 2026-12-20T21:10:12Z | `d7c01742734e3aad` | "Careers" | site header, main navigation (nav.main_menu), top-level item | https://ds.dfci.harvard.edu/careers/ | 200 (2026-12-20T21:10:18Z), title "Dana Farber Data Science \| Careers", H1 "Careers" | no redirect | official_careers_page / employer | unit-page-dana-farber-data-science-site-home (new) |

## Link positions on held units

| Units | Only recruiting link(s) found | Position |
|---|---|---|
| 6 Brandeis units | "Employment" → https://www.brandeis.edu/human-resources/careers/index.html | Brandeis-wide header menu `div#header-trap.header-container > div.menu.menu--large`, "Popular Resources" submenu, on every brandeis.edu page |
| dana-farber-cancer-biology | "Careers" → https://careers.dana-farber.org/ | Dana-Farber site-wide header eyebrow navigation (`header > nav[aria-label=eyebrow]`) and site-wide footer |
| 9 UMass Boston units | "Human Resources" and "Employment" → https://hr.umb.edu/ | UMB site-wide header ("About" submenu) and site-wide footer (`div#nav-footer`, footer menu) |

## Needs browser rendering

None. Every page fetched returned server-rendered HTML with its navigation present.

## Requests per unit

| Unit | Requests | Unit | Requests |
|---|---|---|---|
| brandeis-biochemistry | 4 | umass-boston-biochemistry | 4 (2 own + 2 shared CSM) |
| brandeis-biology | 3 | umass-boston-biology | 4 (2 + 2 shared) |
| brandeis-chemistry | 5 | umass-boston-chemistry | 4 (2 + 2 shared) |
| brandeis-computer-science | 3 | umass-boston-computer-science | 4 (2 + 2 shared) |
| brandeis-physics | 5 | umass-boston-engineering | 4 (2 + 2 shared) |
| brandeis-psychology | 6 | umass-boston-mathematics | 4 (2 + 2 shared) |
| dana-farber-cancer-biology | 2 | umass-boston-physics | 5 (3 + 2 shared) |
| dana-farber-data-science | 3 | umass-boston-mccormack | 3 |
| | | umass-boston-school-for-environment | 3 |

Hosts contacted: www.brandeis.edu (26), www.dana-farber.org (3), ds.dfci.harvard.edu (2), www.umb.edu (23). Total 54 requests, all HTTP 200.

## Fetch log (UTC, 2026-12-20)

Keys: record IDs are the website_url pages; other keys are unit pages read in this pass; `t-*` is the route target.

| Fetched (UTC) | Key | URL | HTTP | Redirects → final URL | sha256 (16) |
|---|---|---|---|---|---|
| 21:08:32 | brandeis-biochemistry | https://www.brandeis.edu/biochemistry/prospective-majors/bs-biochem.html | 200 | 0 | `6d4e817ff03ad2bb` |
| 21:08:34 | brandeis-biology | https://www.brandeis.edu/biology/index.html | 200 | 0 | `57490d16ed0314e8` |
| 21:08:35 | brandeis-chemistry | https://www.brandeis.edu/chemistry/index.html | 200 | 0 | `c5183f493b3fd7f1` |
| 21:08:37 | brandeis-computer-science | https://www.brandeis.edu/computer-science/index.html | 200 | 0 | `15a583df21f4239e` |
| 21:08:38 | brandeis-physics | https://www.brandeis.edu/physics/index.html | 200 | 0 | `08891a003eb53758` |
| 21:08:40 | brandeis-psychology | https://www.brandeis.edu/psychology/index.html | 200 | 0 | `67a6c2c510800788` |
| 21:08:42 | dana-farber-cancer-biology | https://www.dana-farber.org/research/departments-centers/cancer-biology | 200 | 0 | `80f5ba0ae87d74c4` |
| 21:08:43 | dana-farber-data-science | https://www.dana-farber.org/research/departments-centers/data-science | 200 | 0 | `cd7c6ecf28bbfc71` |
| 21:08:45 | umass-boston-biochemistry | https://www.umb.edu/science-mathematics/academic-departments/biochemistry/ | 200 | 0 | `238cecd404866e28` |
| 21:08:46 | umass-boston-biology | https://www.umb.edu/science-mathematics/academic-departments/biology/ | 200 | 0 | `b6d3a57050e90981` |
| 21:08:48 | umass-boston-chemistry | https://www.umb.edu/science-mathematics/academic-departments/chemistry/ | 200 | 0 | `b12bab416bfb991d` |
| 21:08:49 | umass-boston-computer-science | https://www.umb.edu/science-mathematics/academic-departments/computer-science/ | 200 | 0 | `e01ba917cd79cf3b` |
| 21:08:51 | umass-boston-engineering | https://www.umb.edu/science-mathematics/academic-departments/engineering/ | 200 | 0 | `3ec93d323e76eff8` |
| 21:08:53 | umass-boston-mathematics | https://www.umb.edu/science-mathematics/academic-departments/mathematics/ | 200 | 0 | `db5f1949de5f6c49` |
| 21:08:54 | umass-boston-mccormack | https://www.umb.edu/mccormack/ | 200 | 0 | `b05f1a037da2b846` |
| 21:08:56 | umass-boston-physics | https://www.umb.edu/science-mathematics/academic-departments/physics/ | 200 | 0 | `9d3182c736a58d37` |
| 21:08:57 | umass-boston-school-for-environment | https://www.umb.edu/environment/ | 200 | 0 | `68280f117e1e3dea` |
| 21:10:12 | dfds-site | http://ds.dfci.harvard.edu/ | 200 | 1 → https://ds.dfci.harvard.edu/ | `d7c01742734e3aad` |
| 21:10:18 | t-dfds-careers | https://ds.dfci.harvard.edu/careers/ | 200 | 0 | `5f0f99e4ae6eaba3` |
| 21:10:27 | dfcb-faculty | https://www.dana-farber.org/research/departments-centers/cancer-biology/faculty | 200 | 0 | `0707e33ef105bec5` |
| 21:10:37 | bchm-home | https://www.brandeis.edu/biochemistry/index.html | 200 | 0 | `abe4e59b39a2a17a` |
| 21:10:39 | bchm-faculty | https://www.brandeis.edu/biochemistry/faculty/index.html | 200 | 0 | `2576a1988f7099ff` |
| 21:10:41 | bchm-contact | https://www.brandeis.edu/biochemistry/contact.html | 200 | 0 | `a87e3136ce9d6dce` |
| 21:10:42 | biol-values | https://www.brandeis.edu/biology/department-values/index.html | 200 | 0 | `7ea2f34921bc497b` |
| 21:10:44 | biol-grad | https://www.brandeis.edu/biology/graduate-programs/index.html | 200 | 0 | `f1f8e9b5bcc03b22` |
| 21:10:46 | chem-grad-postdoc | https://www.brandeis.edu/chemistry/faculty/grad-students/index.html | 200 | 0 | `768b020915f1a6fb` |
| 21:10:47 | chem-research-fac | https://www.brandeis.edu/chemistry/faculty/research.html | 200 | 0 | `5906a9ade11a4923` |
| 21:10:49 | chem-contact | https://www.brandeis.edu/chemistry/contact-us.html | 200 | 0 | `a99cb698cd0ae4f0` |
| 21:10:50 | chem-research | https://www.brandeis.edu/chemistry/research/index.html | 200 | 0 | `b7d89bb43e9e44b8` |
| 21:10:52 | cs-research | https://www.brandeis.edu/computer-science/research/index.html | 200 | 0 | `a467ced3c257ebd1` |
| 21:10:54 | cs-career-guide | https://www.brandeis.edu/computer-science/career-guide/index.html | 200 | 0 | `c401b43cf11dfc5a` |
| 21:10:55 | phys-research-sci | https://www.brandeis.edu/physics/people/research-scientists.html | 200 | 0 | `5fe610f593fb23d6` |
| 21:10:57 | phys-research | https://www.brandeis.edu/physics/research/index.html | 200 | 0 | `beec4ce98ebabaa0` |
| 21:10:58 | phys-contact | https://www.brandeis.edu/physics/contact.html | 200 | 0 | `d31bc47e90013c37` |
| 21:11:00 | psyc-staff | https://www.brandeis.edu/psychology/people/staff.html | 200 | 0 | `35c808423fd777b9` |
| 21:11:02 | psyc-postdocs | https://www.brandeis.edu/psychology/people/postdocs-researchscientists.html | 200 | 0 | `bddeced8c1f9d449` |
| 21:11:03 | psyc-research | https://www.brandeis.edu/psychology/research.html | 200 | 0 | `1c19390e4a858ffd` |
| 21:11:05 | psyc-contact | https://www.brandeis.edu/psychology/contact.html | 200 | 0 | `21a67f69ca79b354` |
| 21:11:32 | umb-bchm-research | https://www.umb.edu/science-mathematics/academic-departments/biochemistry/research-impact/ | 200 | 0 | `7f8dda1cf52d5cca` |
| 21:11:33 | umb-biol-research | https://www.umb.edu/science-mathematics/academic-departments/biology/research-impact/ | 200 | 0 | `945b23badf528c07` |
| 21:11:35 | umb-chem-research | https://www.umb.edu/science-mathematics/academic-departments/chemistry/research-impact/ | 200 | 0 | `ff07e2c1a65531a2` |
| 21:11:37 | umb-cs-research | https://www.umb.edu/science-mathematics/academic-departments/computer-science/research-impact/ | 200 | 0 | `7a4618fcde0c2d04` |
| 21:11:38 | umb-engr-research | https://www.umb.edu/science-mathematics/academic-departments/engineering/research-impact/ | 200 | 0 | `a7e993b0caaef5cb` |
| 21:11:40 | umb-math-research | https://www.umb.edu/science-mathematics/academic-departments/mathematics/research-impact/ | 200 | 0 | `093fcc4601923960` |
| 21:11:41 | umb-phys-facstaff | https://www.umb.edu/science-mathematics/academic-departments/physics/faculty-staff/ | 200 | 0 | `0a2ad825e7ef583c` |
| 21:11:43 | umb-phys-pubs | https://www.umb.edu/science-mathematics/academic-departments/physics/research-publications/ | 200 | 0 | `5ad76f21fdd6b619` |
| 21:11:45 | umb-csm-facstaff | https://www.umb.edu/science-mathematics/faculty--staff/ | 200 | 0 | `f3344413c10d1b3c` |
| 21:11:46 | umb-csm-deans | https://www.umb.edu/science-mathematics/deans-office/ | 200 | 0 | `07f0d58da80a41cf` |
| 21:11:48 | umb-mcc-research | https://www.umb.edu/mccormack/research/ | 200 | 0 | `b74180e69efc8b6a` |
| 21:11:49 | umb-mcc-academics | https://www.umb.edu/mccormack/academics/ | 200 | 0 | `26d4e20b673dcca6` |
| 21:11:51 | umb-sfe-facstaff | https://www.umb.edu/environment/faculty-staff/ | 200 | 0 | `8e6f7c3a71d1fa04` |
| 21:11:52 | umb-sfe-research | https://www.umb.edu/environment/research/ | 200 | 0 | `b410bc1db1080b89` |
| 21:12:18 | phys-ug-research-jobs | https://www.brandeis.edu/physics/undergraduate/research-jobs.html | 200 | 0 | `c6d630e3a6f1cb5f` |
| 21:12:20 | psyc-ug-careers | https://www.brandeis.edu/psychology/undergraduate/resources/careers.html | 200 | 0 | `213aae9544dd13f3` |
