# Review notes: batch 115 (academic-unit recruiting routes from parent site-wide navigation: MIT Sloan and its groups, Carroll School departments, a Dana-Farber department)

Reviewer: independent reviewer agent (reviewer-115), 2026-12-21. Repository branch `dataset/2026-12-18-reviewed-batches-2`. At the start of the review HEAD was `b3f29218a13f7f84a579d5d27f245e9af276d9c0`, the batch's base_commit. I wrote only `verdicts.jsonl` and this file in the repository. I changed no record, no `dataset/sources.json`, no script and no git state.

**Base moved during the review.** Other agents merged batches 114 (Harvard units) and 116 (Northeastern and BU units), so HEAD is now `331b829f`. Neither touches this batch:
- At `331b829f` and in the working tree, all 9 records here still have `recruiting_routes` `[]` and `not_researched`.
- The 9 reused sources are byte-identical to the base, so every "old" reuse text below is still current.
- The applier can apply this batch on top of `331b829f` without conflict.

## Summary

- **9 lines: 9 accepted.** None rejected, none needs more evidence, none conflicts.
  - `official_careers_page` / `employer`: 1 (mit-sloan, the own-footer case).
  - `shared_or_parent_route` / `parent`: 8 (five MIT Sloan groups, two Carroll departments, one Dana-Farber department).
- **One locator fix (mit-sloan-ties).** The proposer's list of the group's local menu reads "Faculty, Centers & Initiatives" as two items. The page has one item with that name. The checked locator quotes each menu item separately. The link, target and fields are unchanged.
- **No route-item changes.** Every route_type, link_ownership, ats_provider, scope and date is right as proposed, so no line has a `suggested_value`.
- **Sources.**
  - No new sources (`new-sources.json` is `{}`), so there are no source corrections.
  - All 9 cited pages are each record's `website_url`, already registered. Each needs its reuse line widened. The proposer's "old" texts match `dataset/sources.json` at the base exactly. Their "new" texts keep every existing exclusion and follow the wording already used for org-home-bc-carroll and org-home-harvard-scrb. I adopt them unchanged (JSON below).
- **Held line.** The batch holds only 1 line (bc-computer-science), so I could spot-check 1, not 3. The hold is right.
- **No vacancy details.** No batch file records a job title, count or vacancy detail. That includes the proposer's files and my own. Target pages are described only by title, H1 and kind of section.

## Method

- **Reading.**
  - The reviewer brief.
  - The proposer brief ("What is new", "Acceptance rules", "Fetching").
  - Batch 111's `review-notes.md` and `verdicts.jsonl`, including the northeastern-bouve HR-office rejection.
  - This batch's proposals.jsonl, new-sources.json, reused-sources.json, held.json and notes.md.
  - The `academic_unit` `recruiting_routes` item in dataset/record.schema.json.
  - The parent records' routes: mit, boston-college, bc-carroll, dana-farber-cancer-institute. mit-sloan has none.
  - I did not open any `prop-*` folder or any other reviewer's folder.
- **Records at base.**
  - For all 9 lines (and the held record), `git show b3f29218:<record_path>` gives `recruiting_routes` `[]` and `value_status.recruiting_routes` `not_researched`, matching `current_status` and `current_value`. `organization_id` equals `record_id`.
  - `git diff b3f29218 -- dataset/` was empty when I checked it before fetching. Batches 114 and 116 were merged later (see the base note above).
  - `python3 scripts/check_proposals.py …/proposals.jsonl` printed "9 candidate lines pass format checks."
  - Each route item validates against the academic_unit `recruiting_routes` item schema (with placeholder `evidence` and `review_status`). Each has exactly the nine keys the brief lists, `board_key` null, `verified_on` 2026-12-21, `verification_status` verified and `geography_scope` [].
- **Sources.**
  - I compared every cited URL and every route target against base `dataset/sources.json` (1,708 entries), normalising scheme, `www.` and trailing slash.
  - Each cited URL matches exactly one id, the one in `reused-sources.json`.
  - No route target is registered.
  - Pending batches 114, 116 and 117 name none of these records, source ids or route URLs. The older batches that mention the source ids (84, 89, 89f, 94, 93b) registered them for other fields and are already applied at the base.
