# Review notes: batch 110 (academic-unit recruiting routes, second pass, MIT units)

Reviewer: independent reviewer agent (reviewer-110), 2026-12-20. Repository at base commit `68d6de5b1c009d6dc1873dd16f93249957bdc006` (HEAD unchanged). Only `verdicts.jsonl` and this file were written in the repository. No record, `dataset/sources.json`, script or git state was changed. I did not open any `prop-*` folder or any other reviewer's folder.

## Summary

- **2 lines: 2 accepted.** None rejected, none needs more evidence, none conflicts.
  - `mit-cmsw`: `shared_or_parent_route` / `parent` to https://hr.mit.edu/jobs, from a body link on the unit's own postdoc and visiting-scholar page. Accepted as proposed.
  - `mit-shass`: `official_careers_page` / `employer`, the "Job Opportunities" section of the school's own Dean's Office and Leadership page. Accepted as proposed. Archive captures show the section is standing (same heading and opening line since at least June 2025, kept when nothing is posted), so it is not a single-vacancy holder.
- **Sources.** Add both new sources as proposed; titles and reuse lines need no change. No reused sources, so nothing to widen.
- **Held lines.** I spot-checked 6 of the 16 holds (mit-sloan, mit-sloan-applied-economics, mit-philosophy, mit-history, mit-polisci, mit-hst). All 6 holds are right.
- No file of the batch records a job title, a count or other vacancy details. No locator carries a person's name, room, phone or email.

## Method

- **Reading.** The reviewer brief; the proposer brief ("Acceptance rules" and "Fetching"); batch 97's `review-notes.md` and verdicts (format and standard); the batch's proposals.jsonl, new-sources.json, reused-sources.json, held.json and notes.md; the `recruiting_routes` item schema (`link_ownership` enum, `route_url` pattern); `scripts/apply_reviewed_batch.py` (how locators and overrides are applied); the `mit` university record's route (https://hr.mit.edu/jobs, `ats_provider` null).
- **Records.** For both lines, `record_path` exists, `organization_id` equals `record_id`, and at the base commit and in the working tree `recruiting_routes` is `[]` and `value_status.recruiting_routes` is `not_researched`; `git diff` against the base shows no change to either record. `python3 scripts/check_proposals.py` on the batch passes ("2 candidate lines pass format checks").
- **Sources.** Normalising scheme, `www.` and trailing slash, neither new URL is in dataset/sources.json, and neither new ID exists. The registered pages for these units are only `org-page-mit-cmsw-home`, `org-page-mit-shass-home` and `org-page-mit-shass-about`, none of which is the cited page. A grep of `review/` and `proposals/` finds no other pending batch using either URL or ID.
- **Fetching.**
  - curl `-L` (max 10 redirects, 30 s timeout), a generic desktop Chrome User-Agent, only Accept and Accept-Language headers, no contact details. One request at a time, at least 1.5 s apart. No browser, no login, nothing submitted.
  - 16 requests in all, every one HTTP 200; no 403, 429, challenge or login wall.
  - Not contacted: sec.gov, linguistics.mit.edu, be.mit.edu, physics.mit.edu or any other excluded host.
  - **Archive check (disclosed).** To settle whether the SHASS section is standing, I sent 3 requests to web.archive.org (one CDX index query and two raw captures of the cited URL). This host is not a unit or parent host and is not excluded; I list it so the maintainer can weigh it. The route itself is verified on the live page; the archive only answers the standing-or-single-vacancy question.
  - Pages were saved in my scratch folder (`<scratch>/reviewer-110/pages/`) and parsed with `python3 -I` standard-library HTMLParser scripts kept in a separate folder (`<scratch>/reviewer-110/scripts/`). For each candidate link the scripts read text, resolved href and landmark chain (header, nav, main, aside, footer, article, section, with ids and classes).
  - My sha256 prefixes for the two cited pages differ from the proposer's (`c1ddf68a5dc1cfc4`, `3e435d816937d7fb`). Both WordPress pages carry per-request markup (nonces, asset version strings), and I re-read the cited links directly; the link text, href, position and target all match the proposals.

