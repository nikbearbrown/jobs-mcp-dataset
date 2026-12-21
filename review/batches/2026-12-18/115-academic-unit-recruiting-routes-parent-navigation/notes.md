# Batch 115: academic-unit `recruiting_routes` from parent site-wide navigation (MIT Sloan and its groups, Boston College units, a Dana-Farber department)

Base commit: `b3f29218a13f7f84a579d5d27f245e9af276d9c0` (HEAD of `dataset/2026-12-18-reviewed-batches-2`, equal to `main`; HEAD was the same at the end of the run). Proposer run 2026-12-21; fetches 05:33:43 to 05:35:11 UTC.

## Summary

- **Targets:** 10 academic units from `115-parent-route-targets.json`. All 10 records have `recruiting_routes` `[]` and `value_status.recruiting_routes` `not_researched` at the base. `git diff b3f29218 -- dataset/records/organizations/academic-units/` is empty.
- **Proposed: 9 lines**, one route item each.
  - `official_careers_page` / `employer`: 1. This is mit-sloan: its own site footer links its own careers page (the own-footer case).
  - `shared_or_parent_route` / `parent`: 8.
    - 5 MIT Sloan academic groups (applied-economics, gem, it, ties, wos): the MIT Sloan site-wide footer, linking to the same page.
    - 2 Carroll School departments (bc-carroll-bls, bc-carroll-mo): the Carroll School site-wide main navigation, linking "Faculty Openings".
    - 1 Dana-Farber department (dana-farber-cancer-biology): the Dana-Farber site-wide header eyebrow navigation and footer, linking "Careers".
  - `ats_provider` and `board_key` are null on all 9. No route URL is on an applicant-tracking host.
- **Held: 1** (`held.json`). bc-computer-science: "needs browser rendering". The BC-wide "Jobs at BC" link redirects to a Cornerstone careersite that is an empty JavaScript shell. The department's own "Job Openings" page is still student-only.
- **Sources:**
  - 0 new (`new-sources.json` is `{}`).
  - 9 reused (`reused-sources.json`). Each cited page is the record's `website_url`, already registered. Each needs the widened reuse line given below.
- **Checker:** `python3 scripts/check_proposals.py review/batches/2026-12-18/115-academic-unit-recruiting-routes-parent-navigation/proposals.jsonl` printed "9 candidate lines pass format checks. Sources and claims remain unverified."
  - Each route item also validates against the `academic_unit` `recruiting_routes` item schema in `dataset/record.schema.json`. The check added placeholder `evidence` and `review_status`, which the applier will supply.
- **No vacancy details.** No file in this batch records a job title, count or vacancy detail. Scopes say only what kind of page each route is, whose it is and what it covers.

## Rules applied (owner's decision of 2026-12-21)

- **Link position.**
  - A link in a parent's site-wide chrome counts as the unit's parent route. Chrome here means a school-wide or institute-wide header, menu, panel or footer shown on the unit's page.
  - A link in the unit's own site footer to its own careers page also counts. Only mit-sloan is in that case in this batch.
- **Link words.** The link text must say jobs, careers, employment, positions, openings, faculty or staff searches, or "work at". The qualifying texts here are "Careers", "Faculty Openings" and "Jobs at BC".
- **Target.**
  - It must answer HTTP 200 after redirects. The `route_url` is the final URL.
  - It must be a standing recruiting page: its title or H1 says careers, jobs, openings or "work at", or it is the parent's careers landing page.
  - These do not count:
    - HR office pages;
    - student-facing pages;
    - single dated searches;
    - pages behind a login;
    - near-empty JavaScript shells. These are held as "needs browser rendering".
- **Classification.**
  - A parent's page linked from parent chrome is `shared_or_parent_route` / `parent`.
  - The unit's own careers page linked from its own footer is `official_careers_page` / `employer`. This applies only when the title or H1 names the unit.
  - `ats_provider` is set only when the route URL is on an ATS host.
- **Evidence.**
  - The cited source is the record's `website_url` page carrying the link.
  - A target shared by several units was fetched once. That one fetch (UTC time and sha256 prefix) is cited in every locator that uses it.

## Method

