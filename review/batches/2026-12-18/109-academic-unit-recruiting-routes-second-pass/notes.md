# Batch 109: academic-unit `recruiting_routes`, second pass (Boston University units)

Proposer notes, 2026-12-20. Base commit `68d6de5b1c009d6dc1873dd16f93249957bdc006` (`dataset/2026-12-18-reviewed-batches-2`, equal to `main`). All 22 target records have `recruiting_routes: []` with status `not_researched` at that commit.

## Summary

- **Targets:** 22 Boston University units held in batch 97 and sent back for a second pass.
- **Proposed:** 1 line, `bu-questrom`, with one `official_careers_page` route: the school's own adjunct faculty recruitment page, linked from the "Join Questrom" section of the Questrom Faculty page.
- **Held:** 21 (`held.json`).
  - 11 have no lead except a parent school's page or chrome: the five Questrom departments and the six SPH departments.
  - 10 have no recruiting link on the unit's own pages: bu-anatneuro, bu-astronomy, bu-cas, bu-dental, bu-gms, bu-pardee, bu-physics, bu-ppb, bu-vim, bu-wheelock.
- **New sources:** 1 (`unit-page-bu-questrom-faculty`).
- **Reused sources:** none (`reused-sources.json` is `{}`).
- **Refusals:** no host returned 403, 429, a challenge page or a CAPTCHA.
  - Four pages on www.bu.edu and www.bumc.bu.edu redirect to the BU single sign-on (login walls; see Fetch log).
  - shib.bu.edu was contacted once, then blocked for the rest of the run.
- **Needs browser rendering:** none. The bu-anatneuro navigation bar is written by a script; the unit's own static JS file was read instead (see Page choice).
- **Checker:** `python3 scripts/check_proposals.py review/batches/2026-12-18/109-academic-unit-recruiting-routes-second-pass/proposals.jsonl` gives "1 candidate lines pass format checks. Sources and claims remain unverified."
- No job titles, counts or vacancy details are recorded. No forms were submitted. No person's name, room, phone or email appears in the locators or hold reasons.

## Method

- **Fetching.** Plain `curl` GET with a generic desktop browser User-Agent and only Accept and Accept-Language headers; no contact details in any header.
  - Redirects were followed hop by hop, https only.
  - A redirect to a sign-in path (`/saml/`, Shibboleth, login) was not followed. It is recorded as a login wall.
  - One request at a time, at least 1.5 s apart.
  - At most 7 requests per unit, target checks included. Wheelock used all 7; every other unit used 1 to 5.
  - Only links that appear on fetched pages were followed; no URLs were guessed.
  - Excluded hosts were never contacted. Neither was the HR site (www.bu.edu/hr/) or the jobs.silkroad.com boards on the `boston-university` record.
