# Review notes: batch 108 (academic-unit recruiting routes, second pass, Harvard units)

Reviewer: independent reviewer agent (reviewer-108), 2026-12-20. Repository HEAD `68d6de5b1c009d6dc1873dd16f93249957bdc006` (equals the batch's base_commit). Only `verdicts.jsonl` and this file were written in the repository. No record, `dataset/sources.json`, script or git state was changed.

## Summary

- **2 lines: 2 accepted.** None rejected, none needs more evidence, none conflicts.
  - `harvard-hls`: `official_careers_page` / `employer`, the HLS "Careers at Harvard Law School" page, reached from HLS's own main menu ("Staff Dashboard") and then a body card on the Staff Dashboard page.
  - `harvard-scrb`: `official_careers_page` / `employer`, the HSCRB "Career Opportunities" page, linked from the site's flyout main navigation.
- **Locators.** Both proposer locators are accurate; no overrides.
- **Sources.**
  - Add the 1 new source `unit-page-harvard-hls-staff-dashboard` as proposed (no correction).
  - Widen the 1 reused source `org-home-harvard-scrb` exactly as proposed.
- **Held items.** I spot-checked 7 of the 25 held lines. All 7 holds are right.

## Method

- **Reading.** The reviewer brief; the proposer brief's "Acceptance rules" and "Fetching" sections; batch 97's `review-notes.md` (the first-pass standard); this batch's proposals.jsonl, new-sources.json, reused-sources.json, held.json and notes.md. I did not open any `prop-*` folder or any other reviewer's folder.
- **Records.** For both lines, at the base commit and in the working tree: `organization_id` equals `record_id`; `recruiting_routes` is `[]`; `value_status.recruiting_routes` is `not_researched`, matching `current_status` and `current_value`. `git diff 68d6de5b` shows no change to either record file.
- **Fields.** Both route items have exactly the nine expected keys, `ats_provider` null, `board_key` null, `verified_on` "2026-12-20", `verification_status` "verified", `geography_scope` [], https `route_url` equal to the final URL, and scopes ending "Current vacancies not verified." `scripts/check_proposals.py` passes ("2 candidate lines pass format checks").
- **Sources.** URLs normalised for scheme, `www.` and trailing slash, against `dataset/sources.json` at the base and in the working tree (the working tree has uncommitted changes from another batch; neither copy differs for these URLs or IDs). Pending batches under `review/batches/2026-12-18/` were searched for the same URL and IDs.
- **Fetching.**
  - curl `-L` (max 10 redirects, 30 s timeout), generic desktop Chrome User-Agent, Accept and Accept-Language headers only; no contact details in any header.
  - One request at a time, at least 1.5 s after the previous response. 16 requests, all HTTP 200, no redirects, no 403/429, challenge page, CAPTCHA or login wall; no host was stopped.
  - Not contacted: every excluded host (www.math.harvard.edu, hms.harvard.edu, gsas.harvard.edu, www.fas.harvard.edu, postdoc.hms.harvard.edu, hr.harvard.edu, primarycare.hms.harvard.edu, sec.gov and the MIT, Tufts and Northeastern hosts on the list; the fetch script refuses them), and careers.harvard.edu (not needed for either line). No browser, no login, nothing submitted or accepted.
  - Pages were saved in my scratch folder and parsed with `python3 -I` and a standard-library HTMLParser script kept in a separate folder; for each candidate anchor it reports text, resolved href and the landmark chain (header, nav, main, aside, footer, with ids, classes, roles and aria-labels).
- **No vacancy details.** I checked every file in the batch for job titles, counts, vacancy details and personal names, emails, phones or rooms; none are recorded. The scopes describe page kinds and section headings only. These notes and the verdicts describe target pages only by title, H1 and kinds of section.

## Fetch log (2026-12-20, UTC)

Keys: `hls-*`, `scrb-*` are the proposed lines' linking pages and targets (`-t-`); `h-*` are held spot-checks; `x-*` is a comparison page.

| Fetched (UTC) | Key | URL | HTTP | Redirects | sha256 (16) |
|---|---|---|---|---|---|
| 21:21:06 | hls-home | https://hls.harvard.edu/ | 200 | 0 | `de8e7a7af25a222d` |
| 21:21:07 | hls-staffdash | https://hls.harvard.edu/staff-dashboard/ | 200 | 0 | `1d6b4d732cf0df73` |
| 21:21:09 | hls-t-careers | https://hls.harvard.edu/staff-dashboard/human-resources/careers-at-hls/ | 200 | 0 | `c6ff8b6402592b9c` |
| 21:21:47 | scrb-home | https://hscrb.harvard.edu/ | 200 | 0 | `6c24991e9fdd6018` |
| 21:21:50 | scrb-t-jobs | https://hscrb.harvard.edu/jobs/ | 200 | 0 | `2ed65177f61bb105` |
| 21:22:32 | h-radcliffe-home | https://www.radcliffe.harvard.edu/ | 200 | 0 | `aa0c05fbe9dfb7b0` |
| 21:22:34 | h-radcliffe-t-careers | https://www.radcliffe.harvard.edu/radcliffe-careers | 200 | 0 | `c65fb4e11d65c51e` |
| 21:22:41 | h-iid-home | https://hsph.harvard.edu/department/immunology-infectious-diseases/ | 200 | 0 | `f7b93d86ef23e86b` |
| 21:22:42 | h-iid-postdoc | https://hsph.harvard.edu/department/immunology-infectious-diseases/postdoctoral-training/ | 200 | 0 | `cf4b6a908d20e0ab` |
| 21:22:52 | h-micro-home | https://micro.hms.harvard.edu/ | 200 | 0 | `75322e4a0cd10a5e` |
| 21:22:54 | h-micro-researchpositions | https://micro.hms.harvard.edu/academics/research-positions | 200 | 0 | `fdb15e3ea4b60a2d` |
| 21:23:02 | h-eps-t-employment | https://eps.harvard.edu/about/employment-opportunities/ | 200 | 0 | `c7c053b055077382` |
| 21:23:08 | h-seas-cs | https://seas.harvard.edu/computer-science | 200 | 0 | `0f59068c14ccd839` |
| 21:23:10 | h-genetics-home | https://genetics.hms.harvard.edu/ | 200 | 0 | `6c9a4b8be44a46d8` |
| 21:23:19 | x-seas-home | https://seas.harvard.edu/ | 200 | 0 | `b7f2a8755d7380ef` |
| 21:23:21 | h-gov-home | https://www.gov.harvard.edu/ | 200 | 0 | `34fa686bbd3b158b` |

sha256 comparison with the proposer's log: the three HLS pages, the Radcliffe pages, the HSPH IID pages, the EPS employment page, the SEAS CS page and the Government homepage are byte-identical to the proposer's fetches. The two HSCRB pages differ because each embeds a per-minute asset version string (`ver=YYYYMMDDHHMM`; my copies carry `ver=202612202121`), so I compared the cited link and its position instead; both are unchanged. The HMS Microbiology homepage and Research Positions page and the HMS Genetics homepage also differ in bytes (dynamic Drupal content); the links and page content checked are as the proposer and batch 97 describe.

## Per-line findings

### harvard-hls: accepted

- **Is this the school's own navigation?** Yes. Harvard Law School is the unit; Harvard University is the parent. `nav#menu` on hls.harvard.edu is HLS's own main menu, so it is the unit's navigation, not parent chrome (the same reasoning batch 97 applied to the GSD's own header and footer).
  - Homepage `nav#menu[aria-labelledby=menu-label] > … > ul.menu__top-links-list > li.menu__item--top-link`: link "Staff Dashboard" to https://hls.harvard.edu/staff-dashboard/.
  - The homepage body also links the same page: `main#content > … > div.home-explore > ul.home-explore__links`, link "For Staff".