- **Reading.**
  - The brief.
  - Batch 111's proposals, sources, held items, notes, review notes and verdicts. Batch 108's notes and review notes, for the reuse-widening format.
  - The `recruiting_routes` item definition for `academic_unit` in dataset/record.schema.json, scripts/check_proposals.py and proposals/proposal.schema.json.
  - The parent records' current routes: mit, boston-college, bc-carroll and dana-farber-cancer-institute.
  - I did not open any other `prop-*` or `reviewer-*` folder.
- **Fetching.**
  - Each request was a `curl -L` GET with at most 10 redirects and a 30 s timeout.
  - Headers were a generic desktop Chrome User-Agent plus Accept and Accept-Language only. No email or other contact detail was sent.
  - Requests went one at a time, at least 1.5 s after the previous one ended.
  - A wrapper refused the excluded hosts. It would have stopped a host on its first 403, 429 or challenge page. None occurred.
  - No browser, no login, no form, no terms accepted.
- **Parsing.**
  - Pages are saved under `prop-115/pages/` and logged in `prop-115/fetchlog.tsv` (UTC, key, URL, HTTP, final URL, redirects, sha256 prefix, bytes). Response headers are under `prop-115/headers/`.
  - Parsing used `python3 -I` with standard-library HTMLParser scripts kept in `prop-115/scripts/`. For each anchor they record the text, the resolved href and the landmark chain (header / nav / main / footer and the like, with ids, classes, roles and aria-labels). A second script prints the full ancestor chain of a chosen anchor.
  - Menu labels were read from the menu markup, for example the top-level `li` above a Carroll subnav.
- **Depth.** For each unit I read:
  - its `website_url`;
  - each link target, once per batch.

  For bc-computer-science I also re-read the department's own "Job Openings" page. Earlier passes had already read the groups' and departments' other subpages and found no unit-level recruiting link (see `prior_hold_reason` in the targets file). This pass needed only the page that carries the chrome link.

## Per-line link position and target

| Record | Linking page (source) | Fetched UTC | sha256 (16) | Link text | Position (whose chrome) | Route URL | Target check | Source ID |
|---|---|---|---|---|---|---|---|---|
| mit-sloan | https://mitsloan.mit.edu/ | 05:33:43 | `0dfe88772357332c` | "Careers" | MIT Sloan's own site footer: `footer.footer > div.footer--top > section.footer--links > nav.footer--nav[aria-label=footer] > ul.footer--nav-list > li > a` (the unit's own footer) | https://mitsloan.mit.edu/work-mit-sloan | 200 at 05:33:45, no redirect, `5cae17f7da53aa7c`, title 'Work at MIT Sloan \| Work at MIT Sloan \| MIT Sloan', H1 'Work at MIT Sloan' | org-page-mit-sloan-home (reused) |
| mit-sloan-applied-economics | https://mitsloan.mit.edu/faculty/academic-groups/applied-economics/about-applied-economics | 05:34:02 | `a1ee850e3b27e73d` | "Careers" | same footer; here it is the parent school's site-wide chrome | same | same fetch | org-home-mit-sloan-applied-economics (reused) |
| mit-sloan-gem | https://mitsloan.mit.edu/faculty/academic-groups/global-economics-management/about-us | 05:34:03 | `6fb3a22cdae6bcc9` | "Careers" | same (parent school's footer) | same | same fetch | org-home-mit-sloan-gem (reused) |
| mit-sloan-it | https://mitsloan.mit.edu/faculty/academic-groups/information-technology/about-us | 05:34:05 | `9f5cdd6f799ddebc` | "Careers" | same (parent school's footer) | same | same fetch | org-page-mit-sloan-it-about (reused) |
| mit-sloan-ties | https://mitsloan.mit.edu/faculty/academic-groups/ties/about-us | 05:34:06 | `79f16331f392b91f` | "Careers" | same (parent school's footer) | same | same fetch | org-page-mit-sloan-ties-about (reused) |
| mit-sloan-wos | https://mitsloan.mit.edu/faculty/academic-groups/work-and-organization-studies/about-us | 05:34:08 | `1cf09c2ff3ad65eb` | "Careers" | same (parent school's footer) | same | same fetch | org-page-mit-sloan-wos-about (reused) |
| bc-carroll-bls | https://www.bc.edu/content/bc-web/schools/carroll-school/academic-departments/business-law-and-society.html | 05:34:15 | `50e21df193acf88d` | "Faculty Openings" | Carroll School site-wide header main navigation, under top-level "Faculty": `header.navbar.school-header[role=banner] > … > nav#mainNav[role=navigation] > ul.nav.navbar-nav > li > div.dropdown > … > ul.subnav > li > a` | https://www.bc.edu/content/bc-web/schools/carroll-school/faculty-research/jobs.html | 200 at 05:34:32, no redirect, `772342e3a3d44eaa`, title 'Faculty Openings - Carroll School of Management - Boston College', H1 'Faculty Openings' | org-home-bc-carroll-bls (reused) |
| bc-carroll-mo | https://www.bc.edu/content/bc-web/schools/carroll-school/academic-departments/Management-and-Organization.html | 05:34:17 | `47048a727ff5c02b` | "Faculty Openings" | same Carroll header navigation | same | same fetch | org-home-bc-carroll-mo (reused) |
| dana-farber-cancer-biology | https://www.dana-farber.org/research/departments-centers/cancer-biology | 05:35:07 | `173e735f29eaa3b2` | "Careers" | Dana-Farber site-wide header eyebrow navigation (`header > div.header-top > … > nav[role=navigation][aria-label=eyebrow] > ul > li > a`, in both header variants) and the site-wide footer's About list | https://careers.dana-farber.org/ | 200 at 05:35:11, no redirect, `66a104b9cd371ad5`, title 'Nursing and Clinical Research Jobs \| Dana-Farber Careers, Boston MA', H1 'What we do here changes lives everywhere®' (a slogan) | org-page-dana-farber-cancer-biology-home (reused) |

