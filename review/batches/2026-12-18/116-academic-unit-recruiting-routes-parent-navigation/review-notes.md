# Review notes: batch 116 (academic-unit recruiting routes from parent site-wide navigation: Northeastern College of Science departments, Northeastern Policy School, BU Questrom departments)

Reviewer: independent reviewer agent (reviewer-116), 2026-12-21. Branch `dataset/2026-12-18-reviewed-batches-2`, HEAD `b3f29218a13f7f84a579d5d27f245e9af276d9c0`, which equals the batch's base_commit. In the repository I wrote only `verdicts.jsonl` and this file. I changed no record, no `dataset/sources.json`, no script and no git state.

## Summary

- **6 lines: 6 accepted.** None rejected, none needs more evidence, none conflicts.
- **5 College of Science departments accepted** (northeastern-biology, northeastern-chemistry, northeastern-mes, northeastern-physics, northeastern-psychology).
  - Each department page carries the College of Science site-wide header. Under the "Research" menu button it links "Postdoctoral Training" to the college's postdoctoral page.
  - I judged the target myself under rule 2. It is the college's standing recruiting landing page for postdoctoral researchers, who are employees. It is not a fellowship or training-grant programme.
  - The link text names a kind of position, so it passes rule 1 under the orchestrator clarification in notes.md.
  - The scope already says "postdoctoral roles only". No field changes.
- **northeastern-policyschool accepted.**
  - The school page carries the CSSH college-wide "Explore CSSH" dialog. Under the "People" header it links "Faculty Hiring" to the CSSH faculty hiring page.
  - The target is the college's standing faculty recruiting page that sends applicants to its openings. It is not an HR office page.
- **Sources.**
  - No new sources.
  - The 6 reused sources are the units' own registered `website_url` pages. Each needs its `reuse` widened. The proposer's replacements are exact and keep every existing exclusion, and I adopt them unchanged (see "Reused-source reuse replacements").
- **Held lines.** I spot-checked 3 of the 5 Questrom holds: bu-questrom-is, bu-questrom-mppl and bu-questrom-si. All 3 holds are right.
- **No vacancy details.** No batch file records a job title, a count or a vacancy detail. No locator or reason names a person or gives a room, phone or email. My verdicts and these notes describe target pages only by title, H1 and kind of section.

## Method

- **Reading.**
  - I read the reviewer brief and the proposer brief: "What is new", "Acceptance rules" and "Fetching".
  - I read batch 111's `review-notes.md` and `verdicts.jsonl` for the standard, including the `northeastern-bouve` rejection.
  - I read the `recruiting_routes` item for `academic_unit` in `dataset/record.schema.json`.
  - I read this batch's proposals.jsonl, new-sources.json, reused-sources.json, held.json and notes.md. That includes the "Orchestrator clarification before review" section, which I applied to rule 1 only. I judged each target under rule 2 myself.
  - I did not open any `prop-*` folder or any other reviewer's folder.
- **Records.** For all 11 targets (6 proposed, 5 held) I checked the following at base `b3f29218`:
  - `recruiting_routes` is `[]` and `value_status.recruiting_routes` is `not_researched`.
  - For the proposed lines, this matches `current_status` and `current_value` [].
  - `git diff b3f29218 -- dataset/` was empty when I checked, at about 05:40 UTC.
  - The parent records' routes (northeastern-cos, northeastern-cssh, bu-questrom) are as the proposer says.
  - `python3 scripts/check_proposals.py` on the batch prints "6 candidate lines pass format checks."
  - No other pending batch (114, 115, 117) proposes these records or touches these source IDs.
  - **Concurrent change in the working tree, not mine.** From about 05:46 UTC, while I was writing these notes, another process applied batch 114. It changed eight Harvard SEAS and Radcliffe records, `dataset/sources.json`, `dataset/records.jsonl` and `dataset/coverage.json`, and added `receipts/114-...json`. I did not touch any of it.
  - At 05:47 UTC none of this batch's 11 records, its three parent records (northeastern-cos, northeastern-cssh, bu-questrom) or its 6 source IDs differed from base. My base checks read `git show b3f29218`.
- **Sources.**
  - I checked base `dataset/sources.json` (1,708 entries), normalising scheme, `www.` and trailing slash.
  - Each of the 6 cited URLs is registered exactly once, under the ID the proposer gives.
  - Each `old` reuse text in notes.md equals the base `reuse` character for character.
  - In each `new` text, the clause after "only;" is unchanged, and the only addition is "a public navigation link to a recruiting page named in the locator".
  - Neither route URL is registered as a source, and none needs to be.
