# Batch 112: academic-unit `recruiting_routes`, second pass (Tufts and Boston College units)

Base commit: `68d6de5b1c009d6dc1873dd16f93249957bdc006` (HEAD of `dataset/2026-12-18-reviewed-batches-2`, equal to `main`; checked with `git rev-parse HEAD` at the start of the run). Proposer run 2026-12-20; fetches 21:08:42 to 21:14:42 UTC.

## Summary

- **Targets: 16** academic units (3 Boston College, 13 Tufts), each the subject of a batch 97 hold. At the base all 16 records have `recruiting_routes` `[]` and `value_status.recruiting_routes` `not_researched`, and `organization_id` equals `record_id`.
- **Proposed: 0 lines.** `proposals.jsonl` is empty, so `scripts/check_proposals.py` was not run (it rejects an empty file by design). `new-sources.json` and `reused-sources.json` are `{}`: no source is cited, so no source is added or widened.
- **Held: 16** (`held.json`). By reason:
  - no recruiting link on the unit's own pages read: 6 (tufts-dmcb, tufts-immunology, tufts-mbm, tufts-neuroscience, tufts-phcm, tufts-tisch)
  - only a parent school's site-wide navigation or footer link: 4 (bc-carroll-bls, bc-carroll-mo, tufts-dental-bcts, tufts-vet-idgh)
  - student-facing or study/fellowship-programme links only: 3 (bc-computer-science, tufts-friedman, tufts-gsbs)
  - unit host on the do-not-fetch list (as.tufts.edu): 2 (tufts-as, tufts-polisci)
  - candidate found but target unreachable (timeout): 1 (tufts-medicine)
- **Hosts that refused:** tischcollege.tufts.edu answered HTTP 403 once (21:14:42 UTC); fetching on it stopped. jobs.tufts.edu did not answer (connect timeout, 30 s, twice). No 429, bot check, CAPTCHA or login wall elsewhere.
- **Needs browser rendering:** none. Every page read was server-rendered HTML with its navigation and body in the markup.
- No job titles, counts or other vacancy details are recorded in any file of this batch; no person's name, room, phone or email appears in the held reasons or these notes.

## Method

- Read the brief, batch 97's `proposals.jsonl`, `held.json`, `new-sources.json`, `reused-sources.json`, `notes.md` and `review-notes.md`, the `recruiting_routes` item definition for `academic_unit` in `dataset/record.schema.json`, and `scripts/check_proposals.py`. Did not read any other `prop-*` or `reviewer-*` folder.
- Fetching: one `curl -L` GET at a time (max 10 redirects, 30 s timeout), generic desktop Chrome User-Agent with only Accept and Accept-Language headers (no contact details), at least 1.5 s between requests, enforced by the fetch script. 36 requests in all, never more than 6 for one unit (tufts-medicine). Only links that appear on the unit's or parent's pages were followed; no URL was guessed. No browser, no login, no form, nothing accepted or submitted. The script refuses the brief's excluded hosts and any host that has already refused in this run; it stops a host on its first 403 or 429.
- Pages, headers and the fetch log (`fetchlog.tsv`: UTC time, unit, key, URL, HTTP status, redirects, final URL, sha256 prefix, note) are in the proposer's scratch folder `prop-112/`. Parsing used `python3 -I` with standard-library `HTMLParser` scripts kept in a separate `scripts/` folder. For every candidate link the scripts listed the text, resolved href and landmark chain (header / nav / main / aside / footer with ids, classes and aria labels) and the enclosing menu-item labels, read from the HTML.
- What "deeper" meant per unit: the unit's own navigation, sidebar and body were listed in full; About, People, Staff, Research, Faculty, Contact and similar pages of the unit, and unit sub-pages linked from its body, were read where they exist (see the per-unit table); candidate targets were fetched once to confirm status and title.
- Rules applied (from the brief): a unit page for faculty, staff, postdoctoral or research positions → `official_careers_page`; a parent's positions page linked from the unit's own navigation, sidebar or body with words for jobs/careers/employment/positions → `shared_or_parent_route`. Links only in a parent's site-wide header, menu, utility menu or footer were held; student career pages, student employment, fellowship and training programmes were not used; a target had to answer HTTP 200 to be proposed.

## Points for the reviewer