- **Does the Staff Dashboard path lead to the school's standing careers page?** Yes.
  - The Staff Dashboard is a public HLS page (HTTP 200; no login wall; a few of its outbound cards point to Harvard systems that need HarvardKey, but the page itself does not).
  - Its body (`main#content > div.waypoint-page__body > div.waypoint-page__grid-links`), under the H2 "Explore Resources for HLS Staff", has the card "Careers at HLS" (an `h3` inside the anchor) to https://hls.harvard.edu/staff-dashboard/human-resources/careers-at-hls/. This is body content of the unit's own page, not a footer.
  - The target answers HTTP 200 with no redirect; title 'Careers at Harvard Law School - Harvard Law School | Harvard Law School', H1 'Careers at Harvard Law School'. It is a public standing careers page addressed to people looking to work at HLS. Its body button "Current Job Openings" goes to the university careers site (https://careers.harvard.edu/jobs-hls), and its sub-pages cover the interview process and career mobility for internal candidates. It is not a student career page, a single posting or a dated search.
  - The same target is linked as "Work at HLS" in the HLS footer (`footer.footer > div.footer__primary > … ul.footer__menu-list`) on every HLS page I fetched. The footer alone would not qualify under this pass's rules, but it confirms that the page is the school's standing careers page and not an internal-only HR page.
  - The homepage menu items "Private Sector Jobs" (Symplicity student portal) and "Public Sector Jobs" are student job resources, as the proposer says.
- **Classification.** `official_careers_page` / `employer`, `ats_provider` null. The target's own host is hls.harvard.edu, not an ATS. The scope ("Unit's own careers page (under Human Resources), which sends applicants to the university careers site for current openings") is accurate and does not claim faculty coverage, which the page does not state.
- **Two clicks.** Batch 97 accepted two-click paths whose first step is in the unit's own navigation and cited the second page; this line follows that form.
- **Source.** `unit-page-harvard-hls-staff-dashboard`: the ID is unused; the URL https://hls.harvard.edu/staff-dashboard/ is not registered (only the homepage, `org-page-harvard-hls-home`, and the About page are); no pending batch lists it. The title "Harvard Law School (Harvard University): Staff Dashboard page" is accurate, plain and in house style. The reuse line covers a navigation link.

### harvard-scrb: accepted

- **Is the flyout the unit's own navigation rather than a footer?** Yes.
  - hscrb.harvard.edu is the department's own site. Its header (`header.bc-c-site-header[role=banner]`) holds only the logo, "Search" and a "Menu" link (`a.js-trigger-flyout`, href `#mainmenu`). That link opens `aside.bc-c-flyout-wrapper > div.bc-c-flyout-container > nav.bc-c-flyout-nav[role=navigation][aria-label="Site Navigation"]`, the site's only main navigation.
  - The flyout's primary list has the department's own groups About, Faculty and Research, Education and Training and Resources. The secondary list (`ul.bc-c-flyout-nav__mainmenu--secondary`) follows, with "News and Stories", "Career Opportunities" to https://hscrb.harvard.edu/jobs/, and "Contact".
  - The separate footer (`footer.bc-c-site-footer > … ul.bc-c-footer-nav`) repeats "Career Opportunities"; the flyout link is not a footer link.
  - Contrast the SEAS departments (held): their off-canvas "Shortcuts" block (`aside#left-off-canvas-menu > nav#block-shortcuts`) is SEAS-school chrome, identical on the SEAS homepage and the CS department page (checked today), so it is the parent's navigation.
- **Target.** HTTP 200, no redirect; title 'Career Opportunities | HSCRB', H1 'Career Opportunities'. It is the unit's standing positions page, with sections headed for faculty and academic appointments, graduate and postdoctoral training, postdoctoral opportunities, research assistants and administrative/lab-based staff positions. It is public and not a single posting.
- **"Join the HSCRB Faculty".** This link in the flyout's "Faculty and Research" group goes to a page whose URL names one dated search, so the proposer was right not to use it.
- **Classification.** `official_careers_page` / `employer`, `ats_provider` null. Scope is accurate and names section kinds only.
- **Source.** `org-home-harvard-scrb` is registered with exactly this URL. Its current reuse line matches the proposer's notes and must be widened (below). No other pending batch cites or widens it; batch 104 read but did not cite it.
- **Minor note on the proposer's notes.md** (not a locator issue): it says the flyout is "opened by the header 'Navigation Menu Toggle'". "Navigation Menu Toggle" is actually the aria-label of the close button inside the flyout; the header control that opens it is the "Menu" link. The published locator does not mention the toggle, so no override is needed.

## Held spot-checks (7 of 25)

| Held line | Proposer's reason (short) | Reviewer read (2026-12-20) | Hold right? |
|---|---|---|---|
| harvard-radcliffe | only link is in the unit's own footer | On the homepage and the careers page, "Careers" to https://www.radcliffe.harvard.edu/radcliffe-careers is only in `footer.g-footer > … ul.g-footer__nav`. The header navigation (desktop and mobile `nav.g-nav__primary`) has "Opportunities" with For Students / For Researchers / For Educators only; there is no hamburger or flyout menu carrying "Careers". The target (HTTP 200, H1 'Radcliffe Careers') is the unit's own careers page, whose body links point to the university careers site. | Yes, under this pass's footer rule. Strong lead: `official_careers_page` / `employer` if the owner accepts a unit's own footer. |
| harvard-hsph-iid | footer-only school link; Postdoctoral Training page borderline | The only jobs link is "Jobs" in the Harvard Chan site-wide `footer#footer.site__footer`. "Postdoctoral Training" in the department's own `nav.wp-block-hsph-subpages-menu` (under Training) is a training-information page: one standing sentence telling prospective postdocs to contact a lab head, then resources for postdocs. Its title and H1 say training, not positions or employment, and it lists no positions or application location. | Yes. A reasonable judgement; it is not a positions page. |
| harvard-hms-microbiology | student-facing link only | Main navigation (header megamenu under Academics, mobile menu and sidebar) "Research Positions" goes to a page (H1 'Research Positions') whose only content points life-sciences graduate students to the HMS Program in Graduate Education career navigator. That is a student career resource, not the unit's positions page. | Yes |
| harvard-eps | target is fellowships plus undergraduate employment | The "Employment Opportunities" page is byte-identical to batch 97's copy (`c7c053b055077382`). Its sections are postdoctoral fellowship programmes and undergraduate student employment; no faculty or staff positions section. | Yes (batch 97's rejection still applies) |
| harvard-seas-cs | parent-school navigation only | "Employment & Jobs" to https://seas.harvard.edu/about-us/employment-jobs is only in `aside#left-off-canvas-menu > nav#block-shortcuts`. The text of that Shortcuts block is identical on the SEAS homepage, so it is SEAS-wide chrome. The department's local-nav "Careers" link goes to the undergraduate programme's careers page. | Yes. Lead: `shared_or_parent_route` if school-wide navigation is accepted. |
| harvard-hms-genetics | candidate target on an excluded host | "Postdoctoral Positions at HMS" to https://postdoc.hms.harvard.edu/postdocopps sits in the department's own main navigation (header megamenu under Resources, and the mobile menu). The host is excluded, so the target cannot be checked. | Yes. Lead: `shared_or_parent_route` / `parent` if a later pass can reach that host. |
| harvard-government | no recruiting link | The homepage main navigation (`nav#navbar-main`), mobile menu, body and footer have no jobs, careers, employment or positions link. "Job Market Candidates" (navigation under Graduate, and a body button) is the PhD placement page. | Yes |

Result: 7 of 7 holds are right. The other 18 holds rest on the same patterns (Harvard Chan footer, SEAS Shortcuts, no link found, excluded host) and match batch 97's findings.

## Locator overrides

```json
{}
```

## Source corrections

```json
{}
```

## Reused-source reuse replacements

```json
{
 "org-home-harvard-scrb": {
  "old": "Name, link and a short paraphrased self-description (page meta description) only; no other page text.",
  "new": "Name, link, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no other page text."
 }
}
```

## Extra-evidence corrections

```json
{}
```

## Rights and privacy

- All pages are third-party sites with no stated open licence. Copies were kept only in my session scratch folder; only sha256 prefixes are recorded here.
- The reuse basis ("public navigation link to a recruiting page named in the locator only") fits what is taken.
- No contact details, personal names, job titles, counts or other vacancy details are recorded in the verdicts or these notes.
