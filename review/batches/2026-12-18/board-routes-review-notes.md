# Board routes review: batches 41 and 42

**Summary.** I reviewed both batches on 2026-12-18 and accepted all 7 proposal lines: 3 of 3 in batch 41 (universities) and 4 of 4 in batch 42 (healthcare). Those lines add 8 route items. No line was marked needs_evidence, conflict, rejected or duplicate. All three held items stay held: Harvard and Tufts in batch 41, and Joslin in batch 42.

Verdicts are in:
- [41-university-board-routes/verdicts.jsonl](41-university-board-routes/verdicts.jsonl)
- [42-healthcare-board-routes/verdicts.jsonl](42-healthcare-board-routes/verdicts.jsonl)

Two points need attention when the lines are applied:
- **Hebrew SeniorLife locator.** The proposer's locator says Workday refused scripted fetches with HTTP 429. This board answered my curl with HTTP 200, so that remark is not accurate for this host. The verdict's `checked_locator` gives corrected wording; pass it with `--locator-override` if wanted.
- **Missing route keys.** The proposed items leave out `evidence` and `review_status`. Append mode adds both.

## Method

This was an independent review. I did not open the proposer's scripts or page copies. My own page copies and parser were kept in a separate scratch folder and are not part of the repository.

- **Repository checks.** I read README.md, CONTRIBUTING.md, review/PASSES.md, the `recruiting_routes` definition in `dataset/record.schema.json` and the batch 26/27 review notes. I compared the proposals with every existing `verified_board` and `shared_or_parent_route` item in `dataset/records/organizations`. `scripts/check_proposals.py` passes both proposal files (format only).
- **Record checks.** Each `record_path` exists, and its `organization_id` equals `record_id`. In each record `value_status.recruiting_routes` is `populated`, and `recruiting_routes` equals the proposal's `current_value` exactly: one `official_careers_page` item whose `route_url` is the line's `source.url`. No proposed `route_url` is on the record or anywhere else in `dataset/records`. HEAD moved from e0cbaa4 to 2965a5e during the review; `git diff e0cbaa4` shows no change to any of the 7 record files.
- **Source registry checks.** Each `source.url` resolves to exactly one entry: Mass General Brigham's to `org-route-mass-general-brigham-1` in `dataset/sources.json`, and the other six to the batch's `new-sources.json`. The 6 new source IDs are not in `dataset/sources.json` at 2965a5e or in any other 2026-12-18 batch's new-sources file. None of their URLs is already registered, even ignoring `www.` and a trailing slash. Each entry has the same five keys as existing entries and uses the existing `official_organization_page` type.
- **Fetching.** Every linking page and route URL was fetched with curl (`-L`, generic desktop Chrome User-Agent, 40 s timeout). The saved HTML was parsed with `python3 -I` and the standard library's HTMLParser to read anchor text, href, title and H1. I checked DNS CNAMEs with `dig`.
- **Browser checks.** Workday boards, the BIDMC location page, the BrassRing board and the held items were opened in my own new tab of the built-in browser, read only. Page state was read with short read-only scripts. I did not click any cookie banner, sign in, apply or submit anything.
- **No vacancy details.** No job titles, counts or other vacancy details are recorded here or in the verdicts.

## Fetch log (UTC, 2026-12-18)

