# Batch 110: academic-unit `recruiting_routes`, second pass (MIT units)

Base commit: `68d6de5b1c009d6dc1873dd16f93249957bdc006` (HEAD of `dataset/2026-12-18-reviewed-batches-2`, equal to `main`; HEAD did not move during the run). Proposer run 2026-12-20; fetches 21:08:27 to 21:14:35 UTC.

## Summary

- Targets: 18 MIT academic units that batch 97 held. At the base, both proposed records have `recruiting_routes` `[]` and status `not_researched`. The same is true for all 18 targets.
- **Proposed: 2 lines**, one route each:
  - 1 `official_careers_page` / `employer`: `mit-shass`.
  - 1 `shared_or_parent_route` / `parent`: `mit-cmsw`.
- **Sources:**
  - 2 new `unit-page-*` entries (`new-sources.json`).
  - 0 reused (`reused-sources.json` is `{}`), because neither line cites a page that is already registered.
- **Held: 16** (`held.json`). By reason:
  - no recruiting link on the unit's pages: 8 (anthropology, economics, hst, literature, mta, philosophy, polisci, sts).
  - the only postdoc link goes to a fellowship programme page (excluded): 1 (history).
  - the link is only in the parent school's site-wide footer: 5 (the five MIT Sloan academic groups).
  - the link is only in the unit's own site footer: 1 (mit-sloan).
  - the host is on the do-not-fetch list: 1 (linguistics, `linguistics.mit.edu`).
- `python3 scripts/check_proposals.py review/batches/2026-12-18/110-academic-unit-recruiting-routes-second-pass/proposals.jsonl` gave: "2 candidate lines pass format checks. Sources and claims remain unverified."
- None of this batch's files records a job title, a count or any other vacancy detail. No locator names a person or gives a room, phone or email.

## Rules applied

- **What was read.** I read the brief, batch 97's proposals, notes and review-notes, and the `recruiting_routes` item definition (dataset/record.schema.json). For house style I also checked the MIT university record's route (`https://hr.mit.edu/jobs`, `ats_provider` null) and the existing fragment `route_url`s in the dataset.
- **Unit's own page.** A standing jobs or opportunities page or section on the unit's own site counts as `official_careers_page` / `employer`.
- **Parent route.** A parent or university positions page linked from the unit's own navigation, sidebar or body, with words that say jobs, counts as `shared_or_parent_route` / `parent`. `ats_provider` is set only when the route is on an ATS host; neither route is.
- **Held:**
  - links only in footers, whether a parent school's footer or the unit's own;
  - pages for students (PhD placement or "job market", UROP, internships, student opportunities);
  - fellowship programmes;
  - visiting-appointment programmes (self-funded visitors and externally funded fellows);
  - people directories.
- **Fetching.**
  - I used curl `-L` (max 10 redirects, 30 s timeout) with a generic desktop Chrome User-Agent and only Accept and Accept-Language headers. No contact details were sent.
  - Requests went one at a time, at least 1.5 s apart (from the end of one to the start of the next), and never more than 7 per unit.
  - I used no browser, did not log in, and sent no form.
  - I did not contact `linguistics.mit.edu`, `be.mit.edu`, `physics.mit.edu` or any other excluded host.
  - Pages were parsed with `python3 -I` and standard-library HTMLParser scripts kept in a separate scripts folder. For each candidate link, text, resolved href and landmark chain were read from the HTML.

## Fetch log summary

- **Requests:** 63, all HTTP 200. Five of them followed redirects: the three `http://philosophy.mit.edu/...` menu links (one redirect each, to https), `https://sts-program.mit.edu/people/` (one redirect, to `/people/sts-faculty/`) and `http://hr.mit.edu/careers` (two redirects, to `https://hr.mit.edu/jobs`).
- **Refusals:** none. There was no 403, 429, challenge page, CAPTCHA wall or login wall.
  - The `challenge-platform` string on mta.mit.edu, music.mit.edu and theater.mit.edu is Cloudflare's passive script inside normal content pages.
  - The `captcha` string on shass.mit.edu is the reCAPTCHA script of a newsletter form.
  - None of these was a challenge.
