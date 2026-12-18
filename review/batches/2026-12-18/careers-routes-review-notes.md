# Careers routes review: batches 26 and 27

**Summary.** I reviewed both batches on 2026-12-18 and accepted all 15 proposed routes: 7 of 7 in batch 26 (universities) and 8 of 8 in batch 27 (healthcare). No line was marked needs_evidence, conflict, rejected or duplicate. Both held items stay held: jobs.tufts.edu still timed out, and Dana-Farber already has a route.

Verdicts are in:
- [26-university-recruiting-routes/verdicts.jsonl](26-university-recruiting-routes/verdicts.jsonl)
- [27-healthcare-recruiting-routes/verdicts.jsonl](27-healthcare-recruiting-routes/verdicts.jsonl)

## Method

This was an independent review. I did not open the proposer's scripts or page copies.

- **Repository checks.** I read README.md, CONTRIBUTING.md, review/PASSES.md and the `recruiting_routes` definition in `dataset/record.schema.json`. I compared the proposals with existing routes for house style: company `official_careers_page` and `verified_board` routes, and lab, institute and academic-unit `shared_or_parent_route` routes. `scripts/check_proposals.py` passes both proposal files (format only).
- **Record checks.** Each `record_path` exists, and its `organization_id` equals `record_id`. In every record `recruiting_routes` is `[]` and `value_status.recruiting_routes` is `not_researched`, matching `current_status` and `current_value`. `git diff 4e1049a` (the base commit) shows no change to any of the 15 record files at HEAD (cab77a1) or in the working tree.
- **Source registry checks.** Each `source.url` resolves to exactly one entry in `dataset/sources.json` or the batch's `new-sources.json`. The 5 new source IDs do not collide with sources.json, with each other or with other 2026-12-18 batches' new-sources files, and no new-source URL is already registered.
- **Fetching.** Every linking page, intermediate page and route URL was fetched with curl (`-L`, generic desktop Chrome User-Agent, 40 s timeout). The saved HTML was parsed with `python3 -I` and the standard library's HTMLParser to read anchor text, href, title and H1. Nothing was logged into, submitted or accepted.
- **Browser checks.** In a new tab of the built-in browser (read only), I confirmed three things: the Boston College Cornerstone page renders as BC's career site, the rendered Mass General Brigham homepage has a Careers link, and jobs.tufts.edu does not load.
- **No vacancy details.** No job titles, counts or other vacancy details are recorded here or in the verdicts.

## Fetch log (UTC, 2026-12-18)

| URL | Fetched | Result |
|---|---|---|
| https://www.bc.edu/ | 06:08:47 | 200 |
| https://www.bc.edu/jobs | 06:08:48 | 302 → https://bc.csod.com/ux/ats/careersite/2/home?c=bc 200 |
| https://www.bu.edu/ | 06:08:48 | 200 |
| https://www.bu.edu/hr/ | 06:08:49 | 200 |
| https://www.bu.edu/hr/careers/ | 06:08:49 | 200 |
| https://www.brandeis.edu/ | 06:08:49 | 200 |
| https://www.brandeis.edu/human-resources/careers/index.html | 06:08:49 | 200 |
| https://www.harvard.edu/ | 06:08:50 | 200 |
| https://www.harvard.edu/campus/work-at-harvard/ | 06:08:50 | 200 |
| https://web.mit.edu/ | 06:08:50 | 200 |
| https://hr.mit.edu/jobs | 06:08:50 | 200 |
| https://www.northeastern.edu/ | 06:08:51 | 200 |
| https://hr.northeastern.edu/ | 06:08:51 | 200 |
| https://hr.northeastern.edu/careers/job-listings/ | 06:08:51 | 200 |
| https://www.umb.edu/ | 06:08:51 | 200 |
| https://hr.umb.edu/ | 06:08:51 | 200 |
| https://hr.umb.edu/job-seekers/ | 06:08:51 | 200 |
| https://www.tufts.edu/ | 06:08:51 | 200 |
| https://jobs.tufts.edu/ | 06:08:52 | timeout (40 s) |
| https://www.bidmc.org/ | 06:09:32 | 301 → https://bidmc.org/ 200 |
| https://bidmc.org/careers | 06:09:32 | 200 |
| https://www.childrenshospital.org/ | 06:09:32 | 200 |
| https://jobs.bostonchildrens.org/ | 06:09:32 | 200 |
| https://www.massgeneralbrigham.org/ | 06:09:33 | 200 |
| https://www.massgeneralbrigham.org/en/about/careers | 06:09:33 | 200 |
| https://www.massgeneralbrigham.org/en/about/massachusetts-general-hospital | 06:09:33 | 200 |
| https://www.massgeneralbrigham.org/en/about/brigham-and-womens-hospital | 06:09:33 | 200 |
| https://www.massgeneralbrigham.org/en/about/mass-eye-and-ear | 06:09:33 | 200 |
| https://www.massgeneral.org/ | 06:09:33 | 301 → MGB MGH page 200 |
| https://www.brighamandwomens.org/ | 06:09:33 | 301 → MGB BWH page 200 |
| https://www.masseyeandear.org/ | 06:09:34 | 301 → MGB Mass Eye and Ear page 200 |
| https://www.hebrewseniorlife.org/ | 06:09:34 | 200 |
| https://www.hebrewseniorlife.org/about-us/careers-hebrew-seniorlife | 06:09:34 | 200 |
| https://www.joslin.org/ | 06:09:34 | 301 → https://joslin.org/ 200 |
| https://joslin.org/careers | 06:09:34 | 200 |
| https://jobs.tufts.edu/ (retry) | 06:10:31 | timeout (25 s); http:// also timed out at 06:10:56 |
| https://jobs.tufts.edu/ (retry) | 06:18:12 | timeout (45 s) |

