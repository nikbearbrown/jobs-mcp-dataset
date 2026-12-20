# Batch 111: academic-unit `recruiting_routes`, second pass (Northeastern University units)

Base commit: `68d6de5b1c009d6dc1873dd16f93249957bdc006` (HEAD of `dataset/2026-12-18-reviewed-batches-2`, equal to `main`; HEAD was unchanged during the run). Proposer run 2026-12-20; fetches 21:08:38 to 21:12:41 UTC.

## Summary

- **Targets:** 15 Northeastern academic units from `111-unit-route-targets.json`. All 15 records have `recruiting_routes` `[]` and `value_status.recruiting_routes` `not_researched` at the base, and `git diff 68d6de5b -- dataset/records/organizations/academic-units/` is empty.
- **Proposed: 2 lines**, one route item each. Both are `official_careers_page` with `link_ownership` `employer`:
  - northeastern-bouve
  - northeastern-cos
- No `shared_or_parent_route` lines. `ats_provider` and `board_key` are null on both.
- **Sources:**
  - 2 new `unit-page-*` entries (`new-sources.json`).
  - 0 reused (`reused-sources.json` is `{}`): neither cited URL is in `dataset/sources.json`, after normalising scheme, `www.` and trailing slash.
  - No other batch folder under review/batches/2026-12-18 lists either URL or ID.
- **Held: 13** (`held.json`). By reason:
  - Bouvé College site-wide footer link only (parent footer): 6. These are applied-psych, csd, nursing, pharm-sci, pt and public-health.
  - Body button to a Workday keyword search on the excluded host, so the target cannot be checked: 5. These are biology, chemistry, mes, physics and psychology.
  - Parent (CSSH college-wide) navigation only: 1 (policyschool).
  - No recruiting link on the unit's pages: 1 (dmsb).
- **Checker:** `python3 scripts/check_proposals.py review/batches/2026-12-18/111-academic-unit-recruiting-routes-second-pass/proposals.jsonl` printed "2 candidate lines pass format checks. Sources and claims remain unverified."
- **No vacancy details.** No file in this batch records a job title, count or vacancy detail. Scopes say only what kind of page the route is.

## Method

- **Reading.** Before starting I read the brief, the batch 97 files and its `review-notes.md`, the `recruiting_routes` item definition for `academic_unit` in dataset/record.schema.json, scripts/check_proposals.py, and the existing Northeastern routes (house style).
- **Fetching.**
  - Each request was a `curl -L` GET with at most 10 redirects and a 30 s timeout.
  - Headers were a generic desktop Chrome User-Agent plus Accept and Accept-Language only. No contact details were sent.
  - Requests went one at a time, at least 1.5 s apart. A wrapper refused the excluded hosts and stopped any host after a 403, a 429 or a challenge page. None occurred.
  - 36 requests in all; at most 5 for any one unit.
  - Hosts contacted: bouve.northeastern.edu, cos.northeastern.edu, damore-mckim.northeastern.edu and cssh.northeastern.edu.
  - Not contacted: northeastern.wd1.myworkdayjobs.com, hr.northeastern.edu, sec.gov and the other excluded hosts.
  - No browser, no login, no form, no terms accepted.
- **Parsing.** Pages are saved under `prop-111/pages/` and logged in `prop-111/fetchlog.tsv`. They were parsed with `python3 -I`, using standard-library HTMLParser scripts kept in a separate folder. For every anchor the scripts record its text, resolved href and landmark chain (header / nav / main / aside / footer, with ids, classes and aria-labels). Menu labels were read from the menu markup (the enclosing `li` and its toggle button).
- **Depth.** For each unit I read:
  - its `website_url`;
  - pages linked from its own secondary or primary menu (Faculty & Staff, Research, About, People, Resources, Opportunities and the like);
  - each candidate target.
  
  The five COS departments are single pages whose in-page menu links only to anchors on the same page, so one request each covered the whole unit site.

## Rules applied

- **Unit's own page.** The unit's own standing page for faculty, staff, postdoctoral or research positions, linked from the unit's own navigation or body, is `official_careers_page` / `employer`.
- **Parent page.** A parent page counts as `shared_or_parent_route` / `parent` only if the unit's own navigation, sidebar or body links to it with words that say jobs, careers, employment, positions, openings or faculty/staff searches.
- **Not counted:**
  - links only in parent site-wide chrome or only in a footer;
  - student-facing pages, and fellowship or admissions programmes;
  - single dated searches;
  - pages behind a login.
- **Workday.** A Workday link is held as a lead, because the Workday host is excluded and its target cannot be checked.
- **Source and target.** The cited source is the page that carries the link. The target was fetched to confirm HTTP 200, title and H1, and redirects.

