# Batch 108: academic-unit `recruiting_routes`, second pass (Harvard units)

Base commit: `68d6de5b1c009d6dc1873dd16f93249957bdc006` (HEAD of `dataset/2026-12-18-reviewed-batches-2`, equal to `main`; HEAD did not move during the run). Proposer run 2026-12-20; fetches 21:08:31 to 21:15:57 UTC.

## Summary

- **Targets:** 27 Harvard academic units, all held in batch 97. All 27 have `recruiting_routes` `[]` with status `not_researched` at the base, and in each `organization_id` equals `record_id`.
- **Proposed: 2 lines.** Each has one route, typed `official_careers_page` with link_ownership `employer`:
  - `harvard-hls`
  - `harvard-scrb`
- **Shared or parent routes:** none proposed.
- **Held: 25** (`held.json`). Every target is either proposed or held, never both.
- **Sources:**
  - 1 new source in `new-sources.json`: `unit-page-harvard-hls-staff-dashboard`.
  - 1 reused source in `reused-sources.json`: `org-home-harvard-scrb`. It needs the widened reuse line given below.
- **Checker:** `python3 scripts/check_proposals.py review/batches/2026-12-18/108-academic-unit-recruiting-routes-second-pass/proposals.jsonl` printed "2 candidate lines pass format checks. Sources and claims remain unverified."
- **No vacancy details:** no file in this batch records job titles, counts or other vacancy details, or any person's name, email, phone or room. Scopes say only what kind of page each route is.

### Held, by reason