- **Hosts contacted:** anthropology.mit.edu, cmsw.mit.edu, hr.mit.edu (once, to confirm a target), economics.mit.edu, history.mit.edu, hst.mit.edu, lit.mit.edu, mta.mit.edu, music.mit.edu, theater.mit.edu, philosophy.mit.edu, polisci.mit.edu, shass.mit.edu, mitsloan.mit.edu, sts-program.mit.edu.
- **Requests per unit:**

  | Unit | Requests |
  |---|---|
  | anthropology | 4 |
  | cmsw | 3 |
  | economics | 4 |
  | history | 4 |
  | hst | 4 |
  | linguistics | 0 |
  | literature | 4 |
  | mta | 6 |
  | philosophy | 4 |
  | polisci | 5 |
  | shass | 4 |
  | sloan | 6 |
  | each of the five Sloan groups | 2 |
  | sts | 5 |

- The full log (UTC time, key, URL, HTTP status, final URL, redirects, sha256 prefix, title) is in the proposer scratch folder: `<scratch>/prop-110/fetchlog.tsv`. Pages are saved under `<scratch>/prop-110/pages/`.

## Per-line link position

| Record | Linking page (source) | Fetched UTC | sha256 (16) | Path to the link | Link text and href | Route URL | Target check | Route type | Source ID |
|---|---|---|---|---|---|---|---|---|---|
| mit-cmsw | https://cmsw.mit.edu/how-to-join-as-visiting-scholar-postdoc/ | 2026-12-20T21:09:03Z | `c1ddf68a5dc1cfc4` | CMSW homepage (21:08:56Z, `9842e16abf9005d2`): right-hand sidebar, "Information For" menu (`aside.opinion-sidebar > div#nav_menu-3 > ul#menu-information-for`), link "Postdocs and Visiting Scholars". On the linking page: body (`article > div.entry-content`), section headed "Postdoctoral Associates", in a paragraph | "job listings web site", href `http://hr.mit.edu/careers` | https://hr.mit.edu/jobs | 21:09:37Z: 302 → https://hr.mit.edu/careers, 301 → https://hr.mit.edu/jobs, HTTP 200, title "Jobs at MIT \| MIT Human Resources", `57eb392d0c6ef061` | shared_or_parent_route / parent | unit-page-mit-cmsw-join-as-visiting-scholar-postdoc (new) |
| mit-shass | https://shass.mit.edu/about-the-school/deans-office-and-leadership/ | 2026-12-20T21:11:55Z | `3e435d816937d7fb` | SHASS homepage (21:11:46Z, `5ddbe2bd662f2eea`): site header main navigation (`nav#site-navigation`), under "About the School", link "Dean’s Office and Leadership". On the linking page: body (`main#main`), "Page Contents" jump-links bar (`section.jump-links`) | "04. Job Opportunities", href `#job-opportunities` → `section#job-opportunities`, h2 "Job Opportunities" | https://shass.mit.edu/about-the-school/deans-office-and-leadership/#job-opportunities | Same page, HTTP 200, no redirect, title "Dean's Office and Leadership - MIT School of Humanities, Arts, and Social Sciences" | official_careers_page / employer | unit-page-mit-shass-deans-office (new) |

## New sources

| Source ID | URL | Title |
|---|---|---|
| unit-page-mit-cmsw-join-as-visiting-scholar-postdoc | https://cmsw.mit.edu/how-to-join-as-visiting-scholar-postdoc/ | MIT Comparative Media Studies/Writing: How to Join Us as a Visiting Scholar or Postdoc page |
| unit-page-mit-shass-deans-office | https://shass.mit.edu/about-the-school/deans-office-and-leadership/ | MIT School of Humanities, Arts, and Social Sciences: Dean's Office and Leadership page |