- **Fetching.**
  - 15 GET requests with `curl -L` (max 10 redirects, 30 s timeout), one at a time, with a 2 s pause after each request ended.
  - Each request carried a generic desktop Chrome User-Agent plus Accept and Accept-Language only. No email or contact detail was sent.
  - A wrapper refused the excluded hosts and would have stopped a host on its first 403 or 429. None occurred, and no page was a challenge, CAPTCHA or login wall.
  - Each shared target was fetched once: the Sloan "Work at" page serves six lines, the Carroll page serves two.
  - Hosts contacted: mitsloan.mit.edu, www.bc.edu, bc.csod.com (by redirect only), www.dana-farber.org and careers.dana-farber.org.
  - Not contacted: hr.mit.edu, the Dana-Farber Workday hosts, sec.gov and every excluded host.
  - No browser, no login, nothing submitted or accepted.
- **Parsing.**
  - Pages are saved under `<scratch>/reviewer-115/pages/`, with response headers under `headers/` and the log in `fetchlog.tsv`.
  - Parsing used `python3 -I` and standard-library HTMLParser scripts in `<scratch>/reviewer-115/scripts/`. For each anchor they record the text, the resolved href and the ancestor landmark chain (tag, id, class, role, aria-label). A second script reads each Carroll top-level menu label and its sub-links from the menu markup.

## Fetch log (2026-12-21, UTC)

`t-*` = route target; `h-*` = held spot-check.

| Fetched (UTC) | Key | URL | HTTP | Redirects → final | sha256 (16) | vs proposer |
|---|---|---|---|---|---|---|
| 05:41:34 | sloan-home | https://mitsloan.mit.edu/ | 200 | 0 | `0dfe88772357332c` | same |
| 05:41:36 | t-sloan-work | https://mitsloan.mit.edu/work-mit-sloan | 200 | 0 | `5cae17f7da53aa7c` | same |
| 05:41:38 | ae-about | https://mitsloan.mit.edu/faculty/academic-groups/applied-economics/about-applied-economics | 200 | 0 | `799a3d74dd1c8563` | differs (`a1ee850e3b27e73d`) |
| 05:41:40 | gem-about | https://mitsloan.mit.edu/faculty/academic-groups/global-economics-management/about-us | 200 | 0 | `df2d59f3d31e5bd5` | differs (`6fb3a22cdae6bcc9`) |
| 05:41:43 | it-about | https://mitsloan.mit.edu/faculty/academic-groups/information-technology/about-us | 200 | 0 | `9dfb958735a281a9` | differs (`9f5cdd6f799ddebc`) |
| 05:41:45 | ties-about | https://mitsloan.mit.edu/faculty/academic-groups/ties/about-us | 200 | 0 | `79f16331f392b91f` | same |
| 05:41:47 | wos-about | https://mitsloan.mit.edu/faculty/academic-groups/work-and-organization-studies/about-us | 200 | 0 | `4a0756314c5d13e9` | differs (`1cf09c2ff3ad65eb`) |
| 05:41:53 | bls-home | https://www.bc.edu/content/bc-web/schools/carroll-school/academic-departments/business-law-and-society.html | 200 | 0 | `50e21df193acf88d` | same |
| 05:41:55 | mo-home | https://www.bc.edu/content/bc-web/schools/carroll-school/academic-departments/Management-and-Organization.html | 200 | 0 | `47048a727ff5c02b` | same |
| 05:41:57 | t-carroll-jobs | https://www.bc.edu/content/bc-web/schools/carroll-school/faculty-research/jobs.html | 200 | 0 | `772342e3a3d44eaa` | same |
| 05:41:59 | dfci-cb | https://www.dana-farber.org/research/departments-centers/cancer-biology | 200 | 0 | `173e735f29eaa3b2` | same |
| 05:42:02 | t-dfci-careers | https://careers.dana-farber.org/ | 200 | 0 | `9de39d3ffda84d27` | differs (`66a104b9cd371ad5`) |
| 05:42:08 | h-cs-home | https://www.bc.edu/content/bc-web/schools/morrissey/departments/computer-science.html | 200 | 0 | `f23363d1dc245ae0` | same |
| 05:42:10 | h-cs-jobopenings | https://www.bc.edu/content/bc-web/schools/morrissey/departments/computer-science/about/job-openings.html | 200 | 0 | `6825be205094268f` | same |
| 05:42:12 | h-bc-jobs-r | https://www.bc.edu/content/bc-web/resources/jobs-r.html | 200 | 3 (302, 302, 302) → https://bc.csod.com/ux/ats/careersite/2/home?c=bc | `0af148c42b4bdfe3` | differs (`22d9df172df77cc3`), same size (5,337 bytes) |