- **Fetching.**
  - I sent 12 GET requests with `curl -L` (at most 10 redirects, 30 s timeout), one at a time. A 2 s sleep came before each, so they were at least 2 s apart.
  - Each request carried a generic desktop Chrome User-Agent and only Accept and Accept-Language headers. No email or contact detail was sent.
  - A wrapper refused the excluded hosts and would have stopped a host on its first 403 or 429. None occurred, and no page was a challenge, CAPTCHA or login wall.
  - Hosts contacted: `cos.northeastern.edu`, `cssh.northeastern.edu` and `www.bu.edu`.
  - Not contacted: `northeastern.wd1.myworkdayjobs.com`, `bu.silkroad.com`, `sec.gov` and the other excluded hosts.
  - I used no browser, did not log in, and submitted or accepted nothing.
  - The shared COS postdoctoral target was fetched once.
- **Parsing.**
  - Pages are saved in `<scratch>/reviewer-116/pages/`, with the log at `<scratch>/reviewer-116/fetchlog.tsv`.
  - They were parsed with `python3 -I`, using standard-library HTMLParser scripts kept in a separate `scripts/` folder.
  - For each anchor the scripts read the text, the resolved href and the landmark chain (header, nav, main, footer, dialog, div, ul and li, with ids, classes, roles and aria-labels).
  - I read the menu labels from the raw HTML: the COS `button.menu-item-button` "Research" in `li#menu-item-47229`, the CSSH `div.toc__list-header` "People", and the CSSH `button.nav__toc` "Explore CSSH".

## Fetch log (2026-12-21, UTC)

Keys: `t-*` are route targets, and `h-*` are held spot-checks.

| Fetched (UTC) | Key | URL | HTTP | Redirects (final URL) | sha256 (16) | vs proposer |
|---|---|---|---|---|---|---|
| 05:41:50 | cos-bio | https://cos.northeastern.edu/biology | 200 | 1 (https://cos.northeastern.edu/biology/) | `08f05f9bdf621c48` | same |
| 05:41:52 | cos-chem | https://cos.northeastern.edu/chemistry-chemical-biology/ | 200 | 0 | `4fb1469a2073e157` | differs (`23cc29961ce8c65f`) |
| 05:41:55 | cos-mes | https://cos.northeastern.edu/marine-environmental-sciences/ | 200 | 0 | `6fa0b84fbb27710b` | same |
| 05:41:57 | cos-phys | https://cos.northeastern.edu/physics/ | 200 | 0 | `eadda64e17dba597` | differs (`4e7159b5698dbf99`) |
| 05:41:59 | cos-psych | https://cos.northeastern.edu/psychology | 200 | 1 (https://cos.northeastern.edu/psychology/) | `4765ab35da664c42` | differs (`0579cd6e20eb909c`) |
| 05:42:01 | t-cos-postdoc | https://cos.northeastern.edu/research/postdoctoral-training-program/ | 200 | 0 | `88c9877b66c366ff` | same (and same as batch 111) |
| 05:42:06 | policy-home | https://cssh.northeastern.edu/policyschool/ | 200 | 0 | `cbda3ba96259f18b` | differs (`1af966a38d20613c`) |
| 05:42:08 | t-cssh-faculty | https://cssh.northeastern.edu/cssh-people/faculty-positions/ | 200 | 0 | `a8effcbc638a0ef3` | differs (`91d60411c988d00b`) |
| 05:43:26 | h-q-is | https://www.bu.edu/questrom/faculty/academic-departments/information-systems/ | 200 | 0 | `365de6f4bc1f9420` | same |
| 05:43:29 | h-q-mppl | https://www.bu.edu/questrom/faculty/academic-departments/markets-public-policy-law/ | 200 | 0 | `457affcbcc126a21` | same |
| 05:43:31 | h-q-si | https://www.bu.edu/questrom/faculty/academic-departments/strategy-innovation/ | 200 | 0 | `b1711f60231df9e2` | same |
| 05:43:33 | h-q-faculty | https://www.bu.edu/questrom/faculty/ | 200 | 0 | `9db1902ee15feee6` | same |

**Hash differences.**

- Batch 111 saw that CSSH pages carry per-request markup, so their hashes differ on every fetch.
- The chemistry, physics and psychology pages also differ from the proposer's copies. I did not have those copies to compare (I don't read `prop-*` folders).
- On every COS page I read, the header link I relied on has the identical anchor, href and landmark chain, and so does the target page. On both CSSH pages, the dialog link is as the locator describes.

## Tally

| Verdict | Lines |
|---|---|
| accepted | 6 (northeastern-biology, northeastern-chemistry, northeastern-mes, northeastern-physics, northeastern-psychology, northeastern-policyschool) |
| rejected | 0 |
| needs_more_evidence | 0 |
| conflict | 0 |