| URL | Fetched | Result |
|---|---|---|
| https://www.bu.edu/hr/careers/ | 06:26:52 | 200 |
| https://jobs.silkroad.com/BU/External | 06:26:53 | 200 |
| https://jobs.silkroad.com/BU/Faculty | 06:26:53 | 200 |
| https://www.bu.edu/hr/ | 06:26:53 | 200 |
| https://hr.northeastern.edu/careers/job-listings/ | 06:26:54 | 200 |
| https://northeastern.wd1.myworkdayjobs.com/careers | 06:26:54 | 429 (curl) |
| https://hr.umb.edu/job-seekers/ | 06:26:54 | 200 |
| https://employmentopportunities.umb.edu/boston/en-us/listing/ | 06:26:54 | 200 |
| https://employmentopportunities.umb.edu/ | 06:26:55 | 302 → /en-us/listing/ 200 (same PageUp instance) |
| https://www.bidmc.org/ | 06:27:01 | 301 → https://bidmc.org/ 200 |
| https://bidmc.org/careers | 06:27:01 | 200 |
| https://jobs.bilh.org/bidmc | 06:27:01 | 301 → https://jobs.bilh.org/locations/beth-israel-deaconess-medical-center/ 200 |
| https://jobs.bilh.org/locations/beth-israel-deaconess-medical-center/ | 06:27:02 | 200 |
| https://jobs.bilh.org/ | 06:27:02 | 200 |
| https://www.bilh.org/ | 06:27:02 | 301 → https://bilh.org/ 200 |
| https://www.childrenshospital.org/ | 06:27:02 | 200 |
| https://jobs.bostonchildrens.org/ | 06:27:03 | 200 |
| https://sjobs.brassring.com/TGnewUI/Search/Home/Home?partnerid=368&siteid=5205 | 06:27:03 | 200 |
| https://www.massgeneralbrigham.org/en/about/careers | 06:27:04 | 200 |
| https://massgeneralbrigham.wd1.myworkdayjobs.com/MGBExternal | 06:27:04 | 429 (curl) |
| https://www.hebrewseniorlife.org/about-us/careers-hebrew-seniorlife | 06:27:04 | 200 |
| https://hebrewseniorlife.wd501.myworkdayjobs.com/HebrewSeniorLifeCareers | 06:27:04 | 200 (curl) |
| https://www.harvard.edu/ | 06:27:05 | 200 |
| https://hr.harvard.edu/careers | 06:27:05 | 403 (curl) |
| https://www.tufts.edu/ | 06:27:05 | 200 |
| https://joslin.org/careers | 06:27:05 | 200 |
| https://jobs-joslin.icims.com/jobs/intro | 06:27:05 | 504 |
| https://jobs.tufts.edu/ | 06:27:18 | timeout (40 s) |

Browser checks (built-in browser, own tab):

| URL | Time | What rendered |
|---|---|---|
| northeastern.wd1.myworkdayjobs.com/careers | 06:29:23 | Title "Search for Jobs", heading "Careers", logo alt "Northeastern University", Northeastern's description text, job search; canonical = route_url |
| massgeneralbrigham.wd1.myworkdayjobs.com/MGBExternal | 06:29:37 | Workday job search with Mass General Brigham's description text; canonical = route_url; no document title set |
| hebrewseniorlife.wd501.myworkdayjobs.com/HebrewSeniorLifeCareers | 06:29:54 | "Welcome to Hebrew SeniorLife Careers!", og:title "Hebrew SeniorLife", job search; canonical = route_url |
| jobs.bilh.org/bidmc | 06:30:08 | Redirected to the BIDMC location page; list section "Careers at Beth Israel Deaconess Medical Center", each listing card shown names BIDMC as its location |
| hr.harvard.edu/careers | 06:30:32 | Loads: title "Careers \| Human Resources", H1 "Careers" |
| jobs-joslin.icims.com/jobs/intro | about 06:31 | HTTP 504 ("The request could not be satisfied") |
| jobs.tufts.edu | about 06:31 to 06:35 | Did not answer in time, twice |
| sjobs.brassring.com (partnerid 368, siteid 5205) | 06:36:56 | Heading "Boston Children's Hospital Careers", keyword search, no sign-in wall |

DNS (06:3x UTC): `employmentopportunities.umb.edu` is a CNAME to `…careersite.pageuppeople.com`. `jobs.bilh.org` is a CNAME to `wp.wpenginepowered.com`, a WordPress host and not an ATS. `jobs.bostonchildrens.org` is a CNAME to `bch.cdn.findly.com`.

## What I saw, by line

**Boston University (41).** The careers page links three things:
- "Open Positions" and "External Staff Applicants" go to `jobs.silkroad.com/BU/External`.
- "Faculty Applicants" goes to `jobs.silkroad.com/BU/Faculty`.

The BU HR homepage also links "Open Positions" to the External board. Both boards have:
- the title "Boston University - Boston University Talent Recruitment Services"
- the H1 "Boston University"
- an og:url on jobs.silkroad.com

The images on both boards sit under one SilkRoad customer account, with a separate portal for each board. Two `verified_board` items are right, and the board_key needs the portal segment to tell them apart.

**Northeastern (41).** The Job Listings page links "External Applicants" to the Workday board. "Internal Applicants" goes to a myworkday.com task instead. The board renders as Northeastern's own Workday site (tenant `northeastern`).

**UMass Boston (41).** The Job Seekers page links "Search Jobs" exactly to the proposed URL. The board is PageUp, on four counts:
- the page title is "Page Up - UMass Boston"
- its login and subscribe links go to pageuppeople.com instance 822
- it loads "powered-by-pageup" assets
- its host is a CNAME to PageUp's career-site service

The route URL is therefore the ATS board on the university's own subdomain, so `verified_board` is right. The bare host redirects to `/en-us/listing/`, which serves the same instance; the linked `/boston/en-us/listing/` path is the one to keep.

