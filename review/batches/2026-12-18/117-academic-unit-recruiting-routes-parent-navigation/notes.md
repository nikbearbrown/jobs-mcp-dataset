# Batch 117: academic-unit `recruiting_routes` from parent site-wide navigation (Brandeis, UMass Boston and three Tufts units)

Base commit: `b3f29218a13f7f84a579d5d27f245e9af276d9c0` (HEAD of `dataset/2026-12-18-reviewed-batches-2`, equal to `main`; HEAD was unchanged during the run). Proposer run 2026-12-21; fetches 05:33:55 to 05:36:49 UTC.

## Summary

- **Targets:** 18 academic units from `117-parent-route-targets.json` (6 Brandeis departments, 9 UMass Boston units, 3 Tufts units). All 18 records have `recruiting_routes` `[]` and `value_status.recruiting_routes` `not_researched` at the base; `organization_id` equals `record_id` in each; `git diff b3f29218 -- dataset/records/organizations/academic-units/ dataset/sources.json` is empty.
- **Proposed: 8 lines**, one route item each, all `shared_or_parent_route` with `link_ownership` `parent`, `ats_provider` null, `board_key` null:
  - brandeis-biochemistry, brandeis-biology, brandeis-chemistry, brandeis-computer-science, brandeis-physics, brandeis-psychology (route https://www.brandeis.edu/human-resources/careers/index.html)
  - tufts-dental-bcts (route https://dental.tufts.edu/about/careers)
  - tufts-vet-idgh (route https://vet.tufts.edu/working-cummings-school)
- No `official_careers_page` lines: neither own-footer case (`harvard-radcliffe`, `mit-sloan`) is in this batch.
- **Sources:**
  - 0 new (`new-sources.json` is `{}`).
  - 8 reused (`reused-sources.json`): every cited page is the unit's registered `website_url` page. Each needs the widened reuse line given below.
- **Held: 10** (`held.json`). By reason:
  - Parent footer link whose target is the HR office homepage, not a recruiting page: 9 (all UMass Boston units).
  - Target unreachable (jobs.tufts.edu timed out twice): 1 (tufts-medicine).
- **Checker:** `python3 scripts/check_proposals.py review/batches/2026-12-18/117-academic-unit-recruiting-routes-parent-navigation/proposals.jsonl` printed "8 candidate lines pass format checks. Sources and claims remain unverified." Each route item also validates against the `academic_unit` `recruiting_routes` item schema in `dataset/record.schema.json` once the applier's `evidence` and `review_status` are added.
- **No vacancy details.** No file in this batch records a job title, count or vacancy detail, or any person's name, room, phone or email. Scopes say only what kind of page the route is, whose it is and what it covers.

## Rules applied

- **Owner's decision (2026-12-21).** A recruiting link in a parent's site-wide chrome (header, menu, footer) shown on the unit's pages counts as the unit's route, recorded as `shared_or_parent_route` / `parent`.
- **Link.** It must be on the unit's `website_url` page (or a unit subpage linked from it) and its text must say jobs, careers, employment, positions, openings, faculty or staff searches, or work at / working at. "Human Resources", "Staff", "Faculty & Staff" and "Resources" alone do not qualify.
- **Target.** Fetched once per batch; HTTP 200 after redirects; a standing recruiting page whose title or H1 says careers, jobs, employment, positions, openings or working at, or the parent's careers landing page. HR office pages (mission, team, benefits, guidance, forms) do not qualify even with a button onward to openings (batch 111's northeastern-bouve rejection). Student-facing pages, single postings, dated searches and login-walled pages do not qualify.
- **Fields.** `ats_provider` only when the route URL is on an applicant-tracking host (none here). Where the route URL differs from a route on the parent record, `ambiguity` says so; parent records are not changed.
- **Evidence.** The cited source is the unit's `website_url` page carrying the link; the locator names the page, landmark chain, whose chrome it is, link text, href and the target check.

## Method

- **Reading.** The brief; batch 111's proposals, sources, held, notes, `review-notes.md` and `verdicts.jsonl`; the `recruiting_routes` item for `academic_unit` in `dataset/record.schema.json`; `scripts/check_proposals.py` and `proposals/proposal.schema.json`; the parent records (brandeis-university, umass-boston, tufts-dental, tufts-vet, tufts-university) and existing verified parent routes for house style.
- **Fetching.**
  - Each request was a `curl -L` GET (at most 10 redirects, 30 s timeout) with a generic desktop Chrome User-Agent plus Accept and Accept-Language headers only. No contact details were sent.
  - One request at a time, at least 1.5 s apart. A wrapper refused the excluded hosts and would have stopped a host on its first 403, 429 or challenge page. None occurred.
  - Shared targets were fetched once for the whole batch (Brandeis careers page, UMass Boston HR homepage).
  - No browser, no login, no form, nothing accepted.
- **Parsing.** Pages are saved under `prop-117/pages/` and logged in `prop-117/fetchlog.tsv` (UTC time, key, URL, HTTP status, final URL, redirects, sha256 prefix, bytes). They were parsed with `python3 -I` and standard-library HTMLParser scripts kept in a separate `scripts/` folder; for each anchor the scripts record its text, resolved href and landmark chain (tag, id, classes, role, aria-label). Menu labels were read from the enclosing menu markup. For Brandeis, the whole Brandeis-wide large menu block was compared across the six department pages and the target page: it is identical on all seven.

## Per-line link position and target (proposals)

| Record | Linking page (source) | Fetched UTC | sha256 (16) | Link text | Position (whose chrome) | Route URL | Target check | Source ID |
|---|---|---|---|---|---|---|---|---|
| brandeis-biochemistry | https://www.brandeis.edu/biochemistry/prospective-majors/bs-biochem.html | 05:34:18 | `6d4e817ff03ad2bb` | "Employment" | Brandeis-wide header menu, "Popular Resources" submenu (`div#header-trap.header-container > div.menu-container > div.menu.menu--large[aria-label="global"] > ul.menu__list[aria-label="Popular Resources navigation"] > … > a.menu__link.menu__link--sub`) | https://www.brandeis.edu/human-resources/careers/index.html | 200 at 05:34:02, no redirect, title "Careers at Brandeis \| Office of Human Resources \| Brandeis University", H1 "Office of Human Resources", main heading "Careers at Brandeis", sha `aaf3bcea4ded779c` | org-page-brandeis-biochemistry-bs-biochem (reused) |
| brandeis-biology | https://www.brandeis.edu/biology/index.html | 05:33:55 | `57490d16ed0314e8` | "Employment" | same Brandeis-wide menu | same | same single fetch | org-page-brandeis-biology-home (reused) |
| brandeis-chemistry | https://www.brandeis.edu/chemistry/index.html | 05:34:19 | `c5183f493b3fd7f1` | "Employment" | same Brandeis-wide menu | same | same single fetch | org-page-brandeis-chemistry-home (reused) |
| brandeis-computer-science | https://www.brandeis.edu/computer-science/index.html | 05:34:21 | `15a583df21f4239e` | "Employment" | same Brandeis-wide menu | same | same single fetch | org-page-brandeis-computer-science-home (reused) |
| brandeis-physics | https://www.brandeis.edu/physics/index.html | 05:34:23 | `08891a003eb53758` | "Employment" | same Brandeis-wide menu | same | same single fetch | org-page-brandeis-physics-home (reused) |
| brandeis-psychology | https://www.brandeis.edu/psychology/index.html | 05:34:24 | `67a6c2c510800788` | "Employment" | same Brandeis-wide menu | same | same single fetch | org-page-brandeis-psychology-home (reused) |
| tufts-dental-bcts | https://dental.tufts.edu/academics-admissions/departments/department-basic-clinical-translational-sciences (1 redirect → https://dental.tufts.edu/academics/departments/basic-clinical-translational-sciences) | 05:35:20 | `bed8ef7c69d0d1c6` | "Careers" | School of Dental Medicine site-wide header main menu under "About" (`header[role=banner] > div.region.region-header > nav#block-tufts-school-main-menu > … > ul.menu.menu-level-1 > li.menu-item > a`); also the school footer "Quick Links" (`nav#block-tufts-school-footergetintouch`) and the off-canvas menu | https://dental.tufts.edu/about/careers | 200 at 05:35:30, no redirect, title "Careers \| Tufts University School of Dental Medicine", H1 "Careers", sha `0b61710535bd9a53` | org-home-tufts-dental-bcts (reused) |
| tufts-vet-idgh | https://vet.tufts.edu/infectious-disease-global-health | 05:35:42 | `52eafc577d70aaa2` | "Working at Cummings School" | Cummings School site-wide main navigation, "About" megamenu, group "Cummings School" (`nav[aria-label="Main Navigation"] > ul.primary-menu__items > li.primary-menu__item--with-megamenu > div.megamenu > … > a.item`) | https://vet.tufts.edu/working-cummings-school | 200 at 05:35:52, no redirect, title "Working at Cummings School \| Cummings School of Veterinary Medicine", H1 "Working at Cummings School", sha `a62beb719e568e29` | org-home-tufts-vet-idgh (reused) |

Scopes:
- Brandeis (6): "Parent university's careers page (leads to its faculty, staff and executive positions pages), linked from the university's site-wide header menu shown on the unit's pages; covers the whole university, not this unit only. Current vacancies not verified."
- tufts-dental-bcts: "Parent school's careers page (faculty positions and staff employment sections), linked from the school's site-wide header menu and footer shown on the unit's pages; covers the whole school, not this unit only. Current vacancies not verified."
- tufts-vet-idgh: "Parent school's faculty and staff recruiting page ('Working at Cummings School', leading to its staff positions and faculty positions pages), linked from the school's site-wide main navigation shown on the unit's pages; covers the whole school, not this unit only. Current vacancies not verified."

## Reused sources: current and widened reuse lines

All 8 cited URLs are registered in `dataset/sources.json` at the base with exactly these URLs (after normalising scheme, `www.` and trailing slash). None of the current lines covers a navigation link, so each needs widening. Every existing item and exclusion is kept; only the clause "a public navigation link to a recruiting page named in the locator" is added (wording as in batches 97 and 108). No other folder under `review/batches/2026-12-18/` widens any of these IDs (batches 84, 89, 89b and 94 registered or reused them earlier and are already reflected in the base text; the concurrent batches 114 to 116 did not cite them when checked).

| Source ID | Record | Current reuse | Widened reuse |
|---|---|---|---|
| org-page-brandeis-biochemistry-bs-biochem | brandeis-biochemistry | Name, link, and the unit's city and state only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-page-brandeis-biology-home | brandeis-biology | Name, link, and the unit's city and state only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-page-brandeis-chemistry-home | brandeis-chemistry | Name, link, the unit's city and state, and a short paraphrased self-description (homepage, second body paragraph, under "A tradition of innovation and excellence", beginning "As a chemistry") only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, a short paraphrased self-description (homepage, second body paragraph, under "A tradition of innovation and excellence", beginning "As a chemistry"), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-page-brandeis-computer-science-home | brandeis-computer-science | Name, link, and the unit's city and state only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-page-brandeis-physics-home | brandeis-physics | Name, link, and the unit's city and state only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-page-brandeis-psychology-home | brandeis-psychology | Name, link, the unit's city and state, and a short paraphrased self-description (page meta description) only; no street address, room, other page text or contact details. | Name, link, the unit's city and state, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no street address, room, other page text or contact details. |
| org-home-tufts-dental-bcts | tufts-dental-bcts | Name, link and a short paraphrased self-description (page meta description) only; no other page text. | Name, link, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no other page text. |
| org-home-tufts-vet-idgh | tufts-vet-idgh | Name, link and a short paraphrased self-description (page meta description) only; no other page text. | Name, link, a short paraphrased self-description (page meta description), and a public navigation link to a recruiting page named in the locator only; no other page text. |

## New sources

None. `new-sources.json` is `{}`.

## Points for the reviewer (look here first)

1. **Brandeis target: careers landing page, not the HR office page.** The target's H1 is "Office of Human Resources", but that H1 is the HR section's site-title block (`div.title__text > h1 > a`, a link to the HR homepage), the same Brandeis template that gives the biochemistry BS page the H1 "Department of Biochemistry". The page's title is "Careers at Brandeis | Office of Human Resources | Brandeis University" and its own heading (H2, first in `div#skip-content.main`) is "Careers at Brandeis". Its body is only: a "Search Open Positions" section linking the university's Faculty Positions, Staff Positions and Executive Positions pages (and a student employment page run by another office), then equal-opportunity and accommodation statements; the HR section's sidebar follows. That differs from batch 111's Bouvé page, which was titled as an office and mostly addressed hiring managers. The HR homepage is a separate page (https://www.brandeis.edu/human-resources/index.html, linked from the H1, the breadcrumb "Home" and the HR sidebar; not fetched or used). The route URL equals the `official_careers_page` route already on brandeis-university.
2. **Brandeis link position.** The "Employment" link is in `div.menu.menu--large[aria-label="global"]`, the Brandeis-wide menu, not in the department's own `div.menu.menu--small`. The whole large-menu block is byte-identical on the six department pages and on the target page. Departmental links with career words (Career Guide, Undergraduate Research Jobs, Careers in Physics and Beyond, Career and Education Opportunities, Dissertations and Job Placements, Finding Research Opportunities) are student-facing or graduate-outcome pages read in batch 113; each line's `ambiguity` names the ones on that page.
3. **tufts-vet-idgh: route differs from the parent record.** The tufts-vet record carries https://vet.tufts.edu/working-cummings-school/faculty-positions (from Research Jobs, `not_checked`), a faculty-only sub-page that this target links. The unit's link goes to the landing page https://vet.tufts.edu/working-cummings-school, which covers both staff and faculty positions. The parent record is not changed. The school footer's "Careers" link (a Grafton-filtered search on jobs.tufts.edu) was not used: that host timed out today and a filtered search is not a standing page.
4. **tufts-dental-bcts.** The route equals the tufts-dental record's route (from Research Jobs, `not_checked`, `link_ownership` null). The target is a standing school careers page with a faculty positions section (individual postings on apply.interfolio.com) and a staff employment section (a keyword search on jobs.tufts.edu); neither onward link was followed, and `ats_provider` is null because the route URL is on dental.tufts.edu.
5. **UMass Boston holds (9).** The footer "Employment" link's position now counts, but its target https://hr.umb.edu/ is the Human Resources office homepage (title "Human Resources - UMass Boston"; welcome/mission statement, audience menu, benefits, new-employee, EAP, holidays, bargaining-agreement, training, wellness and contact sections). Its job-seeker elements lead to https://hr.umb.edu/job-seekers/ (already on the umass-boston record) and are on the HR page, not on the unit pages. This is the Bouvé ground, so all nine are held. If the owner rules that such an HR homepage counts, the nine lines can be proposed from the same pages without refetching.
6. **tufts-medicine.** Unchanged from batch 112: the Staff page's own body link "Careers at Tufts" goes to https://jobs.tufts.edu/, which timed out twice again (05:36:07 and 05:36:49 UTC; DNS CNAME jobs.tufts.edu.jibeapply.com).

## Needs browser rendering

None. Every page read was server-rendered HTML with its menus and links in the markup.

## Hold counts by reason

| Reason | Count | Records |
|---|---|---|
| UMass Boston site-wide footer "Employment" link; target https://hr.umb.edu/ is the HR office homepage, not a recruiting page | 9 | umass-boston-biochemistry, umass-boston-biology, umass-boston-chemistry, umass-boston-computer-science, umass-boston-engineering, umass-boston-mathematics, umass-boston-mccormack, umass-boston-physics, umass-boston-school-for-environment |
| Target unreachable: jobs.tufts.edu timed out on connect twice | 1 | tufts-medicine |

## Fetch log (2026-12-21, UTC)

25 requests: 23 answered HTTP 200 (one after a single redirect), 2 timed out (jobs.tufts.edu, first try and one retry after 10 s). There were no 403s, 429s, challenge or CAPTCHA pages, login walls or TLS errors, and no host was stopped. Keys starting `t-` are route targets.

| Fetched (UTC) | Key | URL | HTTP | Final URL / redirects | sha256 (16) |
|---|---|---|---|---|---|
| 05:33:55 | br-biology | https://www.brandeis.edu/biology/index.html | 200 | same, 0 | `57490d16ed0314e8` |
| 05:34:02 | t-brandeis-careers | https://www.brandeis.edu/human-resources/careers/index.html | 200 | same, 0 | `aaf3bcea4ded779c` |
| 05:34:18 | br-biochemistry | https://www.brandeis.edu/biochemistry/prospective-majors/bs-biochem.html | 200 | same, 0 | `6d4e817ff03ad2bb` |
| 05:34:19 | br-chemistry | https://www.brandeis.edu/chemistry/index.html | 200 | same, 0 | `c5183f493b3fd7f1` |
| 05:34:21 | br-computer-science | https://www.brandeis.edu/computer-science/index.html | 200 | same, 0 | `15a583df21f4239e` |
| 05:34:23 | br-physics | https://www.brandeis.edu/physics/index.html | 200 | same, 0 | `08891a003eb53758` |
| 05:34:24 | br-psychology | https://www.brandeis.edu/psychology/index.html | 200 | same, 0 | `67a6c2c510800788` |
| 05:34:40 | umb-biochemistry | https://www.umb.edu/science-mathematics/academic-departments/biochemistry/ | 200 | same, 0 | `238cecd404866e28` |
| 05:34:43 | t-umb-hr | https://hr.umb.edu/ | 200 | same, 0 | `54948533f0b62a22` |
| 05:34:56 | umb-biology | https://www.umb.edu/science-mathematics/academic-departments/biology/ | 200 | same, 0 | `b6d3a57050e90981` |
| 05:34:58 | umb-chemistry | https://www.umb.edu/science-mathematics/academic-departments/chemistry/ | 200 | same, 0 | `b12bab416bfb991d` |
| 05:34:59 | umb-computer-science | https://www.umb.edu/science-mathematics/academic-departments/computer-science/ | 200 | same, 0 | `e01ba917cd79cf3b` |
| 05:35:01 | umb-engineering | https://www.umb.edu/science-mathematics/academic-departments/engineering/ | 200 | same, 0 | `3ec93d323e76eff8` |
| 05:35:03 | umb-mathematics | https://www.umb.edu/science-mathematics/academic-departments/mathematics/ | 200 | same, 0 | `db5f1949de5f6c49` |
| 05:35:04 | umb-mccormack | https://www.umb.edu/mccormack/ | 200 | same, 0 | `b05f1a037da2b846` |
| 05:35:06 | umb-physics | https://www.umb.edu/science-mathematics/academic-departments/physics/ | 200 | same, 0 | `9d3182c736a58d37` |
| 05:35:08 | umb-environment | https://www.umb.edu/environment/ | 200 | same, 0 | `68280f117e1e3dea` |
| 05:35:20 | tufts-dental-bcts | https://dental.tufts.edu/academics-admissions/departments/department-basic-clinical-translational-sciences | 200 | https://dental.tufts.edu/academics/departments/basic-clinical-translational-sciences, 1 | `bed8ef7c69d0d1c6` |
| 05:35:30 | t-tufts-dental-careers | https://dental.tufts.edu/about/careers | 200 | same, 0 | `0b61710535bd9a53` |
| 05:35:42 | tufts-vet-idgh | https://vet.tufts.edu/infectious-disease-global-health | 200 | same, 0 | `52eafc577d70aaa2` |
| 05:35:52 | t-tufts-vet-working | https://vet.tufts.edu/working-cummings-school | 200 | same, 0 | `a62beb719e568e29` |
| 05:35:57 | tufts-med-home | https://medicine.tufts.edu/ | 200 | same, 0 | `30b8f1fbc4a6a9a7` |
| 05:36:03 | tufts-med-staff | https://medicine.tufts.edu/information/staff | 200 | same, 0 | `6338498b0839c362` |
| 05:36:07 | t-tufts-jobs | https://jobs.tufts.edu/ | timeout (curl 28, 30 s) | – | – |
| 05:36:49 | t-tufts-jobs-retry | https://jobs.tufts.edu/ | timeout (curl 28, 30 s) | – | – |

The tufts-dental-bcts and tufts-medicine Staff page hashes match batch 112's (`bed8ef7c69d0d1c6`, `6338498b0839c362`).

Requests per unit:
- **Shared targets:** t-brandeis-careers serves the six Brandeis lines; t-umb-hr serves the nine UMass Boston holds.
- **Brandeis departments:** 1 each (website_url) plus the shared target.
- **UMass Boston units:** 1 each (website_url) plus the shared target.
- **tufts-dental-bcts:** 2. **tufts-vet-idgh:** 2. **tufts-medicine:** 4 (homepage, Staff page, two jobs.tufts.edu attempts).

Hosts contacted: www.brandeis.edu, www.umb.edu, hr.umb.edu, dental.tufts.edu, vet.tufts.edu, medicine.tufts.edu, jobs.tufts.edu (no answer). Not contacted: the brief's excluded hosts, sec.gov, apply.interfolio.com, careers-tuftscareers.icims.com, employmentopportunities.umb.edu, hr.umb.edu/job-seekers/ and any page not linked from the pages read.

## Rights and privacy

- Page copies are kept only in the session scratch folder; only sha256 prefixes are recorded here.
- The reuse basis ("public navigation link to a recruiting page named in the locator only") fits what is taken.
- No person's names, rooms, phone numbers or emails appear in locators, reasons or these notes, and no job titles, counts or vacancy details are recorded.