## Fetch log (2026-12-20, UTC)

Keys: unit keys are linking pages; `t-*` are route targets; `h-*` are held spot-checks (`h-t-*` a held line's target); `x-*` is an extra SHASS page used for the chrome check; `a-*` are Internet Archive requests.

| Fetched (UTC) | Key | URL | HTTP | Redirects → final URL | sha256 (16) |
|---|---|---|---|---|---|
| 21:19:13 | cmsw-home | https://cmsw.mit.edu/ | 200 | 0 | `f48159e585cc76ee` |
| 21:19:16 | cmsw-join | https://cmsw.mit.edu/how-to-join-as-visiting-scholar-postdoc/ | 200 | 0 | `dd2bfa93e1dc941a` |
| 21:19:18 | t-hr-careers | http://hr.mit.edu/careers | 200 | 2 (302 → https://hr.mit.edu/careers, 301 → https://hr.mit.edu/jobs) | `350bfc7b310ce0e0` |
| 21:19:20 | shass-home | https://shass.mit.edu/ | 200 | 0 | `68af991137ab06c7` |
| 21:19:22 | shass-deans | https://shass.mit.edu/about-the-school/deans-office-and-leadership/ | 200 | 0 | `9cafa2f0133f422e` |
| 21:20:29 | h-sloan-home | https://mitsloan.mit.edu/ | 200 | 0 | `0dfe88772357332c` |
| 21:20:31 | h-sloan-ae-about | https://mitsloan.mit.edu/faculty/academic-groups/applied-economics/about-applied-economics | 200 | 0 | `799a3d74dd1c8563` |
| 21:20:33 | h-t-sloan-work | https://mitsloan.mit.edu/work-mit-sloan | 200 | 0 | `5cae17f7da53aa7c` |
| 21:20:41 | h-philosophy-visitor | https://philosophy.mit.edu/visitorprogram/ | 200 | 0 | `8a38a828dc86220f` |
| 21:20:43 | h-history-postdoc | https://history.mit.edu/the-history-of-now/postdoctoral-fellowship-program/ | 200 | 0 | `54f8bb4ee1c55cf7` |
| 21:20:45 | h-polisci-home | https://polisci.mit.edu/ | 200 | 0 | `ffef73f65ee1fad0` |
| 21:20:47 | h-hst-home | https://hst.mit.edu/ | 200 | 0 | `e9f6fdeb177e30ef` |
| 21:21:10 | x-shass-staff | https://shass.mit.edu/meet-our-community/staff/ | 200 | 0 | `fb464d5c3524dc58` |
| 21:21:23 | a-cdx-shass-deans | https://web.archive.org/cdx/search/cdx?url=shass.mit.edu/about-the-school/deans-office-and-leadership/&fl=timestamp,statuscode,digest&collapse=digest | 200 | 0 | `a707919d613049f2` |
| 21:21:32 | a-shass-deans-20260720 | https://web.archive.org/web/20260720011444id_/https://shass.mit.edu/about-the-school/deans-office-and-leadership/ | 200 | 0 | `23fb8a5e3acb4b07` |
| 21:21:44 | a-shass-deans-20250601 | https://web.archive.org/web/20250601075754id_/https://shass.mit.edu/about-the-school/deans-office-and-leadership/ | 200 | 0 | `bb7ba4387b26901d` |

## Tally

| Verdict | Lines |
|---|---|
| accepted | 2 (mit-cmsw, mit-shass) |
| rejected | 0 |
| needs_more_evidence | 0 |
| conflict | 0 |

By route type: 1 of 1 `official_careers_page` / `employer` accepted (mit-shass); 1 of 1 `shared_or_parent_route` / `parent` accepted (mit-cmsw).

## Per-line findings

### mit-cmsw: accepted

- **Path.** CMSW homepage https://cmsw.mit.edu/: the unit's own sidebar widget headed "Information For" (`aside.opinion-sidebar > div#nav_menu-3 > ul#menu-information-for`; the aside sits in the page's last layout column) links "Postdocs and Visiting Scholars" to the cited page.
- **Link.** On https://cmsw.mit.edu/how-to-join-as-visiting-scholar-postdoc/ (H1 "How to Join Us as a Visiting Scholar or Postdoc"; title names the unit), inside `article > div.entry-content`, under h2 "Postdoctoral Associates", the paragraph link "job listings web site" has href `http://hr.mit.edu/careers`. The sentence around it says the unit's postdoctoral associate positions are announced on MIT's job listings site as they become available.
- **Is this a parent route linked from the unit's own body? Yes.**
  - The link is in the article text of a page on the unit's own site, reached from the unit's own sidebar menu. It is not in a header, menu strip, shortcuts menu or footer shared across MIT.
  - Its words ("job listings web site") say jobs, and the sentence names it as where the unit's own paid postdoctoral roles are posted. That is rule 1's second case.
  - The page is for prospective visiting scholars and postdocs, not students. The linked roles are paid appointments, not a fellowship programme. The page's separate "Postdoctoral Fellows" section (externally funded) has no jobs link and is not the basis of the line.
- **Target.** 302 → https://hr.mit.edu/careers, 301 → https://hr.mit.edu/jobs, HTTP 200, title "Jobs at MIT | MIT Human Resources", H1 "Jobs at MIT". It is MIT's standing jobs page ("Search Jobs", "Information for Applicants"), with no login.
- **Fields.** `shared_or_parent_route` / `parent`, `ats_provider` null (hr.mit.edu is MIT HR's own site, matching the `mit` university record), `board_key` null, `verified_on` 2026-12-20, `verified`, `geography_scope` [] are all right. `route_url` is the final https URL.
- **Scope.** The scope says what kind of page this is and that coverage of the unit is not established, and it ends "Current vacancies not verified." No change needed.
- **Second route.** I agree that the citing page should not be added as the unit's own careers page. It describes visiting and externally funded fellow appointments, not openings, as in the harvard-eps rejection in batch 97.
- **Locator.** The proposer's locator matches what I found and lets a third person find the link. I kept it.

### mit-shass: accepted

- **Path.** SHASS homepage https://shass.mit.edu/: site header `nav#site-navigation`, submenu under "About the School", link "Dean’s Office and Leadership".
- **Link.** On https://shass.mit.edu/about-the-school/deans-office-and-leadership/ (title "Dean's Office and Leadership - MIT School of Humanities, Arts, and Social Sciences"), in `main#main`, the "Page Contents" jump-links bar (`section.jump-links`) lists four items. The fourth, `<span>04.</span>Job Opportunities` with href `#job-opportunities`, leads to the page's own `section#job-opportunities`, h2 "Job Opportunities". The section's opening line invites readers to explore employment opportunities with SHASS.
- **Not chrome.** The section and jump link are body content of this page only. They are not on the SHASS homepage or on the SHASS Staff page (https://shass.mit.edu/meet-our-community/staff/, read to check). The SHASS footer has only funding links.
- **Is the section a standing positions route of the school, not a single vacancy? Yes.**
  - On the live page, the opening line is followed only by job-description links. That alone would not show whether the section survives when nothing is posted.
  - The Internet Archive's CDX index lists captures of the URL from 2025-05-19 to 2026-07-20. I read two of them, 2025-06-01 and 2026-07-20. Both have the same `section#job-opportunities`, the same heading and opening line, and the same "04. Job Opportunities" jump link. Both carried standing text for times when nothing is posted, sending readers to MIT's jobs website (https://hr.mit.edu/jobs).
  - So the section is the school's long-standing place for its own openings, kept when nothing is posted, and its content changes with what is posted. That is a standing positions route under the rules ("a standing positions page that currently lists one search is fine"), not a temporary holder for one posting.
  - It is the school's own. SHASS is the unit, the dean's office is the school's administration, and the section speaks of employment with SHASS. So `official_careers_page` / `employer` is right.
- **Fields.**
  - `route_url` keeps the `#job-opportunities` fragment. It answers 200 with no redirect, matches the schema pattern, and follows house style: four existing company routes use fragments.
  - `ats_provider` null, `board_key` null, `verified_on` 2026-12-20, `verified` and `geography_scope` [] are right.
- **Scope.** "Job Opportunities section of the unit's own Dean's Office and Leadership page (employment with the school). Current vacancies not verified." It describes the kind of page only. No change needed.
- **Not used.** The SHASS Guidelines page's "Faculty and staff recruitment" section is search-committee guidance, not a route. Leaving it out is right.
- **No vacancy details.** No batch file names the current posting. My verdict and these notes describe the section only by its kind.
- **Locator.** The proposer's locator is accurate; the link's visible text is "04." in a span followed by "Job Opportunities". I kept the locator.

## Held spot-checks (6 of 16)

I chose lines whose holds rest on a footer or parent-chrome judgement, a fellowship or visiting page, or student-facing links.

| Held line | Proposer's reason (short) | Reviewer read (2026-12-20) | Hold right? |
|---|---|---|---|
| mit-sloan | footer only (unit's own footer) | On https://mitsloan.mit.edu/ the only recruiting link is "Careers" in `footer.footer > section.footer--links > nav.footer--nav[aria-label=footer]`, to https://mitsloan.mit.edu/work-mit-sloan. The header has only the main navigation and the academics overlay; I found no flyout or hamburger menu carrying it. The target (HTTP 200, H1 "Work at MIT Sloan") is the school's own careers page. Its body links "MIT Sloan Faculty Openings" (https://mitsloan.mit.edu/work-mit-sloan/mit-sloan-faculty-openings) and "MIT Staff Openings" (http://hr.mit.edu/careers). | Yes, under this pass's footer rule. It is a ready `official_careers_page` / `employer` line if the owner accepts a unit's own footer. |
| mit-sloan-applied-economics | parent school footer | On the group's About page, the only recruiting link is the same MIT Sloan footer "Careers" (same landmark chain and href as on the Sloan homepage), so it is school-wide chrome. The body's other match is a research-programme link, not a route. | Yes |
| mit-philosophy | no recruiting link; Visitor Program is visiting appointments | https://philosophy.mit.edu/visitorprogram/ (H1 "Visitor Program") has sections for visiting scholars, externally funded postdoctoral fellows, visiting and exchange students, and an application section asking for materials by email. Unlike CMSW's page, it has no link to MIT HR or any jobs page. | Yes |
| mit-history | fellowship programme page | https://history.mit.edu/the-history-of-now/postdoctoral-fellowship-program/ (H1 "Postdoctoral Fellowship Program") has only an About section and a current-cohort section. It has no application route, standing instructions or jobs link. The header navigation links only people directories and this page. | Yes. It is a fellowship programme under batch 97's harvard-eps standard; a lead only if the owner admits postdoc fellowship pages. |
| mit-polisci | only student-facing job links | Homepage primary navigation: "Opportunities" and "Luksic Fellowship" (graduate), "Job Placement" and "Locations" (PhD placement), and "Hire an MIT PhD" (also in the unit footer menu; for employers hiring the department's PhDs). None of these is a positions page for the department. | Yes |
| mit-hst | only student-facing opportunity links | Homepage main navigation: "Research Opportunities for New Students" and "Entrepreneurial Opportunities"; homepage body: "Public Service Opportunities" (student life). There is no jobs, careers, employment or openings link. | Yes |

Result: 6 of 6 holds are right. The proposer's treatment of CMSW and Philosophy is consistent: the deciding difference is CMSW's body link to MIT's job listings.

## Locator overrides

The proposer's locators match what I found, so there are no overrides.

```json
{}
```

## Source corrections

Both new sources are accepted as proposed. The titles are accurate and plain: CMSW's matches the page H1, and SHASS's matches the page title. Each reuse line covers a navigation link.

```json
{}
```

## Reused-source reuse replacements

The batch reuses no registered source.

```json
{}
```

## Extra-evidence corrections

```json
{}
```

## Rights and privacy

- All pages are third-party sites with no stated open licence. Copies are kept only in my session scratch folder; only sha256 prefixes are recorded here.
- The reuse basis ("public navigation link to a recruiting page named in the locator only") fits what is taken.
- No contact details, person names, job titles, counts or other vacancy details are recorded in the verdicts or in these notes.