**BIDMC (42).** The careers page links "Search Careers & Apply" to the BILH location page and "Search Careers" to `jobs.bilh.org/bidmc`, which answers 301 to that page. A footer "Search Careers & Apply" goes to the bare `jobs.bilh.org`.

Two pages confirm that BILH is the parent:
- The BIDMC careers page says BIDMC is part of a large health care system, Beth Israel Lahey Health, and invites applicants to explore all opportunities there, "including jobs at BIDMC".
- bilh.org's homepage lists Beth Israel Deaconess Medical Center among its hospitals and links to bidmc.org.

The location page is filtered to BIDMC. It is headed "Careers at Beth Israel Deaconess Medical Center", and each listing card shown names BIDMC. A separate "Search all locations" link leads to the system-wide search.

`shared_or_parent_route`, `link_ownership: parent` and null ATS fields match the existing Mass General Brigham hospital routes. jobs.bilh.org is a WordPress career site, not the ATS itself.

**Boston Children's (42).** The careers site's two "Log In" links point exactly to the proposed BrassRing URL, and its job links use the same partnerid and siteid. The board's own config names "Boston Childrens Hospital" as the partner. It renders a public search page without signing in.

**Mass General Brigham (42).** The careers page links the MGBExternal board twice; the link text is the URL itself. The board renders as MGB's own Workday site (tenant `massgeneralbrigham`).

**Hebrew SeniorLife (42).** The careers page links "View Open Positions" and "Find Jobs and Apply Today" to the Workday board. The board answered curl with 200 and renders as Hebrew SeniorLife's own Workday site. Only the locator's 429 remark is off.

## Field conventions

- **route_type.** Existing records use `verified_board` only when the route URL is the ATS board itself. All 6 `verified_board` items here meet that: the SilkRoad, Workday and BrassRing boards on vendor hosts, and the PageUp board on a vanity CNAME. The BIDMC item points to the parent system's career site, so it is correctly a `shared_or_parent_route`.
- **ats_provider.** "SilkRoad", "Workday", "PageUp" and "BrassRing" follow the existing vendor-name style ("Lever", "Rippling", "Cornerstone OnDemand").
- **board_key.** Only one existing route sets a board_key: Lever, set to the account slug. The Rippling, Polymer, Gem and other routes leave it null even where a slug exists. No change is needed to accept these lines, but a convention would help:
  - Workday `tenant/site` (`northeastern/careers`, `massgeneralbrigham/MGBExternal`, `hebrewseniorlife/HebrewSeniorLifeCareers`) is the same pair Workday uses in its job-search API path. It leaves out the `wd1`/`wd501` shard, which route_url keeps.
  - SilkRoad `BU/External` and `BU/Faculty` are account/portal, which the two boards need to stay distinct.
  - BrassRing `partnerid=368&siteid=5205` is clear but in query-string style. `368/5205` would match the slash style, though the current form explains itself, so I would keep it.
  - UMass Boston's null is conservative; PageUp instance `822` is available if a key is wanted.
  - If the maintainers want one rule, document it in the schema description before more boards are added.
- **scope.** The wording follows the batch 21 style. The BIDMC scope could name "Beth Israel Lahey Health", as the MGB hospital scopes name Mass General Brigham; this is optional.

## Held items (spot-checked)

- **harvard-university (41).** The hold stands because nothing was proposed. curl also got 403 from `hr.harvard.edu/careers`, but the page loads in the browser. The harvard.edu homepage links "Jobs" to it, and it links an external staff search at `careers.harvard.edu`. This is a lead for a later batch, not checked further.
- **tufts-university (41).** The hold stands. The homepage still links "Tufts Careers" to `jobs.tufts.edu`, which timed out once from curl and twice in the browser. It is unreachable from here, not shown to be absent.
- **joslin-diabetes-center (42).** The hold stands. The careers page links "Search Careers & Apply" and "Search Careers" to `jobs-joslin.icims.com/jobs/intro`, which returned 504 to both curl and the browser. The BILH career site's footer also lists Joslin Diabetes Center, linking the same iCIMS host, so a BILH parent route would not avoid the outage.

## Leads (not proposed, not verified as routes)

- **BILH's ATS.** The BIDMC location page's job cards link to `bilh.wd1.myworkdayjobs.com/External`. That is BILH's Workday tenant and would be a parent-system board, not BIDMC's own.
- **Harvard.** `hr.harvard.edu/careers` and `careers.harvard.edu`, as above.