The same MIT Sloan footer, with the same "Careers" link, appears on all seven mitsloan.mit.edu pages read in this batch, including the target. The same Carroll header appears on both department pages and on the Carroll target page.

## Points for the reviewer (look here first)

1. **mit-sloan (own footer, `official_careers_page`).**
   - "Work at MIT Sloan" is an applicant-facing careers landing page with its own menu: Why Work Here?, Uncommon Benefits, Meet Our People.
   - It lists no positions itself. Its "MIT Sloan Faculty Openings" section links https://mitsloan.mit.edu/work-mit-sloan/mit-sloan-faculty-openings. Its "MIT Staff Openings" section links http://hr.mit.edu/careers. Neither was fetched in this batch.
   - It is not an HR office page in the sense of batch 111's northeastern-bouve rejection:
     - its title and H1 say "Work at MIT Sloan";
     - it carries no guidance for hiring managers, team list or forms.
   - The "Uncommon Benefits" menu item is a benefits page aimed at prospective staff. The mit university record's route is https://hr.mit.edu/jobs, a different URL; that record is not touched.
2. **The five Sloan groups** point to the same URL as the mit-sloan line.
   - If the mit-sloan line is rejected for the target's kind, these five fail too.
   - If it is rejected only for link position (own footer), these five still stand under the parent-chrome rule.
   - The prior pass named the Faculty Openings subpage as an alternative lead. I proposed the page the footer actually links, as rule 2 asks.
3. **bc-carroll-bls / bc-carroll-mo.**
   - The route URL is identical to the verified `official_careers_page` route already on bc-carroll.
   - The scope says faculty positions only, which matches the page's H1 and the bc-carroll scope.
   - The BC-wide "Jobs at BC" link in the same header was not used. Its target is a JavaScript shell (see the held line).
4. **dana-farber-cancer-biology.**
   - The target qualifies on its title ("Jobs", "Careers"). Its H1 is a slogan.
   - It is the institute's careers landing page with job search, career-area and talent-network sections. Its header links for internal and returning applicants go to a Workday tenant (wd5.myworkday.com and danafarber.wd5.myworkdayjobs.com), which was not contacted.
   - `ats_provider` is null because the route URL is on the institute's own subdomain (server `gunicorn`), not an ATS host.
   - The parent record dana-farber-cancer-institute carries the same URL as `shared_or_parent_route` with `link_ownership` null and `not_checked`, from a targets list. This batch does not change it.
