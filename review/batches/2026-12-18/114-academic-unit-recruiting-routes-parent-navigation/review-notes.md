# Review notes: batch 114 (academic-unit recruiting routes from parent site-wide navigation: Harvard SEAS departments, Radcliffe Institute; Harvard Chan departments held)

Reviewer: independent reviewer agent (reviewer-114), 2026-12-21. Branch `dataset/2026-12-18-reviewed-batches-2`, HEAD `b3f29218a13f7f84a579d5d27f245e9af276d9c0`, which equals the batch's base_commit. I wrote only `verdicts.jsonl` and this file in the repository. I changed no record, no `dataset/sources.json`, no script and no git state.

## Summary

- **8 lines: 8 accepted.** None rejected, none needs more evidence, none conflicts.
  - **7 SEAS departments** (applied-math, applied-physics, bioengineering, cs, ece, ese, msme): `shared_or_parent_route` / `parent` to https://seas.harvard.edu/about-us/employment-jobs. The link "Employment & Jobs" sits in the Harvard SEAS site-wide off-canvas "Shortcuts" menu on every department page. The target is a standing school recruiting landing page, titled and headed "Employment & Jobs".
  - **harvard-radcliffe**: `official_careers_page` / `employer` to https://www.radcliffe.harvard.edu/radcliffe-careers. The link "Careers" is in the Institute's own site footer. The target's title and H1 name the unit ("Radcliffe Careers").
- **No field changes.** Route items, scopes and locators are right as proposed.
- **Sources.** No new sources. All 8 cited pages are registered `website_url` sources. None of their current reuse lines covers a navigation link, so each needs the widening below. The proposer's widened texts keep every existing exclusion and match the house wording already used in `dataset/sources.json` (for example `org-page-harvard-hsph-biostatistics-home`). I adopt them unchanged.
- **Held lines.** I spot-checked 4 of the 7 held Harvard Chan lines (environmental-health, epidemiology, iid, nutrition) and the shared HR target. I also read the IID "Postdoctoral Training" page, because that hold partly rests on a link-text judgement. All 4 holds are right.
- **Refusals:** none. No 403, 429, challenge page, CAPTCHA or login wall on any host.

## Method

- **Reading.**
  - I read the reviewer brief and the proposer brief ("What is new", "Acceptance rules", "Fetching").
  - I read batch 111's `review-notes.md` and `verdicts.jsonl`, including the `northeastern-bouve` rejection (an HR office page is not a recruiting target).
  - I read the `recruiting_routes` item for `academic_unit` in `dataset/record.schema.json`.
  - I read this batch's proposals.jsonl, new-sources.json, reused-sources.json, held.json and notes.md, and the targets file for batch 114.
  - I did not open any `prop-*` folder or any other reviewer's folder.
- **Records.** For all 8 lines I read the record at base `b3f29218` with `git show`:
  - `organization_id` equals `record_id`; `recruiting_routes` is `[]` and `value_status.recruiting_routes` is `not_researched`, matching `current_status` and `current_value`.
  - `website_url` equals the cited page.
  - `git diff --stat b3f29218 -- dataset/` is empty.
  - The parent record `harvard-seas` already has the verified `official_careers_page` route https://seas.harvard.edu/about-us/employment-jobs, the same URL as the 7 SEAS lines, so there is no difference to report.
  - `python3 scripts/check_proposals.py .../proposals.jsonl` prints "8 candidate lines pass format checks."
- **Sources.** I checked the base `dataset/sources.json` (1,708 entries), normalising scheme, `www.` and trailing slash.
  - Each cited URL maps to exactly one registered id, the one in `reused-sources.json`.
  - No pending batch folder under `review/batches/2026-12-18/` other than this one lists these ids in a `reused-sources.json` or `new-sources.json` with a pending change. Batches 84, 89 and 94 mention them, but their text is already applied in `dataset/sources.json`.