**Hash differences.**
- Four Sloan group pages differ from the proposer's copies. mitsloan.mit.edu is served through a Varnish cache (`via: 1.1 varnish`, non-zero `age`), and I did not compare bytes with the proposer's copies, which I may not read. In every case the footer, the group's local menu and the body links are exactly as the proposer's locators describe.
- careers.dana-farber.org sets a per-session cookie. Its title, H1 and section structure are as the proposer describes.
- The Cornerstone shell is the same size, with no title or text in either copy.

## Per-line findings

### mit-sloan: accepted (own footer, `official_careers_page` / `employer`)

- **Link.**
  - On https://mitsloan.mit.edu/, the anchor "Careers" → https://mitsloan.mit.edu/work-mit-sloan is in `footer.footer > div.footer--top > section.footer--links.no-print > nav.footer--nav[aria-label=footer] > ul.footer--nav-list > li > a`, beside Press, Accessibility, Licensing and Privacy.
  - mitsloan.mit.edu is the unit's own site, so this is the unit's own footer, the case the owner's decision names.
  - The header main navigation (`header#site-header > nav.nav--main[aria-label=main]`) and the academics overlay have no recruiting link, as the locator says.
- **Target.**
  - HTTP 200, no redirect. Title "Work at MIT Sloan | Work at MIT Sloan | MIT Sloan", H1 "Work at MIT Sloan".
  - It is an applicant-facing careers landing page:
    - its own menu: Why Work Here?, Uncommon Benefits, Meet Our People;
    - an employer-culture introduction;
    - a "Careers Across MIT" block whose two cards send applicants to "MIT Staff Openings" (http://hr.mit.edu/careers, not contacted) and "MIT Sloan Faculty Openings" (/work-mit-sloan/mit-sloan-faculty-openings, not fetched);
    - an equal-employment-opportunity statement.
  - It has no HR team, no guidance for hiring managers and no forms. So it is not an HR office page in the batch-111 sense. Its H1 says "Work at" and it sends applicants to openings, so it meets rule 2.
- **Classification.** The title and H1 name the unit, so `official_careers_page` / `employer` is right. `ats_provider` is null (school host).
- **Scope.** The scope is accurate and ends correctly.

### Five MIT Sloan academic groups: accepted (parent footer, `shared_or_parent_route` / `parent`)

The five groups are mit-sloan-applied-economics, mit-sloan-gem, mit-sloan-it, mit-sloan-ties and mit-sloan-wos.

- **Link.**
  - On each group's About page (the record's `website_url`), the only recruiting anchor is the same MIT Sloan footer "Careers" link.
  - For a group, that footer is the parent school's site-wide chrome. It appears on the Sloan homepage, on all five group pages and on the target.
  - The groups' own `header.flexmenu` menus and the page bodies hold no link whose text or href says careers, jobs, employment, positions, openings or work at.
  - The menu lists in the locators match the pages, except the TIES wording fix noted above.
- **Target.** The same single fetch as the mit-sloan line.
- **Classification and scope.**
  - `shared_or_parent_route` / `parent` and `ats_provider` null are right.
  - The scope names the page as the parent school's careers page and says it covers the whole school.
  - The ambiguity notes correctly say the parent mit-sloan record has no route at the base, and that this batch proposes the same URL there.

### bc-carroll-bls and bc-carroll-mo: accepted (parent header navigation, `shared_or_parent_route` / `parent`)