| Reason | Count | Units |
|---|---|---|
| Only link is in the parent school's site-wide navigation (SEAS off-canvas "Shortcuts" menu) | 7 | harvard-seas-applied-math, -applied-physics, -bioengineering, -cs, -ece, -ese, -msme |
| Only link is in the parent school's site-wide footer (Harvard Chan "Jobs") | 7 | harvard-hsph-environmental-health, -epidemiology, -hpm, -iid, -molecular-metabolism, -nutrition, -sbs |
| No recruiting link on the unit's pages read | 6 | harvard-government, harvard-hms-bcmp, harvard-hms-ghsm, harvard-hms-immunology, harvard-hms-neurobiology, harvard-hms-sysbio |
| Only link is in the unit's own footer | 1 | harvard-radcliffe |
| Candidate target is on an excluded (refused) host | 1 | harvard-hms-genetics (postdoc.hms.harvard.edu) |
| Unit site is on an excluded host | 1 | harvard-math (www.math.harvard.edu, not fetched) |
| Target is not a recruiting page (fellowship programmes plus undergraduate employment, unchanged since batch 97's rejection) | 1 | harvard-eps |
| Student-facing link only | 1 | harvard-hms-microbiology |

### Needs browser rendering

None. Every page fetched answered with server-rendered HTML.

## Method

- **Reading.** I read the brief and the batch 97 folder: proposals, new and reused sources, held items, notes and review notes. I also read the `recruiting_routes` item definition in `dataset/record.schema.json` and `scripts/check_proposals.py`. I did not open any other proposer or reviewer scratch folder.
- **Fetching.**
  - Tool: curl `-L`, at most 10 redirects, 30 s timeout.
  - Headers: a generic desktop Chrome User-Agent with Accept and Accept-Language only. No contact details were sent.
  - Pace: one request at a time, at least 1.3 s apart.
  - Not used: no browser, login, form or terms.
  - Excluded hosts were refused by the fetch script itself. None of them was contacted: `www.math.harvard.edu`, `hms.harvard.edu`, `postdoc.hms.harvard.edu`, `hr.harvard.edu`, `gsas.harvard.edu`, `www.fas.harvard.edu`, `sec.gov` and the other listed hosts.
  - Per-unit cap: at most 7 requests per unit. The largest were 6 for harvard-hls and 5 each for harvard-radcliffe and harvard-eps.
- **Parsing.**
  - Pages are saved in the proposer scratch folder and parsed with `python3 -I`, using a standard-library HTMLParser script kept in a separate folder.
  - For every anchor the script read the link text, the resolved href and the landmark chain from the HTML: header, nav, main, aside, footer and role or aria-label containers, with ids and classes.
  - For both proposed links, the enclosing menu was checked in the raw HTML.
- **Scope of this pass.** For each unit I re-read the `website_url` page. I then read pages linked from the unit's own navigation or body: About, People, Staff, Faculty & Research, Resources, Training, Fellowships, Administrative Support and Staff Dashboard, whichever exist. I followed only links found on those pages and guessed no URLs.
- **Rules applied** (brief, rules 1 to 6):
  - **What counts.** A route counts only if all of these hold:
    - it is the unit's own standing positions page, linked from the unit's own navigation or body;
    - or it is a parent page linked from the unit's own navigation or body with jobs or careers wording.
  - **Held as links.** A link that sits only in parent site-wide chrome, or only in a footer (including the unit's own footer), is held.
  - **Held as pages.** These are held too:
    - student-facing pages;
    - fellowship or training-grant programmes;
    - single dated searches;
    - forms;
    - pages on refused hosts.
- **Route fields.**
  - `route_url` is the final URL after redirects. Both proposed targets answered with no redirect.
  - `ats_provider` and `board_key` are null, because neither route is on an applicant-tracking host.
  - The other fields are set as follows: `verified_on` 2026-12-20, `verification_status` verified and `geography_scope` [].
  - `evidence` and `review_status` are omitted; the applier adds them.

## Page choice per proposed line

| Record | Linking page (source) | Fetched UTC | sha256 (16) | Link text | Position | Route URL | Target check | Source ID |
|---|---|---|---|---|---|---|---|---|
| harvard-hls | https://hls.harvard.edu/staff-dashboard/ | 2026-12-20T21:10:08Z | `1d6b4d732cf0df73` | "Careers at HLS" | page body (main#content), card grid headed "Explore Resources for HLS Staff". The page is linked as "Staff Dashboard" in the top-links list of the HLS main menu (nav#menu) on the homepage (21:09:54Z, `de8e7a7af25a222d`). The HLS footer also links the target as "Work at HLS". | https://hls.harvard.edu/staff-dashboard/human-resources/careers-at-hls/ | HTTP 200 at 21:10:18Z, no redirect, `c6ff8b6402592b9c`, title 'Careers at Harvard Law School - Harvard Law School \| Harvard Law School', H1 'Careers at Harvard Law School' | unit-page-harvard-hls-staff-dashboard (new) |
| harvard-scrb | https://hscrb.harvard.edu/ | 2026-12-20T21:08:31Z | `aceb13ee04616fcd` | "Career Opportunities" | the site's flyout navigation (aside.bc-c-flyout-wrapper > nav aria-label "Site Navigation", opened by the header "Navigation Menu Toggle"), in the secondary menu list after the About, Faculty and Research, Education and Training and Resources groups. The site footer also links it. | https://hscrb.harvard.edu/jobs/ | HTTP 200 at 21:08:39Z, no redirect, `6d247809af622384`, title 'Career Opportunities \| HSCRB', H1 'Career Opportunities'. Sections cover faculty and academic appointments, graduate and postdoctoral training, research assistants and administrative or lab staff. | org-home-harvard-scrb (reused) |

## Points for the reviewer

1. **harvard-hls is reached in two clicks.**
   - The path is the homepage main menu "Staff Dashboard", then the "Careers at HLS" card in the Staff Dashboard body.
   - Batch 97's reviewer accepted two-click paths whose first step is in the unit's own navigation.
   - HLS is the unit, so nav#menu and the Staff Dashboard body are its own.
   - The Staff Dashboard is a public page (HTTP 200, no login) of resources for HLS staff.
   - The target is the HLS Human Resources careers page. It does not say whether faculty roles are covered, so the scope does not claim them.
   - Its "Current Job Openings" link goes to https://careers.harvard.edu/jobs-hls. That URL answered HTTP 504 (Azure Application Gateway "Gateway Time-out") at 21:10:36 and again on the one allowed retry at 21:11:10 UTC. No parent route was added, and careers.harvard.edu was not contacted again.
   - The menu items "Private Sector Jobs" and "Public Sector Jobs" are student job resources.
2. **harvard-scrb follows the batch 97 reviewer's lead.**
   - That reviewer found the link in the flyout site navigation as well as the footer, and called the footer-only hold over-cautious.
   - The flyout is HSCRB's own main menu (WordPress `bc-c-flyout-nav`).
   - The "Join the HSCRB Faculty" link in the "Faculty and Research" group leads to a page for a single search, not a standing page, so it was not used.
   - HSCRB pages carry a per-minute asset version string (`ver=YYYYMMDDHHMM`), so a refetch will not match the sha256. Batch 104's reviewer saw the same thing on this site.
3. **harvard-radcliffe is the strongest footer-only lead.**
   - "Careers" appears only in the Radcliffe site footer on all five pages read.
   - The target https://www.radcliffe.harvard.edu/radcliffe-careers (HTTP 200, H1 'Radcliffe Careers') is the unit's own careers page. It points to the university careers site.
   - It is held under rule 2. If the owner accepts a unit's own footer, or accepts citing a target page whose H1 names the unit, it is ready to propose as `official_careers_page` / `employer`.
4. **The harvard-hsph-iid "Postdoctoral Training" page is borderline and held.**
   - It is in the department's own subpages menu under Training.
   - It gives standing instructions to prospective postdocs: contact lab heads directly. It then lists resources.
   - Its title and heading do not say positions or employment, so I held it rather than propose it.
5. **harvard-hms-genetics has a lead on a refused host.**
   - Its own main navigation and sidebar link "Postdoctoral Positions at HMS" to https://postdoc.hms.harvard.edu/postdocopps, which was not fetched because the host is excluded.
   - If it were reachable, it would be a school-wide postdoc listing (`shared_or_parent_route` / `parent`), not the unit's own page.
6. **harvard-eps is unchanged.** The homepage and the Employment Opportunities page have the same sha256 as in batch 97 (`8e5bbac1656ce6ad`, `c7c053b055077382`), so the batch 97 rejection still applies.
7. **HSPH and SEAS repeat the batch 97 holds.**
   - Each department's own subpages menu, People and Faculty pages were read this time and have no recruiting link.
   - The only links are the Harvard Chan site-wide footer "Jobs" to https://hsph.harvard.edu/office/human-resources/, and the SEAS off-canvas "Shortcuts" link "Employment & Jobs" to https://seas.harvard.edu/about-us/employment-jobs. Both are parent site-wide chrome.
   - Several HSPH departments link fellowship or training-grant pages (Epidemiology T32, Nutrition Fellowships, SBS Cancer Prevention). These are excluded as fellowship programmes.
8. **The sysbio challenge flag was a false alarm.** The fetch script's challenge-marker check fired on sysbio.med.harvard.edu, because Squarespace page JSON includes reCAPTCHA settings. Every response was HTTP 200 with full content, so no host was blocked.

## Fetch log summary

- 85 requests in total: 83 answered HTTP 200 and 2 answered HTTP 504.
- The two 504s were both https://careers.harvard.edu/jobs-hls: the first try, then the one retry after more than 10 s.
- There were no 403s, 429s, bot checks, CAPTCHAs or login walls, so no host was stopped for refusal.
- There was one redirect: micro.hms.harvard.edu/bulletin-board/resources → /resources-0.

## Reused sources: current and widened reuse lines

To accept the harvard-scrb line, widen this source's `reuse` line exactly as shown. Every existing exclusion is kept. The current text is from `dataset/sources.json` at the base. No other pending batch in `review/batches/2026-12-18/` reuses this ID; batch 104 cites a different HSCRB URL.

| Source ID | Record | Current reuse | Widened reuse |
|---|---|---|---|
| org-home-harvard-scrb | harvard-scrb | Name, link and a short paraphrased self-description (page meta description) only; no other page text. | Name, link, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no other page text. |

## New sources

| Source ID | URL | Title |
|---|---|---|
| unit-page-harvard-hls-staff-dashboard | https://hls.harvard.edu/staff-dashboard/ | Harvard Law School (Harvard University): Staff Dashboard page |

After normalising scheme, `www` and the trailing slash, this ID, URL and title are not in `dataset/sources.json` at the base. No `new-sources.json` or `reused-sources.json` in a pending batch under `review/batches/2026-12-18/` lists this URL. Batch 97's `held.json` mentions only the target URL under this path.

## Fetch log (UTC, 2026-12-20)

Keys name the unit page that was fetched. `-t-` marks a route target and `-t2-` a second-route candidate.

| Fetched (UTC) | Key | URL | HTTP | Redirects → final URL | sha256 (16) |
|---|---|---|---|---|---|
| 21:08:31 | scrb-home | https://hscrb.harvard.edu/ | 200 | 0 | `aceb13ee04616fcd` |
| 21:08:39 | scrb-t-jobs | https://hscrb.harvard.edu/jobs/ | 200 | 0 | `6d247809af622384` |
| 21:08:44 | radcliffe-home | https://www.radcliffe.harvard.edu/ | 200 | 0 | `aa0c05fbe9dfb7b0` |
| 21:08:54 | radcliffe-researchers | https://www.radcliffe.harvard.edu/opportunities-for-researchers | 200 | 0 | `f4ac289ab08a3302` |
| 21:09:00 | radcliffe-about | https://www.radcliffe.harvard.edu/about-the-institute | 200 | 0 | `a0143d566175cd89` |
| 21:09:42 | radcliffe-t-careers | https://www.radcliffe.harvard.edu/radcliffe-careers | 200 | 0 | `c65fb4e11d65c51e` |
| 21:09:50 | radcliffe-contact | https://www.radcliffe.harvard.edu/about-the-institute/contact | 200 | 0 | `77d5cd5201a03218` |
| 21:09:54 | hls-home | https://hls.harvard.edu/ | 200 | 0 | `de8e7a7af25a222d` |
| 21:10:01 | hls-about | https://hls.harvard.edu/about/ | 200 | 0 | `205097b3a0154bd9` |
| 21:10:08 | hls-staffdash | https://hls.harvard.edu/staff-dashboard/ | 200 | 0 | `1d6b4d732cf0df73` |
| 21:10:18 | hls-t-careers | https://hls.harvard.edu/staff-dashboard/human-resources/careers-at-hls/ | 200 | 0 | `c6ff8b6402592b9c` |
| 21:10:36 | hls-t2-harvardcareers | https://careers.harvard.edu/jobs-hls | 504 | 0 | `9b2706ee7f39bb63` |
| 21:11:10 | hls-t2-harvardcareers-retry | https://careers.harvard.edu/jobs-hls | 504 | 0 | `9b2706ee7f39bb63` |
| 21:11:35 | eps-home | https://eps.harvard.edu/ | 200 | 0 | `8e5bbac1656ce6ad` |
| 21:11:40 | eps-t-employment | https://eps.harvard.edu/about/employment-opportunities/ | 200 | 0 | `c7c053b055077382` |
| 21:11:43 | eps-about | https://eps.harvard.edu/about/ | 200 | 0 | `a863093bcea5eae8` |
| 21:11:45 | eps-people | https://eps.harvard.edu/people/ | 200 | 0 | `abf76dfc3bba4aaa` |
| 21:11:49 | eps-resources | https://eps.harvard.edu/about/resources/ | 200 | 0 | `c0e3c5c40edd208f` |
| 21:11:53 | gov-home | https://www.gov.harvard.edu/ | 200 | 0 | `34fa686bbd3b158b` |
| 21:12:02 | gov-adminoffices | https://www.gov.harvard.edu/about/administrative-offices/ | 200 | 0 | `37980460fc87678e` |
| 21:12:06 | gov-contact | https://www.gov.harvard.edu/about/contact/ | 200 | 0 | `0d61fad11999655e` |
| 21:12:08 | gov-deptlife | https://www.gov.harvard.edu/about/department-life/ | 200 | 0 | `39c76d830d927411` |
| 21:12:13 | bcmp-home | https://bcmp.hms.harvard.edu/ | 200 | 0 | `14feb05d13eabfa1` |
| 21:12:17 | bcmp-adminsupport | https://bcmp.hms.harvard.edu/resources/administrative-support | 200 | 0 | `c3d9c0f1e202bb1d` |
| 21:12:19 | bcmp-trainees | https://bcmp.hms.harvard.edu/resources/resources-post-docs-and-grad-students | 200 | 0 | `8764dc347dc5339d` |
| 21:12:22 | genetics-home | https://genetics.hms.harvard.edu/ | 200 | 0 | `e91906f801d8531b` |
| 21:12:26 | genetics-resources | https://genetics.hms.harvard.edu/resources | 200 | 0 | `90b07bf4fdb2873c` |
| 21:12:28 | genetics-businessoffice | https://genetics.hms.harvard.edu/resources/business-office | 200 | 0 | `ccf521e925dfbb94` |
| 21:12:30 | genetics-links | https://genetics.hms.harvard.edu/resources/links | 200 | 0 | `fce67985a3f672ab` |
| 21:12:33 | ghsm-home | https://ghsm.hms.harvard.edu/ | 200 | 0 | `b5f97e69cc699f9d` |
| 21:12:38 | ghsm-people | https://ghsm.hms.harvard.edu/people | 200 | 0 | `a797bdfaa553f429` |
| 21:12:40 | immunology-home | https://immunology.hms.harvard.edu/ | 200 | 0 | `59d6ae8f034e62a3` |
| 21:12:46 | immunology-postdocs | https://immunology.hms.harvard.edu/postdoctoral-fellows | 200 | 0 | `a89d17074f380030` |
| 21:12:48 | immunology-staff | https://immunology.hms.harvard.edu/people/staff | 200 | 0 | `8bc31a65afbc7633` |
| 21:12:51 | micro-home | https://micro.hms.harvard.edu/ | 200 | 0 | `f82aa167b77ba29f` |
| 21:12:58 | micro-researchpositions | https://micro.hms.harvard.edu/academics/research-positions | 200 | 0 | `1c963beab4a1738d` |
| 21:13:00 | micro-adminsupport | https://micro.hms.harvard.edu/resources/administrative-support | 200 | 0 | `b9477f796ea49b46` |
| 21:13:01 | micro-bulletin | https://micro.hms.harvard.edu/bulletin-board/resources | 200 | 1 → https://micro.hms.harvard.edu/resources-0 | `34883d3cfee9b91d` |
| 21:13:09 | neuro-home | https://neuro.hms.harvard.edu/ | 200 | 0 | `d5649b37067e9d3d` |
| 21:13:12 | neuro-lifedept | https://neuro.hms.harvard.edu/life-department | 200 | 0 | `155e1694a28ad378` |
| 21:13:15 | sysbio-home | https://sysbio.med.harvard.edu/ | 200 | 0 | `c1575acf4620ad38` |
| 21:13:21 | sysbio-staffoverview | https://sysbio.med.harvard.edu/staff-overview | 200 | 0 | `15683cd755b54f0a` |
| 21:13:23 | sysbio-postdocoverview | https://sysbio.med.harvard.edu/postdocoverview | 200 | 0 | `afa12529210706eb` |
| 21:13:25 | sysbio-facultyoverview | https://sysbio.med.harvard.edu/about-our-faculty | 200 | 0 | `18bb203314da7c2a` |
| 21:13:34 | eh-home | https://hsph.harvard.edu/department/environmental-health/ | 200 | 0 | `6229f62d8bf6150d` |
| 21:13:38 | eh-about | https://hsph.harvard.edu/department/environmental-health/about/ | 200 | 0 | `9b5d2ee84d1cc14a` |
| 21:13:42 | eh-staff | https://hsph.harvard.edu/department/environmental-health/about/staff/ | 200 | 0 | `b8fbb1627160dd97` |
| 21:13:45 | eh-facres | https://hsph.harvard.edu/department/environmental-health/faculty-researchers/ | 200 | 0 | `0e658994639c7f66` |
| 21:13:53 | epi-home | https://hsph.harvard.edu/department/epidemiology/ | 200 | 0 | `2f3fbeed059794cb` |
| 21:14:00 | epi-faculty | https://hsph.harvard.edu/department/epidemiology/faculty/ | 200 | 0 | `43cbf0d09efdee41` |
| 21:14:03 | epi-t32 | https://hsph.harvard.edu/department/epidemiology/t32-funding-opportunities/ | 200 | 0 | `15724041cf916177` |
| 21:14:07 | hpm-home | https://hsph.harvard.edu/department/health-policy-management/ | 200 | 0 | `1c13b39e23a5f185` |
| 21:14:14 | hpm-staff | https://hsph.harvard.edu/department/health-policy-management/staff/ | 200 | 0 | `4576e55b16aab7ff` |
| 21:14:19 | iid-home | https://hsph.harvard.edu/department/immunology-infectious-diseases/ | 200 | 0 | `f7b93d86ef23e86b` |
| 21:14:26 | iid-postdoc | https://hsph.harvard.edu/department/immunology-infectious-diseases/postdoctoral-training/ | 200 | 0 | `cf4b6a908d20e0ab` |
| 21:14:29 | iid-shortterm | https://hsph.harvard.edu/department/immunology-infectious-diseases/short-term-research-opportunities/ | 200 | 0 | `71eb2d9710fca825` |
| 21:14:42 | mm-home | https://hsph.harvard.edu/department/molecular-metabolism/ | 200 | 0 | `a9de0101236a5c49` |
| 21:14:45 | mm-researchers | https://hsph.harvard.edu/department/molecular-metabolism/researchers/ | 200 | 0 | `85685baab216b9c4` |
| 21:14:48 | mm-staff | https://hsph.harvard.edu/department/molecular-metabolism/staff/ | 200 | 0 | `ce3719cc0d8a6ace` |
| 21:14:52 | nut-home | https://hsph.harvard.edu/department/nutrition/ | 200 | 0 | `69d8eeff2e73dd03` |
| 21:14:57 | nut-fellowships | https://hsph.harvard.edu/department/nutrition/fellowships/ | 200 | 0 | `45ae2b25717d4cca` |
| 21:15:00 | nut-staff | https://hsph.harvard.edu/department/nutrition/staff/ | 200 | 0 | `6a6600a077a83f39` |
| 21:15:04 | sbs-home | https://hsph.harvard.edu/department/social-behavioral-sciences/ | 200 | 0 | `871c2967fe1e70e1` |
| 21:15:07 | sbs-staff | https://hsph.harvard.edu/department/social-behavioral-sciences/staff/ | 200 | 0 | `1597d5165eabddf4` |
| 21:15:12 | cs-home | https://seas.harvard.edu/computer-science | 200 | 0 | `0f59068c14ccd839` |
| 21:15:16 | cs-people | https://seas.harvard.edu/computer-science/people | 200 | 0 | `07ee0fff31065e4b` |
| 21:15:17 | cs-facres | https://seas.harvard.edu/computer-science/faculty-research | 200 | 0 | `9b2bb2635fc43b5f` |
| 21:15:22 | am-home | https://seas.harvard.edu/applied-mathematics | 200 | 0 | `3587b149144ec398` |
| 21:15:23 | ap-home | https://seas.harvard.edu/applied-physics | 200 | 0 | `b87abf023b84ca3e` |
| 21:15:25 | be-home | https://seas.harvard.edu/bioengineering | 200 | 0 | `302b079a622e507c` |
| 21:15:28 | am-people | https://seas.harvard.edu/applied-mathematics/people | 200 | 0 | `f8ef68d0d6131b54` |
| 21:15:30 | ap-people | https://seas.harvard.edu/applied-physics/people | 200 | 0 | `b1643ab96cb1c07b` |
| 21:15:31 | be-people | https://seas.harvard.edu/bioengineering/people | 200 | 0 | `b3095f8d69ef6e83` |
| 21:15:34 | am-facres | https://seas.harvard.edu/applied-mathematics/faculty-research | 200 | 0 | `0fa5b9a04d839589` |
| 21:15:36 | ap-facres | https://seas.harvard.edu/applied-physics/faculty-research | 200 | 0 | `93bebbf38b24b337` |
| 21:15:37 | be-facres | https://seas.harvard.edu/bioengineering/faculty-research | 200 | 0 | `2f2f4eb168b50ed7` |
| 21:15:41 | ece-home | https://seas.harvard.edu/electrical-computer-engineering | 200 | 0 | `4c3ef542af1c9b96` |
| 21:15:42 | ese-home | https://seas.harvard.edu/environmental-science-engineering | 200 | 0 | `fb16edaa26e6fbdd` |
| 21:15:44 | msme-home | https://seas.harvard.edu/materials-science-mechanical-engineering | 200 | 0 | `ae01cd5dcc9e9b68` |
| 21:15:49 | ece-people | https://seas.harvard.edu/electrical-engineering/people | 200 | 0 | `6c68f32d8df0c82a` |
| 21:15:51 | ece-faculty-research | https://seas.harvard.edu/electrical-engineering/faculty-research | 200 | 0 | `b3226976f5061fa3` |
| 21:15:52 | ese-people | https://seas.harvard.edu/environmental-science-engineering/people | 200 | 0 | `00e8c44eb1c8a397` |
| 21:15:54 | ese-faculty-research | https://seas.harvard.edu/environmental-science-engineering/faculty-research | 200 | 0 | `dd8f557524bfd6c9` |
| 21:15:55 | msme-people | https://seas.harvard.edu/materials-science-mechanical-engineering/people | 200 | 0 | `67683bf34bacad33` |
| 21:15:57 | msme-faculty-research | https://seas.harvard.edu/materials-science-mechanical-engineering/faculty-research | 200 | 0 | `97fca75579395d5a` |

## Rights and privacy

- All pages are third-party sites with no stated open licence.
- Copies are kept only in the session scratch folder. Only sha256 prefixes are recorded here.
- The reuse basis, "public navigation link to a recruiting page named in the locator only", matches what is taken.