- **Fetching.**
  - 16 GET requests with `curl -L` (max 10 redirects, 30 s timeout), one at a time, with a 1.5 s pause before each.
  - Each request carried a generic desktop Chrome User-Agent and only Accept and Accept-Language headers. No contact details were sent.
  - A wrapper refused the brief's excluded hosts and would have stopped a host on its first 403 or 429. None occurred, and no page held challenge or CAPTCHA markers.
  - Hosts contacted: seas.harvard.edu, www.radcliffe.harvard.edu and hsph.harvard.edu, the three hosts this batch needs.
  - Not contacted: hr.harvard.edu (excluded), careers.harvard.edu, academicpositions.harvard.edu, sjobs.brassring.com, sec.gov and every other host.
  - Each shared target was fetched once: the SEAS page for all 7 SEAS lines and the Harvard Chan HR page for all held lines.
  - No browser, no login, no form, nothing accepted.
- **Parsing.**
  - Pages are saved in `<scratch>/reviewer-114/pages/`, with the log in `<scratch>/reviewer-114/fetchlog.tsv`.
  - They were parsed with `python3 -I` and standard-library HTMLParser scripts kept in a separate `scripts/` folder.
  - For each anchor the scripts read the text, the raw and resolved href, and the landmark chain (header, nav, main, aside, footer, section, ids, classes, roles, aria-labels).
  - To test whether a block is shared chrome, I hashed its markup after whitespace normalisation on every page read:
    - The SEAS `nav#block-shortcuts` block is identical on all 7 department pages and on the target (`f16eb5e97a0e`).
    - The Harvard Chan `ul#menu-footer-primary` is identical on the 4 department pages read (`b2c69d04d664`). On the HR page it has the same labels and hrefs; only "Jobs" carries `current-menu-item` and `aria-current="page"` there.
- **No vacancy details.** I grepped every batch file for counts of positions, job titles, deadlines, salaries and contact details, and found none. My verdicts and these notes describe target pages only by title, H1 and kind of section.

## Fetch log (2026-12-21, UTC)

Keys: `t-*` are route targets, and `h-*` are held spot-checks. Every request answered HTTP 200 with 0 redirects; the final URL equals the requested URL.

| Fetched (UTC) | Key | URL | HTTP | Redirects | sha256 (16) | Same as proposer's? |
|---|---|---|---|---|---|---|
| 05:41:34 | seas-applied-math | https://seas.harvard.edu/applied-mathematics | 200 | 0 | `3587b149144ec398` | yes |
| 05:41:35 | seas-applied-physics | https://seas.harvard.edu/applied-physics | 200 | 0 | `b87abf023b84ca3e` | yes |
| 05:41:37 | seas-bioengineering | https://seas.harvard.edu/bioengineering | 200 | 0 | `302b079a622e507c` | yes |
| 05:41:39 | seas-cs | https://seas.harvard.edu/computer-science | 200 | 0 | `0f59068c14ccd839` | yes |
| 05:41:40 | seas-ece | https://seas.harvard.edu/electrical-computer-engineering | 200 | 0 | `4c3ef542af1c9b96` | yes |
| 05:41:42 | seas-ese | https://seas.harvard.edu/environmental-science-engineering | 200 | 0 | `fb16edaa26e6fbdd` | yes |
| 05:41:44 | seas-msme | https://seas.harvard.edu/materials-science-mechanical-engineering | 200 | 0 | `ae01cd5dcc9e9b68` | yes |
| 05:41:46 | t-seas-employment | https://seas.harvard.edu/about-us/employment-jobs | 200 | 0 | `572ccfd2b8c6d1ae` | yes |
| 05:41:49 | radcliffe-home | https://www.radcliffe.harvard.edu/ | 200 | 0 | `495d22c5f57ddb70` | yes |
| 05:41:51 | t-radcliffe-careers | https://www.radcliffe.harvard.edu/radcliffe-careers | 200 | 0 | `b4ccc1f5bd4de8b5` | yes |
| 05:41:55 | h-hsph-eh | https://hsph.harvard.edu/department/environmental-health/ | 200 | 0 | `6229f62d8bf6150d` | yes |
| 05:41:57 | t-hsph-hr | https://hsph.harvard.edu/office/human-resources/ | 200 | 0 | `f2fc5e40790fd447` | yes |
| 05:41:59 | h-hsph-epi | https://hsph.harvard.edu/department/epidemiology/ | 200 | 0 | `2f3fbeed059794cb` | yes |
| 05:42:00 | h-hsph-iid | https://hsph.harvard.edu/department/immunology-infectious-diseases/ | 200 | 0 | `f7b93d86ef23e86b` | yes |
| 05:42:02 | h-hsph-nutrition | https://hsph.harvard.edu/department/nutrition/ | 200 | 0 | `69d8eeff2e73dd03` | yes |
| 05:43:18 | h-hsph-iid-postdoc | https://hsph.harvard.edu/department/immunology-infectious-diseases/postdoctoral-training/ | 200 | 0 | `cf4b6a908d20e0ab` | not fetched by the proposer (batch 108 read it) |