## Per-line link position (proposals)

| Record | Linking page (source) | Fetched UTC | sha256 (16) | Link text | Position | Route URL | Target check | Source ID |
|---|---|---|---|---|---|---|---|---|
| northeastern-bouve | https://bouve.northeastern.edu/about/ | 2026-12-20T21:08:48Z | `9d64d9811da8bb79` | "Bouvé Human Resources" | About-section secondary menu at the top of the page body (`main > nav[aria-label="Secondary menu"]`), submenu "Bouvé Human Resources". The About page is linked as "About" from the homepage header utility menu (`ul#auxiliary-nav`). The college's own footer also links the target as "Careers". | https://bouve.northeastern.edu/about/bouve-human-resources/ | 200 at 21:08:59Z, no redirect, title "Bouvé Human Resources - Bouvé College of Health Sciences", H1 "Bouvé Human Resources", sha `eb2c8cade6ad145a` | unit-page-northeastern-bouve-about (new) |
| northeastern-cos | https://cos.northeastern.edu/ | 2026-12-20T21:10:51Z | `a565dc97bf8063b1` | "Postdoctoral Training" | Site header primary navigation (`header.site-header > nav.site-header__navigation > ul#primary-nav`), under the "Research" menu | https://cos.northeastern.edu/research/postdoctoral-training-program/ | 200 at 21:10:58Z, no redirect, title "Postdoctoral Training Program - Northeastern University College of Science", H1 "Postdoctoral Training Program", sha `88c9877b66c366ff` | unit-page-northeastern-cos-home (new) |

## New sources

| Source ID | URL | Title |
|---|---|---|
| unit-page-northeastern-bouve-about | https://bouve.northeastern.edu/about/ | Bouvé College of Health Sciences (Northeastern University): About page |
| unit-page-northeastern-cos-home | https://cos.northeastern.edu/ | College of Science (Northeastern University): homepage |

The two IDs are not in `dataset/sources.json`. The Bouvé homepage is already registered as `org-home-northeastern-bouve`, but it is not cited: on the homepage the only link to the HR page is in the footer.

## Points for the reviewer (look here first)

1. **northeastern-bouve: is the Bouvé HR page a careers page?**
   - The target is the college's human resources office page: mission, hiring philosophy, HR team, onboarding guidance and a "Work at Bouvé" block.
   - It lists no positions itself. Its "See all job openings" link goes to the Northeastern Workday board, https://northeastern.wd1.myworkdayjobs.com/careers, which is not contacted.
   - That board without a query is already a verified `verified_board` route on the northeastern-university record.
   - The college's own site footer labels the page "Careers". The About-section secondary menu (in `main`, on the college's own About pages) labels it "Bouvé Human Resources".
   - Batch 97 held this unit as footer-only. Its reviewer suggested rechecking Bouvé for other menus, which led to the secondary menu.
   - If the page reads as an HR office page rather than a careers page, hold the line. The Workday board then remains a lead for a second-item parent route once that host can be checked.
2. **northeastern-cos: is the Postdoctoral Training Program page a positions page?**
   - The page is about postdoctoral researchers employed in the college: mentoring, benefits and resources.
   - Its recruiting elements are the button "View available positions" and the link "Available Positions". Both go to a postdoctoral keyword search on the Workday board, which is not contacted.
   - It is not an admissions or fellowship programme. It covers postdoctoral roles only, and the scope says so.
   - If the reviewer treats a "training program" page as a programme rather than a route, hold the line. No faculty or staff positions page was found on the COS site.
3. **Five COS departments (Workday keyword buttons).**
   - Each department page body has a block "Interested in working with us?" with a button ("view openings" or "view open positions").
   - The buttons go to `https://northeastern.wd1.myworkdayjobs.com/careers?q=<keyword>`, with keyword biology, chemistry, marine+science, physics or psychology.
   - These are in the units' own body, with qualifying words. They are held only because the host is excluded, the target cannot be checked, and they are keyword searches.
   - Each page also has a "Postdoctoral Training Program" section with "Learn more" to the COS page in point 2. The link words do not qualify.
4. **Six Bouvé departments.** On their pages the only recruiting link is the Bouvé site-wide footer "Careers". The About-section secondary menu that links the HR page appears only on the college's About pages. The departments' own secondary menus list programmes, Faculty & Staff, Research, Experiential Learning and Contact.
5. **northeastern-policyschool.**
   - The school's own menu has "Professional Opportunities" (https://cssh.northeastern.edu/policyschool/opportunities/) under Resources, beside admissions and scholarship pages.
   - That page lists professional postings, mostly from outside organisations, for students and alumni. It is not a route to positions at the school, so it is held.
   - The CSSH "Faculty Hiring" link is only in the CSSH college-wide table-of-contents dialog, which is parent chrome. Batch 97 named it as a viable lead if school-wide navigation is accepted.
