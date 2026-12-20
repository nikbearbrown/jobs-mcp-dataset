# Review notes: batch 109 (academic-unit recruiting routes, second pass, Boston University units)

Reviewer: independent reviewer agent (reviewer-109), 2026-12-20. Base commit `68d6de5b1c009d6dc1873dd16f93249957bdc006`; `main` is now `dcb560f0` (batches 112 and 113 merged), which touched only `dana-farber-data-science` and one new source. Neither touches this batch. Only `verdicts.jsonl` and this file were written in the repository. No record, `dataset/sources.json`, script or git state was changed.

## Summary

- **1 proposal line: 1 accepted** (`bu-questrom`), with a sharper scope in `suggested_value`. Nothing was rejected, needs more evidence or conflicts.
- **The Questrom adjunct page counts as a route.** It is a standing, unit-owned recruiting route for adjunct (part-time) faculty, and its link sits in the school's own body content. The form on it is the page's content, not a gate in front of it. The scope should say plainly that it is an interest form, not a list of posted positions, and that full-time faculty and staff roles are not covered.
- **Login-wall reading: I agree** with the orchestrator's and the proposer's reading (details below). I found no sign that the proposer tried to get past a sign-in.
- **Sources.** The one new source (`unit-page-bu-questrom-faculty`) is right as proposed. No reused sources.
- **Held lines.** I spot-checked 7 of the 21 held lines. All 7 holds are justified.

## Method

- **Reading.**
  - The reviewer brief and the proposer brief ("Acceptance rules" and "Fetching").
  - Batch 97's `review-notes.md`, whose first-pass standard I applied, and its rejection of the Questrom SilkRoad board.
  - The batch's proposals.jsonl, new-sources.json, reused-sources.json, held.json and notes.md.
  - The `recruiting_routes` item in `dataset/record.schema.json`. Its route types are only `official_careers_page`, `verified_board` and `shared_or_parent_route`, with no further definition.
  - I did not open any `prop-*` folder or any other reviewer's folder.
- **Record.**
  - `bu-questrom` at `68d6de5b` has `recruiting_routes` `[]` and `value_status.recruiting_routes` `not_researched`, and `organization_id` matches.
  - `git diff --quiet` shows no change from the base to `main`, and none in the working tree.
- **Coverage.** The 22 targets in `109-unit-route-targets.json` equal the 1 proposed line plus the 21 held lines, with no overlap. `python3 scripts/check_proposals.py` passes: "1 candidate lines pass format checks."
- **Fetching.**
  - `curl` GET with a generic desktop Chrome User-Agent and only Accept and Accept-Language headers. No contact details were sent in any header.
  - One request at a time, at least 1.6 s apart (a timestamp file enforced the gap). 30 s timeout.
  - Redirects were followed hop by hop, the same as `curl -L`, but only to https URLs on `www.bu.edu` or `www.bumc.bu.edu`. A redirect to `/saml/`, a login path or `shib.bu.edu` was never followed. Two requests used `--nofollow` so that I could read a redirect without taking it.
  - Hosts contacted: `www.bu.edu` and `www.bumc.bu.edu` only. I did not contact `shib.bu.edu`, `bu.silkroad.com`, `www.bu.edu/hr/`, sec.gov or any excluded host.
  - Pages were saved in my scratch folder and parsed with `python3 -I` and standard-library HTMLParser scripts kept in a separate folder. For each candidate link the scripts record its text, resolved href and landmark chain (header, nav, main, aside, footer, with ids and classes).
  - No 403, 429, 5xx, challenge page or CAPTCHA. My scanner flagged "captcha" on several bu.edu pages. Each time it was a reCAPTCHA filename inside an error-filtering script, not a challenge, and every flagged page carried its normal content.
  - No browser. No form was filled or submitted, and no sign-in was attempted.
- **No vacancy details.** No job titles, counts or other vacancy details appear in the verdict or in these notes. Pages are described only by kind, title and headings. No person's name, room, phone or email is recorded.

## Fetch log (2026-12-20, UTC)