5. **bc-computer-science (held).**
   - The BC-wide "Jobs at BC" link now counts by position.
   - Its target https://www.bc.edu/content/bc-web/resources/jobs-r.html redirected three times to https://bc.csod.com/ux/ats/careersite/2/home?c=bc. That page has an empty `<title>`, no H1 and no visible text, only `div#cs-root` and scripts.
   - A rendered read could make it a `shared_or_parent_route` / `parent` line with `ats_provider` "Cornerstone OnDemand". Its final URL differs from the boston-college record's https://www.bc.edu/jobs.

## Reused sources: current and widened reuse lines

Every cited URL is already in `dataset/sources.json` at the base. I compared after normalising scheme, `www.` and the trailing slash; each URL matches exactly one ID. To accept a line, widen its source's `reuse` exactly as shown. Every existing exclusion is kept. The wording follows the form already applied to org-home-bc-carroll and org-home-harvard-scrb.

These IDs also appear in batches 84, 89, 89f and 94, where they were first registered or reused for descriptions. Their text at the base is the "current" text quoted below. No other batch folder proposes a reuse change for them. Batch 93b's review notes name org-page-mit-sloan-home only as a non-matching URL.

| Source ID | Record | Current reuse | Widened reuse |
|---|---|---|---|
| org-page-mit-sloan-home | mit-sloan | Name, link, the unit's city and state, and a short paraphrased self-description (page meta description) only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-home-mit-sloan-applied-economics | mit-sloan-applied-economics | Name, link and a short paraphrased self-description (page meta description) only; no other page text. | Name, link, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no other page text. |
| org-home-mit-sloan-gem | mit-sloan-gem | same as above | same as above |
| org-page-mit-sloan-it-about | mit-sloan-it | Name, link and a short paraphrased self-description (About Us page opening paragraph) only; no other page text. | Name, link, a short paraphrased self-description (About Us page opening paragraph), and a public navigation link to a recruiting page named in the locator only; no other page text. |
| org-page-mit-sloan-ties-about | mit-sloan-ties | same as mit-sloan-it | same as mit-sloan-it |
| org-page-mit-sloan-wos-about | mit-sloan-wos | same as mit-sloan-it | same as mit-sloan-it |
| org-home-bc-carroll-bls | bc-carroll-bls | Name, link and a short paraphrased self-description (page meta description) only; no other page text. | Name, link, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no other page text. |
| org-home-bc-carroll-mo | bc-carroll-mo | same as bc-carroll-bls | same as bc-carroll-bls |
| org-page-dana-farber-cancer-biology-home | dana-farber-cancer-biology | Name, link and a short paraphrased self-description (homepage paragraph named in the locator) only; no other page text. | Name, link, a short paraphrased self-description (homepage paragraph named in the locator), and a public navigation link to a recruiting page named in the locator only; no other page text. |

The same replacements as JSON:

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

## New sources