- **Parsing.** Pages were saved and parsed with `python3 -I` and the standard-library HTML parser. For every anchor I recorded the link text, the resolved href and the landmark chain (header / nav / main / aside / footer, role, and id'd menus).
- **Rules applied (from the brief and the batch 97 review).**
  - The unit's own standing positions page → `official_careers_page`, `employer`.
  - A parent page linked from the unit's own navigation, sidebar or body with job words → `shared_or_parent_route`, `parent`. No such link was found on any of the 22 units' own content.
  - Held:
    - links found only in a parent school's site-wide chrome or footer;
    - student-facing pages;
    - postdoc, PhD or fellowship programme pages;
    - internal administrative or policy pages;
    - single postings;
    - pages behind a login.
  - The legacy `bu.silkroad.com` ePostings board that batch 97's reviewer rejected stays unused.

## Points for the reviewer

1. **How I read the login-wall rule (please check this first).**
   - **What happened.** At 21:09:32Z the Astronomy utility-navigation link "Faculty" (`https://www.bu.edu/astronomy/faculty-resources/`) redirected through `www.bu.edu/saml/` to the BU single sign-on page on `shib.bu.edu`. The first version of my fetcher followed redirects automatically and reached that login page.
   - **What I did.** I treated this as one intranet page asking for sign-in, served by the SSO host, not as `www.bu.edu` refusing an automated client. So I blocked `shib.bu.edu` for the rest of the run and kept reading public pages on `www.bu.edu` and `www.bumc.bu.edu`. I also rewrote the fetcher so it no longer follows sign-in redirects. Three later pages that redirect to sign-in were each stopped at the first 302:
     - `dental/faculty-staff/resources/`
     - `gms/faculty-staff/` on www.bumc.bu.edu
     - `wheelock/resources/faculty-staff/`
   - **The strict reading.** If "host" means `www.bu.edu` itself, every request to `www.bu.edu` after 21:09:32Z falls outside the rules. That includes the Questrom proposal, which would then be held "host login wall (www.bu.edu)".
2. **The proposed Questrom adjunct page.**
   - **What it is.** `https://www.bu.edu/questrom/faculty/adjunct-recruitment/` is public (HTTP 200, no redirect) and is the school's own standing page. Its main content is a form for registering interest in part-time adjunct teaching; I did not submit it. The page says the form is not a formal application to a posted position.
   - **Why I still propose it.** I read the brief's "behind a login, a form or a CAPTCHA" as covering pages you cannot see without passing a gate. Here the form is the page's content, not a gate in front of it.
   - **Limits.** The route covers adjunct teaching only. If you treat an expression-of-interest page as something other than a "standing positions page", hold `bu-questrom` with that reason.
   - **The other button.** In the same "Join Questrom" section, "Open Full-Time FACULTY POSITIONS" still goes to `https://bu.silkroad.com/epostings/index.cfm?fuseaction=app.allpositions&company_id=15509&version=1`. Refetched at 21:12:41Z: HTTP 200, sha256 prefix `8905de8ac3fda0a1`, the same as batch 97, which rejected it as a legacy board. Not used.
3. **Questrom departments (5 holds).**
   - **Where they sit.** Each department page sits under `/questrom/faculty/academic-departments/`. Its breadcrumb and the Questrom main navigation both link "Faculty" to the school-level Faculty page, which carries the "Join Questrom" block.
   - **Why held.** That link is in parent-school navigation and its text has no job words, so I held all five, as batch 97 held parent-school navigation.
   - **If accepted later.** If the reviewer accepts the breadcrumb or main navigation as the department's "own" navigation, each department could take a `shared_or_parent_route` to the adjunct page.
4. **SPH departments (6 holds).**
   - I read each department page, its section sidebar (`aside.sidebar`, the `bu_pages` section menu) and one or two subpages. None of them links to jobs.
   - The only candidate is still the SPH mega-menu item "For Faculty & Staff" under "Careers & Practicum" (`https://www.bu.edu/sph/careers/for-faculty-staff/`). That is parent-school header chrome, and batch 97 found the page is about posting jobs for students. I did not re-fetch it.
5. **Near misses held on purpose.** Each of these has a job-adjacent word but is not a route:
   - **bu-cas:** "Society of Fellows", a fellowship programme (harvard-eps precedent).
   - **bu-physics:** "Hiring Postdoctoral Associates and Visiting Researchers", an internal paperwork guide for faculty hosts.
   - **bu-dental:**
     - "Faculty Appointments" is an appointment-criteria policy.
     - The sidebar link "BU Human Resources" goes to `http://www.bu.edu/hr/`. That is the HR homepage, not a jobs page, and the link text has no job words.
   - **bu-gms:**
     - "Postdoc Database" (empty body) and "Postdoctoral Trainees" (an appointment-process page).
     - "Networking and Job Opportunities" is a student resource.
   - **bu-vim:** "Postdoctoral scholars", resources for current postdocs.
   - **bu-wheelock:** "Visiting Researchers", visits that need a faculty sponsor and outside funding.
6. **bu-wheelock website_url (outside this field).** The record's `website_url` `https://www.bu.edu/sed/` answers 301 to `http://www.bu.edu/wheelock/` (plain http). I did not follow that hop and read `https://www.bu.edu/wheelock/` directly instead. A later batch may want to update the `website_url`.
7. **Log timestamps.**
   - **The issue.** For requests logged from 21:09:40Z to 21:14:44Z, my fetcher took the timestamp just before its pacing wait. Those logged times may be up to 1.5 s earlier than the request itself. I fixed this from 21:14:49Z on.
   - **The proposal's page.** The cited page's logged time (21:12:31Z) matches its file time to the second.
   - **Spacing.** Requests were still at least 1.5 s apart throughout.
8. **Records not changed.** I edited nothing outside this batch folder, ran no git command that changes state, and did not change `dataset/sources.json`.

## Reused sources: current and widened reuse lines

None. The proposal cites the Questrom Faculty page (`https://www.bu.edu/questrom/faculty/`). After normalising scheme, `www` and trailing slash, it is not yet registered in `dataset/sources.json`. The registered `org-page-bu-questrom-home` is the Questrom homepage, a different page. So `reused-sources.json` is `{}` and no widened reuse text is needed.

## New sources

| id | title | url |
|---|---|---|
| `unit-page-bu-questrom-faculty` | Questrom School of Business (Boston University): Faculty page | https://www.bu.edu/questrom/faculty/ |

- **Uniqueness.** The ID and title are unique against `dataset/sources.json` (checked 2026-12-20).
- **Fields.** `source_type` "official_organization_page", `checked_on` 2026-12-20, reuse "Public navigation link to a recruiting page named in the locator only; no posting content, vacancy details or other page text."

## Page choice per line

**bu-questrom: `official_careers_page`, `employer`**

- **How I got there.**
  - The record's `website_url` `https://www.bu.edu/questrom` answers 301 to `https://www.bu.edu/questrom/` (HTTP 200, sha256 `7a92d5e24d6db9b6`).
  - In the site header main navigation (`nav#site-navigation`), the top-level item "Faculty" links to `https://www.bu.edu/questrom/faculty/`.
- **Cited page.** `https://www.bu.edu/questrom/faculty/`, fetched 2026-12-20 21:12:31 UTC, HTTP 200, no redirect, sha256 prefix `183d2b498b32140b`. The page h1 is "Our Faculty".
- **Link position.** Inside `main#main` is the full-width section `div#recruit` (class `work-recruit-at-questrom-block`), headed h2 "Join Questrom". Its button group has two links:
  - "Open Full-Time FACULTY POSITIONS", which goes to the legacy ePostings board (not used);
  - "Adjunct faculty Recruitment", which goes to `https://www.bu.edu/questrom/faculty/adjunct-recruitment/`.
- **Target check.** HTTP 200 on 2026-12-20 at 21:12:51 UTC, no redirect, sha256 prefix `586480c840240848`.
  - Title: 'Faculty Recruitment | Questrom School of Business'.
  - h1: 'Adjunct Faculty Recruitment'.
  - The canonical link is the same URL.
  - The page has no CAPTCHA.
- **Why `official_careers_page`.** The page is on the unit's own site and belongs to the unit (Questrom), not to BU central HR.

## Holds by reason

| reason | count | records |
|---|---|---|
| Only lead is a parent school's page reached through school-wide navigation or header chrome; nothing on the department's own content | 11 | bu-questrom-is, bu-questrom-mo, bu-questrom-mppl, bu-questrom-otm, bu-questrom-si, bu-sph-biostatistics, bu-sph-chs, bu-sph-envhealth, bu-sph-epi, bu-sph-globalhealth, bu-sph-hlpm |
| No recruiting link on the unit's own pages (job-adjacent links were student-facing, fellowship, internal or policy pages; some faculty/staff resource pages are behind BU sign-in) | 10 | bu-anatneuro, bu-astronomy, bu-cas, bu-dental, bu-gms, bu-pardee, bu-physics, bu-ppb, bu-vim, bu-wheelock |

- **Login walls.** Four of the ten have a faculty or staff resources page behind the BU single sign-on, recorded in their hold reasons: bu-astronomy, bu-dental, bu-gms and bu-wheelock.
- **Details.** Each hold reason in `held.json` lists the URLs read, the link positions and what batch 97 had already checked.

## Fetch log (UTC, 2026-12-20)

- **Totals.** 70 requests from 21:08:45Z to 21:15:55Z.
- **Results.**
  - 66 ended in HTTP 200. Five of them reached 200 only after redirects:
    - four (`questrom`, `dental/faculty-staff` and the two anatneuro resources pages) after a single 301 to the trailing-slash URL;
    - the astronomy faculty-resources request after three 302s through the SSO redirects to the login page (see below).
  - 1 ended in 301 not followed: `https://www.bu.edu/sed/` to `http://www.bu.edu/wheelock/` (plain http).
  - 3 ended in 302 to the BU sign-in, not followed:
    - `https://www.bu.edu/dental/faculty-staff/resources/` (21:11:07Z);
    - `https://www.bumc.bu.edu/gms/faculty-staff/` (21:11:30Z);
    - `https://www.bu.edu/wheelock/resources/faculty-staff/` (21:15:40Z).
- **The login page reached.** At 21:09:32Z, `https://www.bu.edu/astronomy/faculty-resources/` was followed automatically to the `shib.bu.edu` login page. It is logged as the final 200 of that chain and marked LOGIN-WALL. After that, `shib.bu.edu` was blocked and never contacted again.
- **Refusals.** No 403, 429, 5xx, timeout, TLS error, challenge page or CAPTCHA.
- **Hosts contacted:**
  - `www.bu.edu`
  - `www.bumc.bu.edu`
  - `bu.silkroad.com` (one request, re-checking the legacy board linked from the Questrom Faculty page)
  - `shib.bu.edu` (once, via the redirect above)

| unit | requests | pages read (all HTTP 200 unless noted) |
|---|---|---|
| bu-anatneuro | 5 | home; nav JS file; postdocs/; staff-resources (301→/); faculty-resources (301→/) |
| bu-astronomy | 3 | home; about/; faculty-resources/ (login wall) |
| bu-cas | 5 | home; faculty-staff/; about/; about/dean-of-arts-sciences/; career-development-resources/society-of-fellows/ |
| bu-dental | 5 | home; faculty-staff (301→/); faculty-staff/faculty-appointments/; about/; faculty-staff/resources/ (302 login) |
| bu-gms | 4 | home; students/postdoc-database/; academics/gms-postdoc-appointment-process/; faculty-staff/ (302 login) |
| bu-pardee | 4 | home; about/our-people/; about/contact/; academics/visiting-professors-and-lecturers/ |
| bu-physics | 4 | home; about/contact/; administrative/; administrative/hiring-postdoctoral-associates-visiting-researchers/ |
| bu-ppb | 3 | home; people/; resources-2/ |
| bu-questrom | 4 | home (301→/); faculty/; bu.silkroad.com ePostings (legacy, not used); faculty/adjunct-recruitment/ |
| bu-questrom-is, -mo, -mppl, -otm, -si | 1 each | department page |
| bu-sph-biostatistics | 4 | department page; faculty-staff/; contact/; resources/ |
| bu-sph-chs | 3 | department page; contact/; faculty-staff/ |
| bu-sph-envhealth | 3 | department page; contact/; faculty-staff/ |
| bu-sph-epi | 3 | department page; contact/; faculty-staff/ |
| bu-sph-globalhealth | 2 | department page; faculty-staff/ |
| bu-sph-hlpm | 2 | department page; faculty-staff/ |
| bu-vim | 4 | home; education-and-training/postdoctoral-scholars/; people/; contact-us/ |
| bu-wheelock | 7 | sed/ (301 to http, not followed); wheelock/; about/; resources/faculty-staff/ (302 login); about/offices-services/; about/offices-services/research/; about/offices-services/research/becoming-a-visiting-researcher/ |

The full log, with UTC time, URL, status, final URL and sha256 prefix for each request, is kept with the saved pages in the proposer's scratch folder (`prop-109/fetchlog.tsv`, `prop-109/pages/`). It is not committed.

## Orchestrator change after review

The reviewer accepted bu-questrom with a sharper scope in `suggested_value`. Before applying, the orchestrator replaced the proposed scope with the reviewer's, leaving every other field unchanged.

- Proposed: "Unit's own adjunct faculty recruitment page, with an expression-of-interest form for part-time teaching. Current vacancies not verified."
- Applied: "Unit's own adjunct faculty recruitment page: an expression-of-interest form for part-time teaching, not a list of posted positions; full-time faculty and staff roles not covered. Current vacancies not verified."