17 requests. The sha256 column is the first 16 hex digits of the saved body; `e3b0c44298fc1c14` is an empty body.

| Fetched (UTC) | Key | URL | HTTP | Location / note | sha256 (16) |
|---|---|---|---|---|---|
| 21:22:32 | questrom-home | https://www.bu.edu/questrom | 301 | → https://www.bu.edu/questrom/ | `e3b0c44298fc1c14` |
| 21:22:34 | questrom-home | https://www.bu.edu/questrom/ | 200 | final | `b7402aa2e72a3ac4` |
| 21:22:35 | questrom-faculty (cited) | https://www.bu.edu/questrom/faculty/ | 200 | no redirect; CloudFront miss | `7208e28936219d85` |
| 21:22:37 | t-questrom-adjunct (target) | https://www.bu.edu/questrom/faculty/adjunct-recruitment/ | 200 | no redirect; CloudFront **hit**, age 585 s (the proposer's 21:12:52 copy) | `586480c840240848` |
| 21:23:42 | h-questrom-is | https://www.bu.edu/questrom/faculty/academic-departments/information-systems/ | 200 | no redirect | `233f1eb24f8981d4` |
| 21:23:47 | h-sph-biostat | https://www.bu.edu/sph/departments/biostatistics/ | 200 | no redirect | `8992fab3431e8ea8` |
| 21:23:56 | h-dental-fs | https://www.bu.edu/dental/faculty-staff/ | 200 | no redirect | `7aa78742bb389ffa` |
| 21:24:02 | h-dental-resources | https://www.bu.edu/dental/faculty-staff/resources/ | 302 | → https://www.bu.edu/saml/wp-app/shibboleth/Login?target=… (**not followed**, `--nofollow`) | `e3b0c44298fc1c14` |
| 21:24:05 | h-cas-home | https://www.bu.edu/cas/ | 200 | no redirect | `8f438fe08a663b55` |
| 21:24:13 | h-cas-sof | https://www.bu.edu/cas/career-development-resources/society-of-fellows/ | 200 | no redirect | `45a3e778fd5e1f43` |
| 21:24:17 | h-physics-home | https://www.bu.edu/physics/ | 200 | no redirect | `7250ca31e218de85` |
| 21:24:21 | h-physics-hiring | https://www.bu.edu/physics/administrative/hiring-postdoctoral-associates-visiting-researchers/ | 200 | no redirect | `d3769a8460e4c3f1` |
| 21:24:25 | h-sed | https://www.bu.edu/sed/ | 301 | → http://www.bu.edu/wheelock/ (plain http; **not followed**, `--nofollow`) | `e3b0c44298fc1c14` |
| 21:24:27 | h-wheelock | https://www.bu.edu/wheelock/ | 200 | no redirect | `a483d9883083ba4e` |
| 21:24:30 | h-gms | https://www.bumc.bu.edu/gms/ | 200 | no redirect | `15e1ba8fd876b604` |
| 21:24:36 | h-gms-netjobs | https://www.bumc.bu.edu/gms/professional-development/network-and-opportunities/ | 200 | no redirect | `22d19431b80a5a57` |
| 21:25:19 | t-questrom-adjunct-2 (target, after cache expiry) | https://www.bu.edu/questrom/faculty/adjunct-recruitment/ | 200 | no redirect; CloudFront **miss** (origin copy) | `586480c840240848` |

## Tally

| Verdict | Lines |
|---|---|
| accepted | 1 (`bu-questrom`, `official_careers_page` / `employer`, scope sharpened) |
| rejected | 0 |
| needs_more_evidence | 0 |
| conflict | 0 |

## Per-line finding: `bu-questrom` (accepted)

1. **Path to the cited page.**
   - The record's `website_url` `https://www.bu.edu/questrom` answers 301 to `https://www.bu.edu/questrom/` (HTTP 200).
   - In the homepage site header, main navigation (`header.site-header > nav#site-navigation > ul#menu-main-navigation`, `li#menu-item-8464`), the top-level item "Faculty" links to `https://www.bu.edu/questrom/faculty/`. That matches the locator.