Every page the proposer also fetched gave the same sha256 prefix, so I read the same bytes the proposer cites.

## Tally

| Verdict | Lines |
|---|---|
| accepted | 8 (7 SEAS departments, harvard-radcliffe) |
| rejected | 0 |
| needs_more_evidence | 0 |
| conflict | 0 |

By route type: 7 of 7 `shared_or_parent_route` / `parent` lines accepted; 1 of 1 `official_careers_page` / `employer` line accepted.

## Per-line findings

### The seven SEAS departments: accepted

Lines: harvard-seas-applied-math, harvard-seas-applied-physics, harvard-seas-bioengineering, harvard-seas-cs, harvard-seas-ece, harvard-seas-ese, harvard-seas-msme.

- **The link is on each unit's own page.**
  - Each department's `website_url` page contains exactly one anchor to `employment-jobs`. Its text is "Employment & Jobs" and its raw href is `//seas.harvard.edu/about-us/employment-jobs`.
  - Landmark chain: `div#inner-wrap > aside#left-off-canvas-menu[role=complementary] > div#off-canvas-menu__right > nav#block-shortcuts[role=navigation]` (with a visually hidden `h2` "Shortcuts") `> ul.menu > li > a`.
  - The header toggle `a.header__menu-toggle[data-toggle="left-off-canvas-menu"]`, labelled "Menu", opens that aside.
- **The locator names the chrome's owner truthfully.**
  - The Shortcuts block (Employment & Jobs, Visit Us, Make a Gift) is identical on all 7 department pages and on the target, so it is Harvard SEAS site-wide chrome.
  - The locators call it that, not the department's own navigation.
  - The link words say employment and jobs, so they pass rule 1.
- **There is no better unit-level link.**
  - The departments' local navigation (`div#block-seasgroupmenu` in `main`), their page bodies and the SEAS footer have no jobs, careers, employment, positions or openings link.
  - "Industry Partners & Recruiters" in the off-canvas "Information For" menu goes to the SEAS industry-research office, a page for companies.
  - Computer Science's local-nav "Careers" link goes to an undergraduate-programme careers page for students. The proposer was right not to use it.
- **The target qualifies.**
  - https://seas.harvard.edu/about-us/employment-jobs answers HTTP 200 with no redirect, and its canonical URL is itself.
  - Title: "Employment & Jobs | Harvard John A. Paulson School of Engineering and Applied Sciences Employment & Jobs | Harvard SEAS". H1: "Employment & Jobs".
  - Body:
    - H2 "Positions at SEAS", with one link to the university's academic positions site and one to its staff job site, plus an equal-opportunity statement;
    - H2 "Student Recruitment", which tells companies to work with the college career office.
  - It is a standing school recruiting landing page. It has no office mission, team, benefits or hiring-manager content, so it is not an HR office page in the sense of batch 111's `northeastern-bouve` rejection.
- **Fields.**
  - `shared_or_parent_route` / `parent` is right: it is the parent school's page, reached from the parent's chrome.
  - `ats_provider` null and `board_key` null are right, because seas.harvard.edu is not an applicant-tracking host. The onward sites were not fetched and are not claimed.
  - `verified_on` 2026-12-21, `verified`, and `geography_scope` [] match house style.
  - The scope says what kind of page it is, whose it is and that it covers the whole school, and ends "Current vacancies not verified."
- **Locators** are accurate, let a third person find the link, and name no person, room, phone or email. I keep them unchanged.

### harvard-radcliffe: accepted (own-footer case)

- **The link is in the unit's own footer.**
  - On https://www.radcliffe.harvard.edu/, the anchor "Careers" (href https://www.radcliffe.harvard.edu/radcliffe-careers) is in `div#a17 > footer.g-footer > div.g-footer__middle > div.g-row > div.g-footer__col > ul.g-footer__nav > li > a`.
  - The list reads Give Now, Contact, Visit, Careers, Housing, then Site Map, two accessibility links, Harvard University, a copyright link and Policies.
  - This is the Institute's own site footer on its own host, which is the case the owner's decision names. It is not Harvard-wide chrome.
  - It is the only reference to the page in the homepage HTML. The header "Opportunities" menu holds only For Students, For Researchers and For Educators.