- **Link.**
  - On both department pages, the anchor "Faculty Openings" → https://www.bc.edu/content/bc-web/schools/carroll-school/faculty-research/jobs.html is in `header.navbar.school-header[role=banner] > div.nav-wrap > … > nav#mainNav[role=navigation] > ul.nav.navbar-nav > li > div.dropdown > … > ul.subnav > li > a`.
  - Its top-level item, read from the menu markup, is "Faculty". The top-level items are About, Undergraduate, Graduate, Faculty, Departments and Centers.
  - This is the Carroll School's site-wide header: the same on both department pages and on the target. So it is parent chrome for a department.
  - The departments have no navigation of their own, only the breadcrumb nav with a department switcher. Their bodies have no recruiting link.
  - The header's other career-worded links, judged by their paths, are student career pages and a page for employers who recruit students. The BC-wide "Jobs at BC" leads to the Cornerstone JavaScript shell (see the hold). The proposer chose the right link.
- **Target.**
  - HTTP 200, no redirect. Title "Faculty Openings - Carroll School of Management - Boston College", H1 "Faculty Openings".
  - It is the school's standing faculty-openings page, with a section per department.
  - It is the same URL as the verified `official_careers_page` route on bc-carroll, which stays unchanged.
- **Scope.** "Faculty positions only, covers the whole school" is accurate.

### dana-farber-cancer-biology: accepted (parent header and footer, `shared_or_parent_route` / `parent`)

- **Link.**
  - On the department page, "Careers" → https://careers.dana-farber.org/ is in the institute's header eyebrow navigation (`nav[role=navigation][aria-label=eyebrow]`), beside Education and Training, Contact Us and Donate. It is repeated in the mobile header variant.
  - It is also in the site-wide footer's "About Dana-Farber" list.
  - This is parent chrome. The department page has no navigation of its own (only a breadcrumb nav) and no recruiting link in its body.
- **Target.**
  - HTTP 200, no redirect. Title "Nursing and Clinical Research Jobs | Dana-Farber Careers, Boston MA". The H1 is a slogan.
  - It is the institute's standing careers landing page: a job search, featured-jobs, career-area, "Why Join Dana-Farber?" and talent-network sections.
  - Its internal and returning-applicant links go to a Workday tenant, which I did not contact.
- **Classification.** The route URL is on the institute's own subdomain (server gunicorn), so `ats_provider` null follows rule 3. The parent dana-farber-cancer-institute record carries the same URL as `not_checked`, and stays unchanged.
- **Scope.** The scope is accurate.

## Held spot-check (1 of 1)

The batch holds only 1 line, so the brief's minimum of 3 could not be met. I checked the only one.

| Held line | Proposer's reason (short) | Reviewer read (2026-12-21) | Hold right? |
|---|---|---|---|
| bc-computer-science | needs browser rendering: the BC-wide "Jobs at BC" target ends at a Cornerstone careersite JavaScript shell. The department's own "Job Openings" page is student-only. | **Department homepage** (same hash as the proposer's). "Job Openings" is in the department's own header navigation under "About" (top-level label read from the menu markup). "Jobs at BC" is in the BC-wide "BC.edu Links" panel (`div#bcLink_content … ul.catalog-links > li > a`), which is parent chrome. **"Job Openings" page** (same hash). Title "Job Openings - Computer Science - Boston College", H1 "Job Openings". Its only sections are undergraduate teaching and lab assistants for CS majors and minors, and student jobs and internships through the Career Center. That is student-facing, so it fails rule 2. **jobs-r.html.** It redirected 302 → 302 → 302 to https://bc.csod.com/ux/ats/careersite/2/home?c=bc, which answered HTTP 200 with an empty `<title>`, no H1, no visible text and no noscript text, only `div#cs-root` and 3 script tags. The target's kind cannot be confirmed without a browser. | **Yes.** The proposer's lead stands: if a rendered read shows the Cornerstone careersite is BC's job search, the line becomes `shared_or_parent_route` / `parent` with `ats_provider` "Cornerstone OnDemand", cited from "Jobs at BC". The same lead would apply to the Carroll departments' "Jobs at BC", but their accepted Carroll route is the nearer and checkable one. |

## Rights and privacy