2. **The link on the cited page.**
   - The page `https://www.bu.edu/questrom/faculty/` answers HTTP 200 with no redirect. Its title is 'Questrom Faculty | Questrom School of Business' and its h1 is 'Our Faculty'.
   - Inside `main#main` is the full-width section `div#recruit.work-recruit-at-questrom-block`, headed "Join Questrom". Its button group has two links:
     - "Open Full-Time FACULTY POSITIONS", to the legacy `bu.silkroad.com` ePostings board that batch 97 rejected. It is not used here, and I did not contact that host.
     - "Adjunct faculty Recruitment", to `https://www.bu.edu/questrom/faculty/adjunct-recruitment/`. The text and href match the locator exactly.
   - The section's own text sends readers to the open-positions button for posted roles and to the adjunct button to register interest in adjunct teaching when no position is posted.
   - **sha256.** The proposer's `183d2b498b32140b` does not repeat. The page carries per-render values (for example a random slider UUID), and my copy was an origin fetch (CloudFront miss). Text, href and position all match the locator.
3. **Is the link in the unit's own content?** Yes.
   - The unit is Questrom itself, so Questrom's own site is the unit's own site. No BU-wide header, menu strip or footer is involved.
   - The "Join Questrom" block is body content of the Faculty page, not Questrom-wide chrome. Neither the adjunct link nor the `div#recruit` section appears on the Questrom homepage or on the Information Systems department page. The homepage's recruit-styled block is the employers' "Work with our students & Recruit at Questrom" block.
4. **Target.**
   - **First fetch.** HTTP 200, no redirect, but a CloudFront cache hit (age 585 s) that still held the proposer's copy.
   - **Origin copy.** I refetched after the 600 s cache expired. That fetch was a miss with the same sha256 `586480c840240848`, so the live origin page is confirmed.
   - **Page details.**
     - Title: 'Faculty Recruitment | Questrom School of Business'.
     - h1: 'Adjunct Faculty Recruitment'.
     - The canonical link equals the URL, which is https and final.
     - No sign-in and no CAPTCHA.
   - **Content.** A short description of part-time adjunct teaching at Questrom, then a multi-step "Adjunct Teaching Position Inquiry Form" (one Gravity Forms form). I did not submit it.
   - **What the page says about itself.** It is not a formal application to a specific posted position, and submissions are for non-research adjunct teaching roles only.
   - **Maintained.** The form's term-availability questions run through 2027, so the page is kept current. At 21:22 I had wondered whether it was stale, because the first visible questions name 2025 terms. The full form settles it.
5. **Judgement on an interest-form page: it is a standing positions route of the school.**
   - It is the unit's own, undated page whose title and heading say recruitment, and whose stated purpose is to connect would-be adjunct instructors with department leaders when openings arise. That is a standing recruiting channel for one class of faculty roles (adjunct, part-time), in the same family as the "work with us" pages that rule 1 names.
   - It is not student-facing, not a single posting or a dated search, and not a fellowship or admissions page.
   - **The "form" exclusion.** The proposer brief excludes "pages behind a login, a form or a CAPTCHA". I read that the same way the proposer does: it means a gate you must pass before you can see the page. Here everything is public, and the form is the page's content, just as an ATS application form is the content of an ATS route.
   - **The limit.** The route does not list posted positions and does not cover full-time faculty or staff. That belongs in the scope, which is why I suggest a sharper wording (see `suggested_value`):
     > Unit's own adjunct faculty recruitment page: an expression-of-interest form for part-time teaching, not a list of posted positions; full-time faculty and staff roles not covered. Current vacancies not verified.

     This follows batch 97's practice of making coverage explicit (the GSD "staff positions not covered" correction).
   - **Alternative for the owner.** If the owner decides that only pages listing or linking to posted positions count, this line should be held with that reason. Nothing else about it fails.