None. The three route targets (https://mitsloan.mit.edu/work-mit-sloan, the Carroll Faculty Openings page and https://careers.dana-farber.org/) are not cited as sources; they appear only inside locators. None of them is registered in `dataset/sources.json`.

## Hold counts by reason

| Reason | Count | Records |
|---|---|---|
| needs browser rendering: the parent-chrome target is an empty JavaScript shell (Cornerstone careersite); the unit's own "Job Openings" page is student-only | 1 | bc-computer-science |

## Needs browser rendering

- https://bc.csod.com/ux/ats/careersite/2/home?c=bc (bc-computer-science). This is the final URL of "Jobs at BC", https://www.bc.edu/content/bc-web/resources/jobs-r.html.

## Fetch log (2026-12-21, UTC)

There were 15 requests and all answered HTTP 200. One had three redirects: jobs-r.html → `bc.csod.com/ats/careersite/search.aspx?site=1&c=bc` → `site=2` → `/ux/ats/careersite/2/home?c=bc`, all 302s. There were no 403s, 429s, challenge pages, CAPTCHAs, login walls, timeouts or TLS errors, and no host was stopped.

| Fetched (UTC) | Key | URL | HTTP | Redirects → final URL | sha256 (16) |
|---|---|---|---|---|---|
| 05:33:43 | sloan-home | https://mitsloan.mit.edu/ | 200 | 0 | `0dfe88772357332c` |
| 05:33:45 | t-sloan-work | https://mitsloan.mit.edu/work-mit-sloan | 200 | 0 | `5cae17f7da53aa7c` |
| 05:34:02 | ae-about | https://mitsloan.mit.edu/faculty/academic-groups/applied-economics/about-applied-economics | 200 | 0 | `a1ee850e3b27e73d` |
| 05:34:03 | gem-about | https://mitsloan.mit.edu/faculty/academic-groups/global-economics-management/about-us | 200 | 0 | `6fb3a22cdae6bcc9` |
| 05:34:05 | it-about | https://mitsloan.mit.edu/faculty/academic-groups/information-technology/about-us | 200 | 0 | `9f5cdd6f799ddebc` |
| 05:34:06 | ties-about | https://mitsloan.mit.edu/faculty/academic-groups/ties/about-us | 200 | 0 | `79f16331f392b91f` |
| 05:34:08 | wos-about | https://mitsloan.mit.edu/faculty/academic-groups/work-and-organization-studies/about-us | 200 | 0 | `1cf09c2ff3ad65eb` |
| 05:34:15 | bls-home | https://www.bc.edu/content/bc-web/schools/carroll-school/academic-departments/business-law-and-society.html | 200 | 0 | `50e21df193acf88d` |
| 05:34:17 | mo-home | https://www.bc.edu/content/bc-web/schools/carroll-school/academic-departments/Management-and-Organization.html | 200 | 0 | `47048a727ff5c02b` |
| 05:34:32 | t-carroll-jobs | https://www.bc.edu/content/bc-web/schools/carroll-school/faculty-research/jobs.html | 200 | 0 | `772342e3a3d44eaa` |
| 05:34:36 | cs-home | https://www.bc.edu/content/bc-web/schools/morrissey/departments/computer-science.html | 200 | 0 | `f23363d1dc245ae0` |
| 05:34:48 | cs-jobopenings | https://www.bc.edu/content/bc-web/schools/morrissey/departments/computer-science/about/job-openings.html | 200 | 0 | `6825be205094268f` |
| 05:34:49 | t-bc-jobs-r | https://www.bc.edu/content/bc-web/resources/jobs-r.html | 200 | 3 → https://bc.csod.com/ux/ats/careersite/2/home?c=bc | `22d9df172df77cc3` |
| 05:35:07 | dfci-cb | https://www.dana-farber.org/research/departments-centers/cancer-biology | 200 | 0 | `173e735f29eaa3b2` |
| 05:35:11 | t-dfci-careers | https://careers.dana-farber.org/ | 200 | 0 | `66a104b9cd371ad5` |

**Hashes compared with earlier passes.** These pages match the hashes that batch 112 recorded on 2026-12-20:
- bls-home;
- mo-home;
- cs-home;
- cs-jobopenings.

**Requests per unit.**
- **Shared targets, fetched once each:** t-sloan-work serves the six MIT Sloan lines, t-carroll-jobs the two Carroll lines.
- **mit-sloan:** 2 (homepage and target).
- **The five Sloan groups:** 1 each, plus the shared target.
- **bc-carroll-bls and bc-carroll-mo:** 1 each, plus the shared target.
- **bc-computer-science:** 3. The last of these followed three redirects to bc.csod.com.
- **dana-farber-cancer-biology:** 2.

**Hosts.**
- Contacted: mitsloan.mit.edu, www.bc.edu, bc.csod.com (by redirect only), www.dana-farber.org and careers.dana-farber.org.
- Not contacted: hr.mit.edu, the Dana-Farber Workday hosts, sec.gov and every excluded host.

## Rights and privacy

- Page copies are kept only in the session scratch folder; only sha256 prefixes are recorded here.
- The reuse basis ("public navigation link to a recruiting page named in the locator only") fits what is taken.
- No person's name, room, phone number or email appears in locators, reasons or these notes.
- No job title, count or other vacancy detail is recorded. Target pages are described only by title, H1 and the kind of section.