- All pages are third-party sites with no stated open licence. Copies are kept only in my session scratch folder. Only sha256 prefixes are recorded here.
- The reuse basis ("public navigation link to a recruiting page named in the locator only") fits what is taken.
- No person's names, rooms, phone numbers, emails, job titles, counts or other vacancy details are recorded in the verdicts or these notes.

## Locator overrides

`mit-sloan-ties` only: its local-menu list now quotes each item separately ("Faculty, Centers & Initiatives" is one item). Every other line keeps the proposer's locator.

```json
{
 "mit-sloan-ties": "Group About Us page (record website_url), MIT Sloan School site-wide footer (footer.footer > div.footer--top > section.footer--links > nav.footer--nav[aria-label=footer] > ul.footer--nav-list > li > a), the parent school's chrome shared by every page of mitsloan.mit.edu; link \"Careers\" to https://mitsloan.mit.edu/work-mit-sloan (HTTP 200 on 2026-12-21, fetched once for this batch at 05:33:45 UTC, sha256 5cae17f7da53aa7c, title 'Work at MIT Sloan | Work at MIT Sloan | MIT Sloan', H1 'Work at MIT Sloan', no redirect). The group's own local menu (main#main-content > header.flexmenu > nav: 'About Us'; 'Faculty, Centers & Initiatives'; 'PhD Program'; 'Courses and Programs'; 'Publications and Working Papers'; 'Seminars') and the page body carry no recruiting link."
}
```

## Source corrections

No new sources in this batch (`new-sources.json` is `{}`).

```json
{}
```

## Reused-source reuse replacements

Each "old" is the exact current `reuse` text in `dataset/sources.json` at the base; each "new" keeps every existing exclusion and adds the navigation-link clause, in the wording already used for org-home-bc-carroll and org-home-harvard-scrb. These are the proposer's replacements, adopted unchanged.

```json
{
 "org-page-mit-sloan-home": {
  "old": "Name, link, the unit's city and state, and a short paraphrased self-description (page meta description) only; no street address, room, other page text or contact details.",
  "new": "Name, link, the unit's city and state, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details."
 },
 "org-home-mit-sloan-applied-economics": {
  "old": "Name, link and a short paraphrased self-description (page meta description) only; no other page text.",
  "new": "Name, link, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no other page text."
 },
 "org-home-mit-sloan-gem": {
  "old": "Name, link and a short paraphrased self-description (page meta description) only; no other page text.",
  "new": "Name, link, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no other page text."
 },
 "org-page-mit-sloan-it-about": {
  "old": "Name, link and a short paraphrased self-description (About Us page opening paragraph) only; no other page text.",
  "new": "Name, link, a short paraphrased self-description (About Us page opening paragraph), and a public navigation link to a recruiting page named in the locator only; no other page text."
 },
 "org-page-mit-sloan-ties-about": {
  "old": "Name, link and a short paraphrased self-description (About Us page opening paragraph) only; no other page text.",
  "new": "Name, link, a short paraphrased self-description (About Us page opening paragraph), and a public navigation link to a recruiting page named in the locator only; no other page text."
 },
 "org-page-mit-sloan-wos-about": {
  "old": "Name, link and a short paraphrased self-description (About Us page opening paragraph) only; no other page text.",
  "new": "Name, link, a short paraphrased self-description (About Us page opening paragraph), and a public navigation link to a recruiting page named in the locator only; no other page text."
 },
 "org-home-bc-carroll-bls": {
  "old": "Name, link and a short paraphrased self-description (page meta description) only; no other page text.",
  "new": "Name, link, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no other page text."
 },
 "org-home-bc-carroll-mo": {
  "old": "Name, link and a short paraphrased self-description (page meta description) only; no other page text.",
  "new": "Name, link, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no other page text."
 },
 "org-page-dana-farber-cancer-biology-home": {
  "old": "Name, link and a short paraphrased self-description (homepage paragraph named in the locator) only; no other page text.",
  "new": "Name, link, a short paraphrased self-description (homepage paragraph named in the locator), and a public navigation link to a recruiting page named in the locator only; no other page text."
 }
}
```

## Extra-evidence corrections

```json
{}
```