- **The target qualifies.**
  - https://www.radcliffe.harvard.edu/radcliffe-careers answers HTTP 200 with no redirect, and its canonical URL is itself.
  - Title: "Radcliffe Careers | Radcliffe Institute for Advanced Study at Harvard University". H1: "Radcliffe Careers". Both name the unit.
  - Body:
    - an invitation to consider working at the Institute;
    - buttons to view open positions and to search jobs on the Harvard Careers website, with instructions for finding the Institute's roles there;
    - a link to the university's page on benefits;
    - one block on a research programme for Harvard College students, which the scope does not claim.
  - It is the unit's standing careers page. It is not an HR office page, a student page or a single search.
- **Fields.**
  - `official_careers_page` / `employer` is right.
  - `ats_provider` null is right, because the route is on the unit's own host.
  - The scope "Unit's own careers page, linked from the unit's site footer; points applicants to the university's careers website. Current vacancies not verified." is accurate.
- **Locator.** Accurate. It does not copy the street address in the same footer. I keep it unchanged.

## Held spot-checks (4 of 7, all on the judgement calls)

The seven holds share one ground: the Harvard Chan School site-wide footer link "Jobs" goes to the school's HR office page. Three of them add a second judgement about a department's own programme link. I read the shared HR target, and four department pages chosen for those judgements.

**Shared target.** https://hsph.harvard.edu/office/human-resources/ (05:41:57 UTC, `f2fc5e40790fd447`).
- Title "Human Resources | Harvard T.H. Chan School of Public Health", H1 "Human Resources".
- Content:
  - under the H1, buttons "Apply for Jobs" (to hr.harvard.edu, an excluded host, not contacted) and "HR Intranet";
  - an office mission paragraph about partnering with the school on recruiting, managing, compensating and developing staff;
  - an office contact block (not copied);
  - a subpages menu: Home, About Us, Apply for Jobs, Benefits and Perks, Employment Verification;
  - an H2 on the school's commitment of service to its employees;
  - a degree-programmes promotion block.
- This is the same kind of page as the Bouvé HR page that batch 111 rejected: an office page whose only recruiting element is a button onward. The brief names this case as staying held, even though the footer labels the page "Jobs" and the footer on the HR page marks "Jobs" as the current page.

| Held line | Proposer's reason (short) | Reviewer read (2026-12-21) | Hold right? |
|---|---|---|---|
| harvard-hsph-environmental-health | Footer "Jobs" goes to the HR office page; body links are fellowship and residency training programmes | https://hsph.harvard.edu/department/environmental-health/ (`6229f62d8bf6150d`, same as the proposer's). "Jobs" is in `footer#footer.site__footer[role=contentinfo] > ul#menu-footer-primary` and goes to the HR page above. In `main`, "Programs & Fellowships" is an in-page anchor, and "JPB Environmental Health Fellowship Program" and "Occupational and Environmental Medicine Residency Program" go to the school's fellowship-programme pages: training programmes for applicants. In the school header, "Career Development" (Student Life) and "Fellowships and Special Programs" (Degrees & Programs) are student or study pages. | Yes |
| harvard-hsph-epidemiology | Footer "Jobs" goes to the HR page; "T32 Funding Opportunities" is a training-grant programme | https://hsph.harvard.edu/department/epidemiology/ (`2f3fbeed059794cb`, same). The footer is the same. "T32 Funding Opportunities" sits in the department's own subpages menu (`nav.wp-block-hsph-subpages-menu[aria-label="Subpages"]`). Its words do not say jobs, careers, employment, positions or openings, so it fails rule 1 whatever the target. A T32 is a training grant. | Yes |
| harvard-hsph-iid | Footer "Jobs" goes to the HR page; "Postdoctoral Training" fails rule 1's wording test | https://hsph.harvard.edu/department/immunology-infectious-diseases/ (`f7b93d86ef23e86b`, same). "Postdoctoral Training" is under "Training" in the department's own subpages menu. I also read its target (`cf4b6a908d20e0ab`): title "Postdoctoral Training \| Department of Immunology and Infectious Diseases \| Harvard T.H. Chan School of Public Health", H1 "Postdoctoral Training". The page tells prospective postdocs to contact lab heads directly, links the faculty and lab lists, and lists support resources for current postdocs (consortium, faculty affairs office, postdoc associations). It has no positions, openings or applicant route. So the link fails rule 1 on its words and its target would also fail rule 2. (Batch 111 accepted a "Postdoctoral Training" link for northeastern-cos only because that target was a postdoc recruiting page with a positions link. This one is not.) | Yes |
| harvard-hsph-nutrition | Footer "Jobs" goes to the HR page; "Fellowships" and the "Postdoctoral Training Grant" accordion link are a fellowship programme | https://hsph.harvard.edu/department/nutrition/ (`69d8eeff2e73dd03`, same). "Fellowships" is in the department's subpages menu. "Learn about the Postdoctoral Training Grant in Academic Nutrition" is in `main > section.wp-block-hsph-accordion`. Both go to the department's fellowships page (a training-grant programme), and neither link's words pass rule 1. | Yes |