1. **tufts-medicine is the only real candidate, and it is blocked only by reachability.** The School of Medicine's own Staff page (https://medicine.tufts.edu/information/staff, HTTP 200, sha256 `6338498b0839c362`) has a body section headed "Working at Tufts School of Medicine" (`main#main-content > div#paragraph-30966 > div.text__body`) whose link "Careers at Tufts" goes to https://jobs.tufts.edu/ as the place to look for and apply for positions. That is the unit's own body content linking the university's positions site, so it would be a `shared_or_parent_route` / `parent` line citing the Staff page. jobs.tufts.edu timed out on connect twice today (as in batches 26 and 97); DNS shows a CNAME to `jobs.tufts.edu.jibeapply.com`, so `ats_provider` would need checking too. If a reviewer or a later run can reach jobs.tufts.edu, this unit can be proposed from the Staff page without further searching.
2. **The two Tufts 403s look like page-level permission errors, not bot blocks.** The 403 from tischcollege.tufts.edu came back as the site's own themed page (title "403: Access Denied | Jonathan M. Tisch College of Civic Life", with the full Tisch navigation, 41 primary-menu links) for one body-linked page, right after three normal HTTP 200 pages on the same host. Batch 97's as.tufts.edu 403 was likewise for one staff-resources page, between HTTP 200 answers from the same host (its notes record a 200 for the political science About page right after the 403). Both look like the sites' own restricted-page responses rather than rate limits or bot checks. I stopped the host as the brief requires; whether as.tufts.edu should stay on the do-not-fetch list is the owner's call (batch 97's lead for tufts-as, "Careers at A&S" on the About page, is still untested).
3. **Parent-school navigation leads (if the owner later accepts school-wide navigation):** bc-carroll-bls and bc-carroll-mo → the Carroll "Faculty Openings" page (HTTP 200 today, names each Carroll department, already the route on bc-carroll); tufts-dental-bcts → https://dental.tufts.edu/about/careers (HTTP 200 today, school-wide, already the route on tufts-dental); tufts-vet-idgh → https://vet.tufts.edu/working-cummings-school (HTTP 200 today, school-wide). None of these departments has navigation or sub-pages of its own: the Carroll pages are single pages with a breadcrumb department switcher, and the Tufts Dental and Cummings department pages sit inside the school's own section menus.
4. **The five Tufts School of Medicine departments have no route of their own.** Each is a single page (some with one or two body-linked sub-pages) with no department navigation; their only path to recruiting is the school-wide utility menu ("Information For" → "Staff") and from there the unreachable jobs.tufts.edu. They would follow tufts-medicine only under a school-wide-navigation rule.
5. **bc-computer-science is unchanged.** Homepage and "Job Openings" page are byte-identical to what batch 97's reviewer saw (sha256 `f23363d1dc245ae0` and `6825be205094268f`); the page still holds only student employment. The About and People pages add nothing.
6. **Fetch-script note.** Four early invocations in a shell loop failed on argument parsing before sending anything (zsh does not word-split); they made no network request and are not in the log.

## Per-unit pages read and link positions

| Unit | Pages read this pass (requests) | Only recruiting-type link found, and where it sits | Hold reason |
|---|---|---|---|
| bc-carroll-bls | dept page; Carroll Faculty Openings target (2) | "Faculty Openings" in Carroll School header `nav#mainNav` under "Faculty"; "Jobs at BC" in BC-wide header panel | parent school navigation only |
| bc-carroll-mo | dept page (1) | same as bc-carroll-bls | parent school navigation only |
| bc-computer-science | homepage, Job Openings target, About, People (4) | "Job Openings" in the department's own header `nav#mainNav` under "About"; target is student employment only | student-facing |
| tufts-as | none (host excluded) | batch 97 lead: "Careers at A&S" on https://as.tufts.edu/about | host excluded |
| tufts-dental-bcts | dept page; Tufts Dental Careers target (2) | "Careers" in Tufts Dental header main menu under "About", off-canvas copy and footer "Get in touch" menu | parent school navigation and footer only |
| tufts-dmcb | dept page (1) | none on the unit page; school utility menu "Information For" → "Staff" → "Careers at Tufts" | no unit link |
| tufts-immunology | dept page (1) | as tufts-dmcb | no unit link |
| tufts-mbm | dept page (1) | as tufts-dmcb | no unit link |
| tufts-neuroscience | dept page; Neuroscience Retreat sub-page (2) | as tufts-dmcb | no unit link |
| tufts-phcm | dept page; Clinical Research in Public Health sub-page (2) | as tufts-dmcb | no unit link |
| tufts-medicine | homepage, Staff, Faculty, Faculty Affairs; jobs.tufts.edu twice (6) | Staff page body section "Working at Tufts School of Medicine": "Careers at Tufts" → https://jobs.tufts.edu/ | target unreachable |
| tufts-friedman | homepage, Postdoctoral Scholars, Staff and Administration, About (4) | "Careers" (footer), "Block Career Services Center" and "Explore Careers in Nutrition" (header) → student career services; Postdoctoral Scholars is a resource page for current postdocs and hiring faculty | student-facing |
| tufts-gsbs | homepage, Faculty & Research, Tufts IRACDA Program (3) | "Career Development" section is for students; IRACDA is a postdoctoral training programme | student-facing / programme |
| tufts-polisci | none (host excluded) | batch 97: no link on homepage or About | host excluded |
| tufts-tisch | homepage, Research & Faculty, Contact Us; Fellows page 403 (4) | none | no unit link; host stopped after 403 |
| tufts-vet-idgh | dept page; research sub-page; Working at Cummings School target (3) | "Working at Cummings School" in Cummings main navigation under About > Cummings School; "Careers" in footer → jobs.tufts.edu | parent school navigation and footer only |

## Fetch log (UTC, 2026-12-20)

36 requests: 33 HTTP 200, 1 HTTP 403 (tischcollege.tufts.edu, host stopped), 2 timeouts (jobs.tufts.edu, the second after a 10 s wait). "Redirects" is curl's count; the final URL is shown when it differs.

| Fetched | Unit | Key | URL | HTTP | Redirects → final URL | sha256 (16) |
|---|---|---|---|---|---|---|
| 21:08:42 | bc-carroll-bls | bls-home | https://www.bc.edu/content/bc-web/schools/carroll-school/academic-departments/business-law-and-society.html | 200 | 0 | `50e21df193acf88d` |
| 21:08:54 | bc-carroll-mo | mo-home | https://www.bc.edu/content/bc-web/schools/carroll-school/academic-departments/Management-and-Organization.html | 200 | 0 | `47048a727ff5c02b` |
| 21:08:59 | bc-computer-science | cs-home | https://www.bc.edu/content/bc-web/schools/morrissey/departments/computer-science.html | 200 | 0 | `f23363d1dc245ae0` |
| 21:09:03 | bc-computer-science | cs-jobopenings | https://www.bc.edu/content/bc-web/schools/morrissey/departments/computer-science/about/job-openings.html | 200 | 0 | `6825be205094268f` |
| 21:09:07 | bc-computer-science | cs-about | https://www.bc.edu/content/bc-web/schools/morrissey/departments/computer-science/about.html | 200 | 0 | `eb14abf336510aa0` |
| 21:09:10 | bc-computer-science | cs-people | https://www.bc.edu/content/bc-web/schools/morrissey/departments/computer-science/people.html | 200 | 0 | `d72f5bf8db871be3` |
| 21:09:18 | tufts-dental-bcts | bcts-home | https://dental.tufts.edu/academics-admissions/departments/department-basic-clinical-translational-sciences | 200 | 1 → https://dental.tufts.edu/academics/departments/basic-clinical-translational-sciences | `bed8ef7c69d0d1c6` |
| 21:09:45 | tufts-dmcb | dmcb-home | https://medicine.tufts.edu/about/departments-offices/academic-departments/developmental-molecular-chemical-biology | 200 | 0 | `38d38eb2291ed612` |
| 21:10:15 | tufts-immunology | imm-home | https://medicine.tufts.edu/about/departments-offices/academic-departments/immunology | 200 | 0 | `34497683fafde03f` |
| 21:10:17 | tufts-mbm | mbm-home | https://medicine.tufts.edu/about/departments-offices/academic-departments/molecular-biology-and-microbiology | 200 | 0 | `e38f3ba1641951f8` |
| 21:10:19 | tufts-neuroscience | neuro-home | https://medicine.tufts.edu/about/departments-offices/academic-departments/neuroscience | 200 | 0 | `4dc39505b68b690b` |
| 21:10:21 | tufts-phcm | phcm-home | https://medicine.tufts.edu/about/departments-offices/academic-departments/public-health-community-medicine | 200 | 0 | `8cc98825b50b7c97` |
| 21:10:31 | tufts-neuroscience | neuro-retreat | https://medicine.tufts.edu/about/academic-departments/basic-science-departments/neuroscience/about-our-department/neuroscience-retreat | 200 | 0 | `14343395824bdd5b` |
| 21:10:40 | tufts-phcm | phcm-clinres | https://medicine.tufts.edu/about/departments-offices/academic-departments/public-health-community-medicine/clinical-research-public-health | 200 | 0 | `9e418da172629ff3` |
| 21:10:44 | tufts-medicine | med-home | https://medicine.tufts.edu/ | 200 | 0 | `2b70b877a6139d05` |
| 21:10:47 | tufts-medicine | med-staff | https://medicine.tufts.edu/information/staff | 200 | 0 | `6338498b0839c362` |
| 21:10:58 | tufts-medicine | med-faculty | https://medicine.tufts.edu/information/faculty | 200 | 0 | `ec7f30581c39a176` |
| 21:11:02 | tufts-medicine | t-jobs-tufts | https://jobs.tufts.edu/ | timeout | - | - |
| 21:11:45 | tufts-medicine | t-jobs-tufts-retry | https://jobs.tufts.edu/ | timeout | - | - |
| 21:12:21 | tufts-friedman | fri-home | https://nutrition.tufts.edu/ | 200 | 0 | `9d9d5f9067b58299` |
| 21:12:26 | tufts-friedman | fri-postdoc | https://nutrition.tufts.edu/research/postdoctoral-scholars | 200 | 0 | `11066961865b7c3e` |
| 21:12:30 | tufts-friedman | fri-staff | https://nutrition.tufts.edu/about/staff-administration | 200 | 0 | `aedde9ad8e033968` |
| 21:12:33 | tufts-friedman | fri-about | https://nutrition.tufts.edu/about | 200 | 0 | `fedeabc48d7966df` |
| 21:12:38 | tufts-gsbs | gsbs-home | https://gsbs.tufts.edu/ | 200 | 0 | `13a68b11d30f00b1` |
| 21:12:44 | tufts-gsbs | gsbs-facres | https://gsbs.tufts.edu/faculty-research | 200 | 0 | `af6d05f00fd08814` |
| 21:12:51 | tufts-gsbs | gsbs-iracda | https://gsbs.tufts.edu/academics/tufts-iracda-program | 200 | 0 | `d9377bf0b1907cfb` |
| 21:12:55 | tufts-tisch | tisch-home | https://tischcollege.tufts.edu/ | 200 | 0 | `561dbab99c9b5941` |
| 21:12:59 | tufts-tisch | tisch-resfac | https://tischcollege.tufts.edu/research-faculty | 200 | 0 | `277883d33918f551` |
| 21:13:03 | tufts-tisch | tisch-contact | https://tischcollege.tufts.edu/about/contact-us | 200 | 0 | `bbd7662c4954bd1b` |
| 21:13:07 | tufts-vet-idgh | idgh-home | https://vet.tufts.edu/infectious-disease-global-health | 200 | 0 | `458bd98fe7b58fab` |
| 21:13:16 | tufts-vet-idgh | idgh-research | https://vet.tufts.edu/infectious-disease-global-health/research-department-infectious-disease-and-global-health | 200 | 0 | `a2f08c35abfa67af` |
| 21:13:38 | bc-carroll-bls | t-carroll-jobs | https://www.bc.edu/content/bc-web/schools/carroll-school/faculty-research/jobs.html | 200 | 0 | `772342e3a3d44eaa` |
| 21:13:40 | tufts-dental-bcts | t-dental-careers | https://dental.tufts.edu/about/careers | 200 | 0 | `0b61710535bd9a53` |
| 21:13:41 | tufts-vet-idgh | t-vet-working | https://vet.tufts.edu/working-cummings-school | 200 | 0 | `a62beb719e568e29` |
| 21:13:53 | tufts-medicine | med-facaffairs | https://medicine.tufts.edu/about/departments-offices/faculty-affairs | 200 | 0 | `989bed4b915649b8` |
| 21:14:42 | tufts-tisch | tisch-fellows | https://tischcollege.tufts.edu/research-faculty/fellows | 403 | 0 | `b347f6f8cd4ab937` |