Browser checks ran between about 06:11 and 06:17 UTC:
- **Boston College.** bc.edu/jobs rendered as "Current Openings - bc" on bc.csod.com, with "Boston College Divisions", Staff Openings and Faculty Positions.
- **Mass General Brigham.** The rendered homepage has a link "Careers" with href /en/about/careers.
- **Tufts.** jobs.tufts.edu did not answer in time on two attempts.

## Judgements on the points the brief raised

**Boston College ATS.** The homepage link "Careers at BC" points to https://www.bc.edu/jobs. That URL answers one 302 to bc.csod.com/ux/ats/careersite, a Cornerstone OnDemand host, which then answers 200.
- `ats_provider: "Cornerstone OnDemand"` is supported.
- `official_careers_page` is right because route_url is on BC's own domain. The company records use `verified_board` only when route_url is the ATS URL itself.
- The locator's "HTTP 200" is the status after the redirect the locator describes.

**Parent routes (Massachusetts General Hospital, Brigham and Women's, Mass Eye and Ear).** `shared_or_parent_route` with `link_ownership: parent` is the right description, for these reasons:
- Each hospital's own domain (the record's `website_url`) answers 301 to its "About …" page on massgeneralbrigham.org.
- That page names the hospital "a founding member of Mass General Brigham" (Mass Eye and Ear: "a member of Mass General Brigham").
- That page's only careers link is "Careers" under Opportunities, pointing to the system page.

The scope says that coverage of each hospital is not established, so it does not overstate.

**Mass General Brigham's own route.** The evidence is adequate:
- The page is on the record's own `website_url` host.
- Its title and H1 are "Mass General Brigham Careers".
- It links the system's Workday board.
- The three hospital pages on the same site link to it.

The homepage link is client-rendered, so it is absent from the static HTML. That explains why the proposer cited the page itself rather than a homepage link. It is present in the rendered page.

**Other routes.** Every other route_url is the organization's own careers or job-seeker page, not a benefits, generic HR or student-jobs page. `ats_provider: null` on those is conservative, not wrong, because each route_url is the organization's own landing page.

## Notes for whoever applies the accepted lines

- **Missing route keys.** The proposed route objects leave out `evidence` and `review_status`, as in batch 21. When applying, add `evidence: [{source_id, locator}]` using the source ID that `source.url` resolves to (listed in each verdict's reason), and set `review_status: "source_checked"`.
- **Pre-existing duplicate.** `dataset/sources.json` already holds two entries for https://www.umb.edu/ (`org-home-umass-boston`, `org-id-check-umass-boston`). This batch doesn't use that URL, so it doesn't affect the batch. It is noted only because it is a duplicate in the registry.

## Held items

- **tufts-university.** The hold stands. The homepage (200) still links "Tufts Careers" to https://jobs.tufts.edu/. That host is a CNAME to jobs.tufts.edu.jibeapply.com (an iCIMS Jibe-hosted site). It timed out three times from curl (06:08, 06:10 and 06:18 UTC), and a TCP connect to one of its addresses on port 443 also failed. It timed out twice in the built-in browser. It is unreachable from here, not shown to be absent. Re-try from another network before proposing.
- **dana-farber-cancer-institute.** The hold is correct. The record already has a route (https://careers.dana-farber.org/), and `value_status.recruiting_routes` is `populated`.

## Leads (not proposed, not verified as routes)

- **Boston University.** The HR and careers pages link a SilkRoad board, jobs.silkroad.com/BU/External (staff) and /BU/Faculty. These are candidate `verified_board` routes.
- **Harvard.** The homepage also links "Jobs" to https://hr.harvard.edu/careers. It is a possible second `official_careers_page`.
- **Northeastern.** The Job Listings page links a Workday board, northeastern.wd1.myworkdayjobs.com/careers. It is a candidate `verified_board`.
- **UMass Boston.** The Job Seekers page links "Search Jobs" to employmentopportunities.umb.edu. The ATS was not identified.
- **BIDMC.** The careers page sends applicants to the parent Beth Israel Lahey Health board, jobs.bilh.org (a hospital-filtered location page). It is a candidate `shared_or_parent_route` with `link_ownership` parent.
- **Boston Children's.** Applications go through BrassRing, at sjobs.brassring.com with partnerid 368 and siteid 5205. It is a candidate `verified_board`.
- **Mass General Brigham.** The careers page links the Workday board massgeneralbrigham.wd1.myworkdayjobs.com/MGBExternal. It is a candidate `verified_board`.
- **Hebrew SeniorLife.** The careers page links the Workday board hebrewseniorlife.wd501.myworkdayjobs.com/HebrewSeniorLifeCareers.
- **Joslin.** The careers page links the iCIMS board jobs-joslin.icims.com.