6. **Classification and fields.**
   - `official_careers_page` / `employer` is right, because this is the unit's own page, not BU HR's. `ats_provider` is null (bu.edu).
   - `board_key` null, `verified_on` "2026-12-20", `verification_status` "verified" and `geography_scope` `[]` are all right.
   - `current_status` "not_researched" and `current_value` `[]` match the record.
7. **Locator.** The proposer's locator is accurate and lets a third person find the link. It contains no name, room, phone or email. Kept unchanged.
8. **Ambiguity text.** It is accurate: adjunct only; not an application to a posted position; the SilkRoad button left unused, with its sha256 matching batch 97. It records no vacancy details.

## The login-wall reading

**I agree with the reading.** One protected intranet page that redirects to the university sign-in host is that page's login wall. It is not the public host refusing access, and public pages on the same host may still be read.

- **What the protected page does.** `https://www.bu.edu/dental/faculty-staff/resources/` answers 302 to `https://www.bu.edu/saml/wp-app/shibboleth/Login?target=%2Fdental%2Ffaculty-staff%2Fresources%2F`. That is a per-page access control from the site's SAML plugin, applied to that path only. I read the Location header and did not follow it.
- **What the host does.** In the same few minutes, `www.bu.edu` answered 14 other requests from me with HTTP 200 and normal content, with no challenge, throttling or bot check. The host was not refusing automated clients.
- **Why the stop rule is met.** The rule exists so that we never push past a refusal and never get past access controls. Both purposes are met by not following the sign-in redirect and not fetching that page again. Stopping the whole host would add nothing.
- **Under the strict reading.** If "host" meant all of `www.bu.edu`, then every later `www.bu.edu` page in this batch, including the Questrom pages, would have had to be held. That reading treats a per-page access control as a host-level refusal, and the brief's list of triggers (403, 429, challenge, CAPTCHA) points to host-level refusals.

**I found no sign that the proposer tried to get past a sign-in.**

- **What the proposer did.** By the proposer's own notes, their first fetcher followed one redirect chain automatically, from the Astronomy faculty-resources page at 21:09:32Z to the `shib.bu.edu` login page. That was a plain GET of the login page. They then blocked `shib.bu.edu`, changed the fetcher to stop at sign-in redirects, and stopped three later sign-in redirects at the first 302.
- **What the held reasons show.** They describe each protected page only as "redirects to the BU single sign-on (login wall)" and report no content from behind any sign-in. They also skipped `/physics/faculty-resources/` on the analogy with Astronomy.
- **What I could not check.** Under my brief I did not read `prop-109/`, so I could not see their saved pages. Nothing in the batch files suggests credentials, another client, or a form submission.
- **Advice.** The one automatic follow to the SSO host should be avoided in future runs. The proposer's own fix (never follow sign-in redirects) is the right one.

## Sources