By route type, all 6 are `shared_or_parent_route` / `parent` and all 6 are accepted. There are no `official_careers_page` lines.

## Per-line findings

### The five College of Science departments: accepted

- **The link: on the unit's page, in the parent's chrome, text passes.**
  - On each department page (biology, chemistry-chemical-biology, marine-environmental-sciences, physics, psychology), the anchor "Postdoctoral Training" (href https://cos.northeastern.edu/research/postdoctoral-training-program/) sits at `header.site-header > div.site-header__inner > nav.site-header__navigation > div.primary-menu-container > ul#primary-nav > li#menu-item-47229 > ul.sub-menu > li.sub-menu--1 > ul > li#menu-item-56344 > a`.
  - The parent `li#menu-item-47229` opens from `button.menu-item-button` "Research". Its siblings are Research at COS, Institutes, Centers, and Consortia, Faculty Labs and Research, Undergraduate Research, Grants, Awards and Recognition, and Artificial Intelligence.
  - The chain is character-identical on all five department pages and on the target page. It is the College of Science's site-wide header, so it is the parent's chrome for each department. The link is on the unit's own page, not only on the college homepage.
  - The locator states the chain and whose chrome it is truthfully.
  - Rule 1: "Postdoctoral Training" names a kind of position, and the target is a standing recruiting page for that kind of position. It passes under the orchestrator clarification.
- **The target: qualifies under rule 2. I judged it on today's page.**
  - Fetch: HTTP 200, no redirect, canonical equal to the URL. Title "Postdoctoral Training Program - Northeastern University College of Science", H1 "Postdoctoral Training Program".
  - The page is built to recruit postdoctoral researchers into the college's six departments:
    - an opening statement with the hero button "View available positions";
    - a "Benefits for Postdocs" section on salary and full benefits;
    - "Who you'll be working with" (research faculty) and "Explore Research by Department";
    - an "Interested in working with us?" section whose link "Available Positions" searches postdoctoral openings on the university Workday board (excluded host, not contacted);
    - resources for current postdocs, events and news.
  - The "training program" wording names mentoring and professional-development support for postdocs who are employed. There is no application cycle, award, cohort or selection. So it is not a fellowship or training-grant programme for applicants to study, unlike the harvard-eps fellowship pages rejected in batch 97.
  - It is not an HR office page (no mission, team, forms or hiring-manager guidance), not one dated search, and not behind a login.
  - The title does not literally say positions. The page still is the college's recruiting landing page that sends applicants to its openings, which is rule 2's second limb, for postdoctoral roles only. That matches batch 111's acceptance of the same page for northeastern-cos.
- **Fields.**
  - `shared_or_parent_route` / `parent`: right, because this is parent chrome to a parent page.
  - `ats_provider` null and `board_key` null: right, because the host is cos.northeastern.edu.
  - `verified_on` "2026-12-21", "verified" and `geography_scope` []: right.
  - The route URL equals the verified route on the parent record northeastern-cos. The ambiguity field says so, and the parent is not changed.
  - The scope says the kind of page, whose it is, "postdoctoral roles only" and whole-college coverage, and ends "Current vacancies not verified." It records no posting content.
- **Locator.** It lets a third person find the link: page, redirect note, chain, menu button, text, href and target check. It names no person, room, phone or email. I keep it unchanged.
- **Not used, rightly.**
  - The body buttons ("view openings" / "view open positions") go to Workday keyword searches on the excluded host.
  - The body "Learn more" links to the same postdoctoral page do not have qualifying link words.

### northeastern-policyschool: accepted

- **The link: on the unit's page, in the parent's chrome, text passes.**
  - On https://cssh.northeastern.edu/policyschool/, the anchor "Faculty Hiring" (href https://cssh.northeastern.edu/cssh-people/faculty-positions/) sits at `div.base__flex > div.base__nav > nav.toc.js--toc[role=dialog] > ul.toc__list > li > div.basic-list > div.js--cursor > ul.basic-list__list > li.basic-list__list-item > a`.
  - Its `li` opens with `div.toc__list-header` "People". Its siblings are Search People and Student Pathways.
  - The dialog opens from `button.nav__toc` "Explore CSSH" in the top toolbar.
  - The same dialog is on the CSSH target page, so it is the College of Social Sciences and Humanities' site-wide chrome, the parent's chrome for the school.
  - The school's own menus (`nav.nav.js--primary-nav` and its menu dialog `nav.menu.js--menu`) have only two candidates. "Staff" does not qualify. "Professional Opportunities" is a board of outside postings for students and alumni, read in batch 111.
  - Rule 1: "Faculty Hiring" names faculty searches.
- **The target: qualifies under rule 2.**
  - Fetch: HTTP 200, no redirect, canonical equal to the URL. Title "Faculty Hiring - College of Social Sciences and Humanities - Northeastern University", H1 "Faculty Hiring". The URL slug is `faculty-positions`.
  - The main content is a standing invitation to faculty candidates and one button, "CSSH Positions in Workday", to a CSSH keyword search on the Workday board (excluded host, not contacted).
  - It has no mission, team, benefits, forms or hiring-manager guidance, so it is not an HR office page in the sense of batch 111's bouve rejection.
  - It is not one dated search, not student-facing and not behind a login.
  - It is the college's faculty recruiting landing page that sends applicants to its openings.
- **Fields.**
  - `shared_or_parent_route` / `parent`, `ats_provider` null and `board_key` null: right.
  - The route URL equals the parent record northeastern-cssh's unverified Research Jobs route. The ambiguity field says so, and the parent is not changed.
  - The scope is accurate and ends correctly. It rightly does not claim faculty-only coverage, because the Workday button searches all CSSH positions.
- **Locator.** It is accurate and findable, with no personal details. I keep it unchanged.

## Held spot-checks (3 of 5)

All five holds rest on one judgement: the adjunct recruitment link is only in the body of the Questrom Faculty page, not in chrome shown on the department pages. I read three department pages and the Faculty page.

| Held line | Proposer's reason (short) | Reviewer read (2026-12-21) | Hold right? |
|---|---|---|---|
| bu-questrom-is | No qualifying recruiting link in the Questrom chrome on the unit's page. The adjunct link is only in the body of the parent's Faculty page. | https://www.bu.edu/questrom/faculty/academic-departments/information-systems/ (same hash as the proposer's). Questrom chrome: the header top nav (`div.site-header__top-nav-ctn`: Recruiters, Alumni, Donors, News), the main menu `nav#site-navigation` and its mobile copy `nav#mobile-navigation`, and `footer.footer` (Contact us, About, Undergraduate, Graduate, PhD, Professional Development, Faculty, Research, Industry Engagement, Recruiters, Alumni, Donors, News & Events, DMCA, Notice of Non-Discrimination). None of these has rule-1 words pointing to a faculty or staff recruiting page. "Recruiters", "RECRUIT", "Post Jobs & Internships", "Recruit on Campus" and "Meet Our Students" are all under industry-engagement/recruit/, for employers hiring students. "CAREER DEVELOPMENT", "Experiential Learning" and the Feld Center are student and alumni career services. "WORK WITH FACULTY" and "WORK WITH STUDENTS" are industry engagement. "Faculty" and "Staff Directory" are not recruiting text. No BU-wide header or footer with a jobs link is present. | Yes |
| bu-questrom-mppl | Same | https://www.bu.edu/questrom/faculty/academic-departments/markets-public-policy-law/ (same hash). Identical chrome and link set. Nothing in the department's section navigation or body qualifies. | Yes |
| bu-questrom-si | Same | https://www.bu.edu/questrom/faculty/academic-departments/strategy-innovation/ (same hash). Identical chrome and link set. Nothing in the section navigation or body qualifies. | Yes |

**The Questrom Faculty page** (https://www.bu.edu/questrom/faculty/, same hash; title "Questrom Faculty | Questrom School of Business", H1 "Our Faculty"):

- The only recruiting links are in the body, at `main#main > div#recruit.work-recruit-at-questrom-block`. They are "Open Full-Time FACULTY POSITIONS", which goes to the legacy bu.silkroad.com ePostings board rejected in batch 97, and "Adjunct faculty Recruitment".
- That is the body of a parent page reached through the parent's "Faculty" menu item. It is not on the unit's page.
- The owner's decision covers links in parent chrome on the unit's page, not links one click further on. The holds and their stated lead are right.

## Locator overrides

Every accepted line keeps the proposer's locator.

```json
{}
```

## Source corrections

There are no new sources (`new-sources.json` is `{}`).

```json
{}
```

## Reused-source reuse replacements

These six are the units' own registered `website_url` pages. Each `old` text equals the current base `reuse` exactly. Each `new` text keeps every existing inclusion and exclusion and adds only the navigation-link clause. Apply all six with the accepted lines.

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

## Extra-evidence corrections

```json
{}
```

## Rights and privacy

- All pages are third-party sites with no stated open licence. Copies are kept only in my session scratch folder, and only sha256 prefixes are recorded here.
- The reuse basis ("public navigation link to a recruiting page named in the locator only") fits what is taken.
- No person's names, rooms, phone numbers, emails, job titles, counts or other vacancy details are recorded in the verdicts or these notes.