6. **northeastern-dmsb.** The school's own header mega menu links "Human Resources" to https://hr.northeastern.edu/ under "Information for" > "Faculty & staff". The text does not say jobs or careers, and the target is the university HR homepage for current staff, so it was not used and not fetched.

## Needs browser rendering

None. https://cssh.northeastern.edu/policyschool/people/ is a people-search page whose results load by script. It is a directory, not a recruiting candidate, and the rest of the school's pages were readable, so no hold rests on it.

## Hold counts by reason

| Reason | Count | Records |
|---|---|---|
| Bouvé College site-wide footer "Careers" link only (parent footer) | 6 | northeastern-applied-psych, northeastern-csd, northeastern-nursing, northeastern-pharm-sci, northeastern-pt, northeastern-public-health |
| Body button to a Workday keyword search; host excluded, target cannot be checked | 5 | northeastern-biology, northeastern-chemistry, northeastern-mes, northeastern-physics, northeastern-psychology |
| Parent (CSSH college-wide) navigation only | 1 | northeastern-policyschool |
| No recruiting link on the unit's pages | 1 | northeastern-dmsb |

## Fetch log (2026-12-20, UTC)

All 36 requests answered HTTP 200. Three had one redirect each (trailing slash or renamed path), shown as "1 → final URL". There were no 403s, 429s, challenge pages, timeouts or TLS errors, and no host was stopped.