- **Registry check.** I normalised scheme, `www.` and trailing slash, then compared against dataset/sources.json at the base. Neither URL is registered, and neither ID exists.
- **Pending batches.** I grepped review/ and proposals/: no pending batch folder uses either URL or ID.
- **Homepages not cited.** The registered homepages (`org-page-mit-cmsw-home`, `org-page-mit-shass-home`) are not cited, because the job-worded link is on the second page in both cases. Batch 97's review accepted this form: cite the second page, and give the homepage path in the locator.

## Reused sources

None. `reused-sources.json` is `{}`, so no reuse line needs widening.

## Needs browser rendering

None. Every page read was server-rendered HTML with its navigation and body links present.

## Points for the reviewer (look here first)

1. **mit-shass: a section, not a page.**
   - The route is the "Job Opportunities" section of the SHASS Dean's Office and Leadership page, reached through the page's own "04. Job Opportunities" jump link.
   - The section has a generic heading and an opening line about employment with SHASS, and it links to job-description files. No titles are recorded here.
   - I could not tell from one fetch whether the section stays on the page when nothing is open. If it is a temporary holder for one posting, reject the line under the single-posting rule.
   - The page H1 is "Dean’s Office and Leadership". The unit's name is in the page title and in the section's opening line.
   - `route_url` keeps the `#job-opportunities` anchor. House style has four fragment routes (company records).
2. **mit-cmsw: a parent route from a body paragraph.**
   - The CMSW page "How to Join Us as a Visiting Scholar or Postdoc" is in the homepage's "Information For" sidebar menu. In its "Postdoctoral Associates" section it links "job listings web site" to MIT's job listings, saying the unit's postdoctoral associate positions are announced there.
   - The route is the MIT-wide jobs page, so coverage of the unit is not established; the scope says so.
   - Optional second route: the citing page itself could be weighed as the unit's own route. I did not propose it, because it describes visiting-scholar and externally funded postdoctoral-fellow appointments, which are not paid openings. That is the same reason batch 97 rejected harvard-eps.
3. **mit-sloan: footer only, but the target is the unit's own page.**
   - "Careers" is only in the MIT Sloan site footer, on every page read: homepage, About, staff directory and faculty directory.
   - The target https://mitsloan.mit.edu/work-mit-sloan ("Work at MIT Sloan") is MIT Sloan's own careers page. It links the school's own "MIT Sloan Faculty Openings" page and MIT HR staff openings.
   - Batch 97's reviewer flagged this case for a possible flyout or hamburger menu. The homepage has no such menu carrying the link: the only overlay is the academics programme overlay. So the hold stands under the footer rule.
   - If the owner accepts a unit's own footer, this is a ready `official_careers_page` / `employer` line.
4. **The five MIT Sloan groups.**
   - Each group's local menu (`main > header.flexmenu > nav`) and body, on both the About page and the faculty page, has no recruiting link.
   - Their only link is the same MIT Sloan site-wide footer "Careers", which is parent chrome. Held.
5. **mit-history.**
   - "Postdoctoral Fellowship Program" in the main navigation (under The History of Now) goes to a named fellowship programme page. That page describes the programme and its current cohort; it has no application route.
   - Held as a fellowship programme. If the owner decides that standing postdoc fellowship pages count, this is a lead.
6. **mit-philosophy and mit-cmsw: similar visiting-appointment pages, treated alike.**
   - Philosophy's "Visitor Program" page also explains externally funded postdoctoral fellow appointments, but it links no jobs page, so Philosophy is held.
   - CMSW's equivalent page does link MIT's job listings for paid postdoctoral associate roles, which is why CMSW has a line.
7. **mit-linguistics.** Not fetched: excluded host. The Philosophy site links the Linguistics Section only to linguistics.mit.edu, so I found no second official host.