- **New source `unit-page-bu-questrom-faculty`: correct as proposed.**
  - Its URL, `https://www.bu.edu/questrom/faculty/`, is the final URL of the cited page (no redirect).
  - **Not registered.** After normalising scheme, `www.` and trailing slash, the URL is not in `dataset/sources.json`, either at the base or at `main` `dcb560f0`.
    - The nearest entries are `org-page-bu-questrom-home` (the homepage) and the five `org-page-bu-questrom-*-home` department pages.
    - Batch 97's `org-page-bu-questrom-faculty` was never added.
    - No other pending batch (108, 110 to 113) proposes this URL or id.
  - **Id.** The id is unused.
  - **Title.** The title is unique and follows house style (`<display name> (<parent>): <page> page`, as in batch 97's corrected titles).
  - **Reuse.** The reuse line is the standard one and fits: the link is a body button rather than a menu item, and batch 97 accepted the same wording for the BU CDS "Join Us" banner button.
  - `source_type` and `checked_on` are right.
- **Reused sources: none.** `reused-sources.json` is `{}`, which is correct, because the cited page is not registered.

## Held spot-checks (7 of 21)

I chose lines where a unit-owned page might exist or where the hold rests on a judgement about parent chrome or a student-facing page.

| Held line | Proposer's reason (short) | Reviewer read (2026-12-20) | Hold justified? |
|---|---|---|---|
| bu-questrom-is | Only lead is the school-level Faculty page via Questrom-wide navigation | The department page (HTTP 200) has no jobs, careers, employment or positions link in its body or its in-page section navigation (`wp-block-amp-section-nav`). The "Join Questrom" block (`div#recruit`) is **not** on the department page (0 occurrences). The only path to it is the Questrom main navigation "Faculty" (sub-items "Faculty Overview" and "Faculty Directory", no job words) or the breadcrumb "Faculty". The HBS precedent (a shared card in the unit page's `<main>`) does not apply, because no recruiting block sits in the department's body. "Recruiters", "RECRUIT" and "Post Jobs & Internships" are for employers hiring students. | Yes |
| bu-sph-biostatistics | Only candidate is the SPH mega-menu "For Faculty & Staff" | "For Faculty & Staff" (`/sph/careers/for-faculty-staff/`) sits only in `header.masthead > div#sph-mega-menu > nav.primary-nav` under "Careers & Practicum", which is SPH-wide header chrome. The other SPH-wide links are the utility navigation and the footbar "Faculty & Staff" (`aside.footbar`, menu "Resources For"). The department's body cards ("Meet our Faculty & Staff", "Resources for Faculty") have no job words. | Yes |
| bu-dental | No unit recruiting link; "BU Human Resources" sidebar link has no job words | The Faculty & Staff page (HTTP 200) sidebar `bu_pages` menu has "Faculty Appointments" (a policy page) and "Faculty & Staff Resources". The second answers 302 to the BU SAML sign-in, which I confirmed without following. The "Related Links" widget (`aside.sidebar > div#bu-links-3`) has "BU Human Resources" to `http://www.bu.edu/hr/`. That text names HR, not jobs or careers, and goes to the HR homepage over plain http, so it fails the wording rule. | Yes |
| bu-cas | "Society of Fellows" is a fellowship programme | "Society of Fellows" sits in CAS's own primary navigation (`header.masthead > div#full-menu > nav.primary`) under "Career Development". The page (HTTP 200) describes a cross-disciplinary community of faculty, graduate students and postdoctoral scholars, with a postdoctoral scholars track. It is a programme page, not a standing positions page. Excluding it follows the harvard-eps precedent on fellowship programmes. The other "Career Development" items are for students. | Yes |
| bu-physics | "Hiring Postdoctoral Associates and Visiting Researchers" is an internal guide | The homepage (HTTP 200) has no jobs link. Its primary and segmentation navigation hold directory pages, "Faculty" (`/physics/faculty-resources/`) and "Administrative". The guide (HTTP 200) tells faculty hosts what documents an appointment needs. It is written for current faculty, not applicants. | Yes |
| bu-gms | "Networking and Job Opportunities" is a student resource | The link sits in GMS's own primary navigation under "Professional Development", which the homepage body describes as being for graduate students. The page (HTTP 200) points trainees to postdoc openings at other institutions and to outside job boards and fellowship databases. It is a career resource for students and trainees, not a GMS positions page. The "Faculty/Staff" item is behind the BU Medical Campus sign-in per the proposer; I did not request it. | Yes |
| bu-wheelock | No unit recruiting link; "Explore Career Options" is for prospective students | `https://www.bu.edu/sed/` (the record `website_url`) answers 301 to `http://www.bu.edu/wheelock/` (plain http), which I confirmed without following. On `https://www.bu.edu/wheelock/` (HTTP 200), "Explore Career Options" sits under academics and professional development in the primary navigation (prospective students). "Faculty & Staff" goes to `/wheelock/resources/faculty-staff/`, the page the proposer found behind sign-in; I did not request it. The body has no job link. | Yes |

**Result: 7 of 7 holds are justified.**

- **Note for a later batch (outside this field).** `bu-wheelock`'s `website_url` `https://www.bu.edu/sed/` redirects to a plain-http URL. That supports the proposer's suggestion to update the `website_url` to `https://www.bu.edu/wheelock/`.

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
{}
```

## Extra-evidence corrections

```json
{}
```