| Fetched (UTC) | Key | URL | HTTP | Redirects | sha256 (16) |
|---|---|---|---|---|---|
| 21:08:38 | bouve-home | https://bouve.northeastern.edu/ | 200 | 0 | `b5a5cf757d3b0a2e` |
| 21:08:48 | bouve-about | https://bouve.northeastern.edu/about/ | 200 | 0 | `9d64d9811da8bb79` |
| 21:08:59 | t-bouve-hr | https://bouve.northeastern.edu/about/bouve-human-resources/ | 200 | 0 | `eb2c8cade6ad145a` |
| 21:09:35 | applied-psych-home | https://bouve.northeastern.edu/academics/school-of-community-health-and-behavioral-sciences/applied-psychology/ | 200 | 0 | `0fcee01402ac412c` |
| 21:09:39 | applied-psych-people | https://bouve.northeastern.edu/academics/school-of-community-health-and-behavioral-sciences/applied-psychology/faculty-and-staff-directory/ | 200 | 0 | `b06c77b62b5c5ab4` |
| 21:09:46 | csd-home | https://bouve.northeastern.edu/academics/school-of-clinical-and-rehabilitation-sciences/communication-sciences-and-disorders/ | 200 | 0 | `ca1dc7990cbcecd7` |
| 21:09:53 | csd-people | https://bouve.northeastern.edu/academics/school-of-clinical-and-rehabilitation-sciences/communication-sciences-and-disorders/faculty-and-staff-directory/ | 200 | 0 | `d524377ec645054f` |
| 21:09:55 | csd-research | https://bouve.northeastern.edu/academics/school-of-clinical-and-rehabilitation-sciences/communication-sciences-and-disorders/research/ | 200 | 0 | `a238bc007cd40ff3` |
| 21:09:59 | nursing-home | https://bouve.northeastern.edu/academics/school-of-nursing/ | 200 | 0 | `3e5d2095bf84ef48` |
| 21:10:03 | nursing-people | https://bouve.northeastern.edu/academics/school-of-nursing/faculty-and-staff-directory/ | 200 | 0 | `f00edd1135c096ad` |
| 21:10:05 | nursing-research | https://bouve.northeastern.edu/academics/school-of-nursing/nursing-research/ | 200 | 0 | `f1904e366d942f03` |
| 21:10:09 | pharmsci-home | https://bouve.northeastern.edu/academics/school-of-pharmacy-and-pharmaceutical-sciences/pharmaceutical-sciences/ | 200 | 1 → https://bouve.northeastern.edu/academics/school-of-pharmacy-and-pharmaceutical-sciences/pharmaceutical-and-biomedical-sciences/ | `616f9d3ceaf0b225` |
| 21:10:15 | pharmsci-people | https://bouve.northeastern.edu/academics/school-of-pharmacy-and-pharmaceutical-sciences/pharmaceutical-and-biomedical-sciences/faculty-and-staff-directory/ | 200 | 0 | `401032188f44e065` |
| 21:10:19 | pt-home | https://bouve.northeastern.edu/academics/school-of-clinical-and-rehabilitation-sciences/physical-therapy-movement-and-rehabilitation-sciences/ | 200 | 0 | `aed49329178fe401` |
| 21:10:32 | pt-people | https://bouve.northeastern.edu/academics/school-of-clinical-and-rehabilitation-sciences/physical-therapy/faculty-and-staff-directory/ | 200 | 0 | `9306cc0e7d93f402` |
| 21:10:36 | pt-research | https://bouve.northeastern.edu/academics/school-of-clinical-and-rehabilitation-sciences/physical-therapy-movement-and-rehabilitation-sciences/physical-therapy-movement-and-rehabilitation-sciences-research/ | 200 | 0 | `a2b076887910bc16` |
| 21:10:40 | ph-home | https://bouve.northeastern.edu/academics/school-of-community-health-and-behavioral-sciences/public-health-and-health-sciences/ | 200 | 0 | `f2aaecf466a0261f` |
| 21:10:43 | ph-people | https://bouve.northeastern.edu/academics/school-of-community-health-and-behavioral-sciences/public-health-and-health-sciences/faculty-and-staff-directory/ | 200 | 0 | `9eedfe7e67e298db` |
| 21:10:45 | ph-research | https://bouve.northeastern.edu/academics/school-of-community-health-and-behavioral-sciences/public-health-and-health-sciences/health-sciences-research/ | 200 | 0 | `3a897c806969e678` |
| 21:10:51 | cos-home | https://cos.northeastern.edu/ | 200 | 0 | `a565dc97bf8063b1` |
| 21:10:58 | cos-postdoc | https://cos.northeastern.edu/research/postdoctoral-training-program/ | 200 | 0 | `88c9877b66c366ff` |
| 21:11:13 | bio-home | https://cos.northeastern.edu/biology | 200 | 1 → https://cos.northeastern.edu/biology/ | `08f05f9bdf621c48` |
| 21:11:30 | chem-home | https://cos.northeastern.edu/chemistry-chemical-biology/ | 200 | 0 | `ab62c1c1790c9bc2` |
| 21:11:35 | mes-home | https://cos.northeastern.edu/marine-environmental-sciences/ | 200 | 0 | `6fa0b84fbb27710b` |
| 21:11:37 | phys-home | https://cos.northeastern.edu/physics/ | 200 | 0 | `f0e5e693680c24df` |
| 21:11:39 | psych-home | https://cos.northeastern.edu/psychology | 200 | 1 → https://cos.northeastern.edu/psychology/ | `4707529c50fcf58f` |
| 21:11:51 | dmsb-home | https://damore-mckim.northeastern.edu/ | 200 | 0 | `33671481b4b61ae8` |
| 21:12:02 | dmsb-explore | https://damore-mckim.northeastern.edu/explore/ | 200 | 0 | `244a0a3d66b50e20` |
| 21:12:04 | dmsb-offices | https://damore-mckim.northeastern.edu/offices-and-locations/ | 200 | 0 | `5ff136c4d35855a4` |
| 21:12:10 | dmsb-resources | https://damore-mckim.northeastern.edu/resources/ | 200 | 0 | `fffda892284f90b3` |
| 21:12:13 | dmsb-finance | https://damore-mckim.northeastern.edu/finance/ | 200 | 0 | `5164fe2b0881ea98` |
| 21:12:19 | policy-home | https://cssh.northeastern.edu/policyschool/ | 200 | 0 | `3d5429e8435cfc01` |
| 21:12:26 | policy-opps | https://cssh.northeastern.edu/policyschool/opportunities/ | 200 | 0 | `fb9c73984702367f` |
| 21:12:33 | policy-people | https://cssh.northeastern.edu/policyschool/people/ | 200 | 0 | `d41143e73ee13ae2` |
| 21:12:37 | policy-univres | https://cssh.northeastern.edu/policyschool/university-resources/ | 200 | 0 | `1589fcb74b8defae` |
| 21:12:41 | policy-about | https://cssh.northeastern.edu/policyschool/about/ | 200 | 0 | `6274822fee91015b` |

Requests per unit:
- **Shared college pages:** bouve-home, bouve-about and t-bouve-hr serve all seven Bouvé units; cos-home and cos-postdoc serve all six COS units.
- **Bouvé units:** applied-psych 2, csd 3, nursing 3, pharm-sci 2, pt 3, public-health 3.
- **COS departments:** biology, chemistry, mes, physics and psychology 1 each.
- **Other units:** dmsb 5, policyschool 5.

## Rights and privacy

- Page copies are kept only in the session scratch folder; only sha256 prefixes are recorded here.
- The reuse basis ("public navigation link to a recruiting page named in the locator only") fits what is taken.
- No person's names, rooms, phone numbers or emails appear in locators, reasons or these notes.