Result: 4 of 4 holds are right. The proposer's lead stands for a later pass. The HR page's subpage https://hsph.harvard.edu/office/human-resources/applying-for-jobs/ ("Apply for Jobs") could serve only if the owner accepts a second hop through the parent's HR page. I did not fetch it.

## Locator overrides

```json
{}
```

## Source corrections

No new sources in this batch.

```json
{}
```

## Reused-source reuse replacements

Each "old" is the exact current reuse text in `dataset/sources.json` at base `b3f29218`. Each "new" keeps every existing exclusion and adds the navigation link, in the wording already used for other unit pages.

```json
{
  "org-page-harvard-seas-applied-math-home": {
    "old": "Name, link and a short paraphrased self-description (homepage paragraph named in the locator) only; no other page text.",
    "new": "Name, link, a short paraphrased self-description (homepage paragraph named in the locator), and a public navigation link to a recruiting page named in the locator only; no other page text."
  },
  "org-page-harvard-seas-applied-physics-home": {
    "old": "Name, link and a short paraphrased self-description (homepage paragraph named in the locator) only; no other page text.",
    "new": "Name, link, a short paraphrased self-description (homepage paragraph named in the locator), and a public navigation link to a recruiting page named in the locator only; no other page text."
  },
  "org-page-harvard-seas-bioengineering-home": {
    "old": "Name, link and a short paraphrased self-description (homepage paragraph named in the locator) only; no other page text.",
    "new": "Name, link, a short paraphrased self-description (homepage paragraph named in the locator), and a public navigation link to a recruiting page named in the locator only; no other page text."
  },
  "org-page-harvard-seas-cs-home": {
    "old": "Name, link and a short paraphrased self-description (homepage paragraph named in the locator) only; no other page text.",
    "new": "Name, link, a short paraphrased self-description (homepage paragraph named in the locator), and a public navigation link to a recruiting page named in the locator only; no other page text."
  },
  "org-page-harvard-seas-ece-home": {
    "old": "Name, link and a short paraphrased self-description (homepage paragraph named in the locator) only; no other page text.",
    "new": "Name, link, a short paraphrased self-description (homepage paragraph named in the locator), and a public navigation link to a recruiting page named in the locator only; no other page text."
  },
  "org-page-harvard-seas-ese-home": {
    "old": "Name, link and a short paraphrased self-description (homepage paragraph named in the locator) only; no other page text.",
    "new": "Name, link, a short paraphrased self-description (homepage paragraph named in the locator), and a public navigation link to a recruiting page named in the locator only; no other page text."
  },
  "org-page-harvard-seas-msme-home": {
    "old": "Name, link and a short paraphrased self-description (homepage paragraph named in the locator) only; no other page text.",
    "new": "Name, link, a short paraphrased self-description (homepage paragraph named in the locator), and a public navigation link to a recruiting page named in the locator only; no other page text."
  },
  "org-page-harvard-radcliffe-home": {
    "old": "Name, link, the unit's city and state, and a short paraphrased self-description (page meta description) only; no street address, room, other page text or contact details.",
    "new": "Name, link, the unit's city and state, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details."
  }
}
```

## Extra-evidence corrections

```json
{}
```
