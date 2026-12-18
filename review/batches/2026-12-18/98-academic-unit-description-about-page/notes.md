# Batch 98: academic-unit `description` from a same-site About, Overview, Mission or Research page

Base commit: `c1b45b9343080bd6b23518a02dcdc7d6987bc05a` (branch dataset/2026-12-18-reviewed-batches-2). Proposer run 2026-12-18; fetches 2026-12-18 18:33:29 to 2026-12-18 18:38:17 UTC.

## Summary

- **HEAD moved during the run.** `base_commit` is `c1b45b9` (HEAD when the run started). By the end HEAD was `3d3df34` (batches 97, 92b and 92c merged; 97 touched recruiting routes on 33 academic-unit records). Re-checked at `3d3df34`: all 61 targets still have `description` null, no evidence and `not_researched`, unchanged from `c1b45b9`; none of the 30 cited URLs or new source IDs is registered in `dataset/sources.json`.
- **Targets:** the 61 academic units held in batch 94 (description null, no evidence, `value_status.description` `not_researched`). All 61 were re-checked at the base commit and are still in that state.
- **Proposed: 30 lines.** Each comes from one `p` paragraph on a page of the unit's own site that is linked from the record's `website_url` page: an About-type page (About, About Us, Welcome, Why the Department), a Mission/Values page, an Overview/Introduction page or a Research page. No parent-institution page is cited.
- **Sources:** 30 new `org-page-<record_id>-<about|overview|mission|research>` entries in `new-sources.json`. No cited URL is in `dataset/sources.json` (checked after normalising scheme, `www` and the trailing slash) and no new ID collides, so `reused-sources.json` is `{}`.
- **Held: 31** (`held.json`):
  - 4 host refused in batch 94; not retried (harvard-math, mit-be, mit-linguistics, mit-physics). No request went to those hosts.
  - 15 with no About, Overview, Mission or Research page linked from the unit page: brandeis-biochemistry, brandeis-mathematics, bu-sph-hlpm, harvard-hbs-finance, mit-mta, tufts-bme, tufts-cbe, tufts-cee, tufts-ece, tufts-me, tufts-dmcb, tufts-mbm, and (Research page only, lab or topic blurbs) brandeis-computer-science, brandeis-physics, bu-ece.
  - 10 whose linked About-type page has no paragraph describing the unit as a whole (promotion, statistics, dean's or chair's letter, list-only mission, or no paragraph text in the served HTML): bu-biochemcellbio, bu-bme, bu-camed, bu-eng, bu-pardee, bu-questrom, bu-sph, harvard-hms-neurobiology, mit-history, tufts-engineering; plus umass-boston-mccormack (Research page, one promotional sentence).
  - 1 identity conflict: umass-boston-biochemistry (the page is a program run by two departments, as in batch 94).
  - None held as "not attempted in time".
- `python3 scripts/check_proposals.py review/batches/2026-12-18/98-academic-unit-description-about-page/proposals.jsonl`: "30 candidate lines pass format checks. Sources and claims remain unverified."

## Method

1. **Link discovery.** Re-fetched each record's `website_url` once (57 pages; the 4 refused hosts were skipped). Listed same-host links whose text or path says About, Overview, Mission, Who we are, Welcome, Introduction, Values or Research, restricted to the unit's own path where the host is shared (for example `bu.edu/eng/...`). Picked the unit's own About-type page first, then Mission/Values, then Research. University-wide About pages (for example brandeis.edu/about) were never used.
2. **Fetching.** curl with `-L`, a generic desktop Chrome User-Agent and only Accept and Accept-Language headers (no contact details), `--compressed`, one URL at a time with at least 0.6 s between requests; each status was checked before the next request was sent. A host would have been stopped at the first 401, 403, 429, connection failure or challenge page; none occurred. No browser, no sec.gov.
3. **Bot-check strings.** The three HMS homepages and the HMS Neurobiology About page contain an `_incapsula_resource` script reference and the MIT CEE pages a `g-recaptcha` form widget; all were ordinary pages (26-48 KB HMS, 190-330 KB CEE), not challenge pages; the HMS Neurobiology pages served their layout but render their body text with scripts (see held.json).
4. **Paragraph positions** (same rule as batch 94): non-empty `p` elements in source order after removing script, style, noscript, nav, header, footer, template and svg, skipping `p` inside h1-h3. The heading is the nearest preceding h1-h3; the locator gives the overall position and the position under that heading. Short stat captions and link prompts count as paragraphs. Each anchor (first three words) was checked to be unique on its page; umass-boston-school-for-environment uses six words because paragraph 6 also begins "The School for".
5. **Choice.** The first paragraph on the page that says what the unit as a whole is, teaches or studies. Earlier taglines, welcomes, field definitions, promotion and statistics are skipped, and each skip is explained in `ambiguity`.
6. **Values.** One sentence starting "A"/"An", 13-25 words, using the unit's own designation; rankings, counts, years, people's names and promotion dropped; aims and missions stay aims. A parent (Harvard Medical School, MIT, Northeastern, Tufts University, UMass Boston) is named only where the cited paragraph names it. Where the unit-kind or subject word comes from the unit's own name rather than the paragraph, `ambiguity` says so.
7. **Copy check.** Each value against the whole page text (tags stripped; script, style, noscript and template removed; nav, header and footer kept) plus every meta `content` value and the title: lower-cased, hyphens, slashes and dashes split, "&" read as "and", punctuation dropped. The longest shared word run is listed per line below; every value is at 4 words or fewer. No meta description was used as a source.

## Page choice per line and longest shared run

| Record | Cited URL (linked from homepage as) | Paragraph used | Words | Longest shared run |
|---|---|---|---|---|
| bc-chemistry | https://www.bc.edu/content/bc-web/schools/morrissey/departments/chemistry/research.html ("Overview (Research menu)") | Research page, opening paragraph of body text (the first under the heading "Research"), beginning "The Chemistry Department" | 13 | 3: "and chemical biology" |
| brandeis-biology | https://www.brandeis.edu/biology/department-values/index.html ("Department Values") | Department Values page, second paragraph of body text (the first under the heading "Mission Statement"), beginning "Our department strives" | 24 | 3: "the biological sciences" |
| bu-cds | https://www.bu.edu/cds-faculty/explore/about/ ("About CDS") | About CDS page, second paragraph of body text (the second under the heading "About CDS"), beginning "Founded in 2019," | 17 | 4: "and data driven inquiry" |
| bu-dental | https://www.bu.edu/dental/about/ ("About") | About page, sixth paragraph of body text (the first under the heading "A place to launch or advance your career"), beginning "The Henry M." | 23 | 4: "doctor of dental medicine" |
| bu-ppb | https://www.bumc.bu.edu/ppb/about/ ("About Us") | About Us page, fifth paragraph of body text (the fifth under the heading "About Us"), beginning "Advanced research in" | 23 | 4: "pharmacology physiology and biophysics" |
| bu-sargent | https://www.bu.edu/sargent/about-us/vision-mission-and-values/ ("Vision, Mission & Values") | Vision, Mission & Values page, opening paragraph of body text (the first under the heading "Our Mission"), beginning "Advancing a healthier," | 25 | 4: "health and rehabilitation sciences" |
| bu-vim | https://www.bumc.bu.edu/virol-immunol-microbio/about/ ("About") | About page, second paragraph of body text (the second under the heading "About"), beginning "Research in the" | 25 | 4: "the molecular biology of" |
| harvard-eps | https://eps.harvard.edu/about/ ("About") | About page, sixth paragraph of body text (the first under the heading "Our Mission"), beginning "Our department is" | 23 | 4: "through research and education" |
| harvard-government | https://www.gov.harvard.edu/about/why-harvard-dept-of-govt/ ("Why the Department of Government") | Why the Department of Government page, third paragraph of body text (the third under the heading "World-class resources. A wide range of ..."), beginning "We have strength" | 21 | 4: "american politics political theory" |
| harvard-hbs | https://www.hbs.edu/about ("About") | About page, opening paragraph of body text (the first under the heading "About"), beginning "Harvard Business School" | 20 | 4: "business and management practice" |
| harvard-hls | https://hls.harvard.edu/about/ ("About HLS") | About HLS page, 11th paragraph of body text (the first under the heading "Areas of Interest"), beginning "Law connects to" | 16 | 4: "learning opportunities and scholarship" |
| harvard-hms-cellbio | https://cellbio.hms.harvard.edu/about-us ("About Us") | About Us page, fifth paragraph of body text (the first under the heading "Our Research and Educational Priorities"), beginning "Over these past" | 25 | 4: "discoveries of molecular mechanisms" |
| harvard-hms-microbiology | https://micro.hms.harvard.edu/about-department ("Welcome") | About the department page, opening paragraph of body text (the first under the heading "About the department"), beginning "Welcome to the" | 20 | 3: "harvard medical school" |
| harvard-hsph-environmental-health | https://hsph.harvard.edu/department/environmental-health/about/ ("About") | About page, seventh paragraph of body text (the second under the heading "About the Department of Environmental Health"), beginning "Our research addresses" | 19 | 4: "climate change and sustainability" |
| mit-aeroastro | https://aeroastro.mit.edu/about-us/ ("About") | About page, opening paragraph of body text (the first under the heading "Our Mission"), beginning "In the MIT" | 22 | 4: "the future of aerospace" |
| mit-anthropology | https://anthropology.mit.edu/about ("About") | About page, second paragraph of body text (the second under the heading "MIT Anthropology"), beginning "MIT Anthropology faculty" | 23 | 4: "social identities and hierarchies" |
| mit-cee | https://cee.mit.edu/about/ ("About") | About page, second paragraph of body text (the first under the heading "MISSION"), beginning "In the MIT" | 24 | 4: "the human built environment" |
| mit-economics | https://economics.mit.edu/about ("About") | About page, opening paragraph of body text (the first under the heading "Who we are"), beginning "For over a" | 15 | 2: "mit economics" |
| mit-school-of-engineering | https://engineering.mit.edu/about ("About Us") | About Us page, opening paragraph of body text (the first under the heading "Our Mission"), beginning "The MIT School" | 21 | 4: "foundational and applied knowledge" |
| northeastern-coe | https://coe.northeastern.edu/about/ ("About") | About page, second paragraph of body text (the second under the heading "We are a leader in experiential ..."), beginning "The College of" | 20 | 2: "northeastern university" |
| northeastern-dmsb | https://damore-mckim.northeastern.edu/explore/ ("Introduction") | Explore D'Amore-McKim page, opening paragraph of body text (the first under the heading "Explore D'Amore-McKim"), beginning "At the D'Amore-McKim" | 22 | 4: "campuses and employer partners" |
| northeastern-khoury | https://www.khoury.northeastern.edu/mission-vision-values/ ("Mission, Vision, and Values") | Mission, Vision, and Values page, opening paragraph of body text (the first under the heading "Our mission"), beginning "To equip leaders" | 25 | 4: "computing systems that improve" |
| northeastern-policyschool | https://cssh.northeastern.edu/policyschool/about/ ("About") | About page, second paragraph of body text (the second under the heading "About"), beginning "The School of" | 24 | 4: "applied research and engagement" |
| tufts-anthropology | https://as.tufts.edu/anthropology/about ("About") | About page, opening paragraph of body text (the first under the heading "About"), beginning "Anthropologists study global" | 23 | 4: "culture and human rights" |
| tufts-as | https://as.tufts.edu/about ("About") | About page, opening paragraph of body text (the first under the heading "About"), beginning "Tufts University's largest" | 25 | 4: "intellectual and artistic engagement" |
| tufts-commhealth | https://as.tufts.edu/commhealth/about ("About") | About page, second paragraph of body text (the second under the heading "About"), beginning "CH courses span" | 23 | 3: "health and illness" |
| tufts-medicine | https://medicine.tufts.edu/about/school-medicine/about-school-medicine ("About School of Medicine") | About School of Medicine page, opening paragraph of body text (the first under the heading "About School of Medicine"), beginning "Tufts University School" | 15 | 3: "students to become" |
| tufts-sociology | https://as.tufts.edu/sociology/about ("About") | About page, second paragraph of body text (the second under the heading "About"), beginning "The mission of" | 22 | 3: "the sociological imagination" |
| tufts-vet | https://vet.tufts.edu/welcome ("Welcome") | Welcome page, second paragraph of body text (the first under the heading "Healing animals. Helping humans. Changing lives."), beginning "Cummings School of" | 19 | 4: "massachusetts and new england" |
| umass-boston-school-for-environment | https://www.umb.edu/environment/research/ ("Research") | Research & Impact page, opening paragraph of body text (the first under the heading "Research & Impact"), beginning "The School for the Environment (SFE)" | 15 | 4: "natural built and social" |

## Fetch log (all requests, in order)

Every request returned HTTP 200 except one 404 (harvard-government `?page_id=295`, the homepage's bare "About" link; not cited). Redirects: bu-questrom (adds slash), harvard-hbs-finance (to `/faculty/academic-units/finance`), mit-school-of-engineering About (`/about/` to `/about`). sha256 is of the served HTML (first 16 hex).

| # | Time (UTC) | Key | HTTP | Redirects | Final URL | sha256 |
|---|---|---|---|---|---|---|
| 1 | 2026-12-18 18:33:29 | bc-chemistry | 200 | 0 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/chemistry.html | 3abec40a353980ef |
| 2 | 2026-12-18 18:33:30 | brandeis-biochemistry | 200 | 0 | https://www.brandeis.edu/biochemistry/prospective-majors/bs-biochem.html | 6d4e817ff03ad2bb |
| 3 | 2026-12-18 18:33:30 | brandeis-biology | 200 | 0 | https://www.brandeis.edu/biology/index.html | 57490d16ed0314e8 |
| 4 | 2026-12-18 18:33:31 | brandeis-computer-science | 200 | 0 | https://www.brandeis.edu/computer-science/index.html | 15a583df21f4239e |
| 5 | 2026-12-18 18:33:32 | brandeis-mathematics | 200 | 0 | https://www.brandeis.edu/mathematics/undergraduate/index.html | 6c5cffc2f145a97d |
| 6 | 2026-12-18 18:33:33 | brandeis-physics | 200 | 0 | https://www.brandeis.edu/physics/index.html | 08891a003eb53758 |
| 7 | 2026-12-18 18:33:34 | bu-biochemcellbio | 200 | 0 | https://www.bumc.bu.edu/biochemcellbio/ | 950009d2d70838a3 |
| 8 | 2026-12-18 18:33:34 | bu-bme | 200 | 0 | https://www.bu.edu/eng/academics/departments-and-divisions/biomedical-engineering/ | 3144b8192508193d |
| 9 | 2026-12-18 18:33:35 | bu-camed | 200 | 0 | https://www.bumc.bu.edu/camed/ | 544b2555787a70b3 |
| 10 | 2026-12-18 18:33:36 | bu-cds | 200 | 0 | https://www.bu.edu/cds-faculty/ | d2e749ad60ac2a5a |
| 11 | 2026-12-18 18:33:37 | bu-dental | 200 | 0 | https://www.bu.edu/dental/ | 1ffdba56fe358ebf |
| 12 | 2026-12-18 18:33:38 | bu-ece | 200 | 0 | https://www.bu.edu/eng/academics/departments-and-divisions/electrical-and-computer-engineering/ | c31e8048f8fbd511 |
| 13 | 2026-12-18 18:33:38 | bu-eng | 200 | 0 | https://www.bu.edu/eng/ | 8dba013f50a6969f |
| 14 | 2026-12-18 18:33:39 | bu-pardee | 200 | 0 | https://www.bu.edu/pardeeschool/ | 12ae4768450d08b9 |
| 15 | 2026-12-18 18:33:40 | bu-ppb | 200 | 0 | https://www.bumc.bu.edu/ppb/ | b0f23b7bdc672d04 |
| 16 | 2026-12-18 18:33:41 | bu-questrom | 200 | 1 | https://www.bu.edu/questrom/ | 0538a911f931c090 |
| 17 | 2026-12-18 18:33:42 | bu-sargent | 200 | 0 | https://www.bu.edu/sargent/ | 4388576b332fed09 |
| 18 | 2026-12-18 18:33:43 | bu-sph-hlpm | 200 | 0 | https://www.bu.edu/sph/departments/health-law-policy-and-management/ | 7290117956c855fc |
| 19 | 2026-12-18 18:33:43 | bu-sph | 200 | 0 | https://www.bu.edu/sph/ | 748fe00c7fc0b7a3 |
| 20 | 2026-12-18 18:33:44 | bu-vim | 200 | 0 | https://www.bumc.bu.edu/virol-immunol-microbio/ | b00d2a80e9d2cec0 |
| 21 | 2026-12-18 18:33:45 | harvard-eps | 200 | 0 | https://eps.harvard.edu/ | 8e5bbac1656ce6ad |
| 22 | 2026-12-18 18:33:46 | harvard-government | 200 | 0 | https://www.gov.harvard.edu/ | 4523ae0a7b8bc1ab |
| 23 | 2026-12-18 18:33:47 | harvard-hbs-finance | 200 | 1 | https://www.hbs.edu/faculty/academic-units/finance | 5038105b345a9b97 |
| 24 | 2026-12-18 18:33:48 | harvard-hbs | 200 | 0 | https://www.hbs.edu/ | d2ff366881d8adfc |
| 25 | 2026-12-18 18:33:49 | harvard-hls | 200 | 0 | https://hls.harvard.edu/ | e24c6bf405cc3207 |
| 26 | 2026-12-18 18:33:50 | harvard-hms-cellbio | 200 | 0 | https://cellbio.hms.harvard.edu/ | 89b12cefae1235bf |
| 27 | 2026-12-18 18:33:51 | harvard-hms-microbiology | 200 | 0 | https://micro.hms.harvard.edu/ | ad3a083ffb198c4d |
| 28 | 2026-12-18 18:33:51 | harvard-hms-neurobiology | 200 | 0 | https://neuro.hms.harvard.edu/ | 55612cf8d103b49d |
| 29 | 2026-12-18 18:33:52 | harvard-hsph-environmental-health | 200 | 0 | https://hsph.harvard.edu/department/environmental-health/ | e71c5af325e7fbcf |
| 30 | 2026-12-18 18:33:53 | mit-aeroastro | 200 | 0 | https://aeroastro.mit.edu/ | cd58c1e9f80f35f9 |
| 31 | 2026-12-18 18:33:54 | mit-anthropology | 200 | 0 | https://anthropology.mit.edu/ | c37f206978ad245f |
| 32 | 2026-12-18 18:33:55 | mit-cee | 200 | 0 | https://cee.mit.edu/ | e87d4565d57289a2 |
| 33 | 2026-12-18 18:33:55 | mit-economics | 200 | 0 | https://economics.mit.edu/ | f85710161b13a9fd |
| 34 | 2026-12-18 18:33:56 | mit-history | 200 | 0 | https://history.mit.edu/ | 5698060863bd2c64 |
| 35 | 2026-12-18 18:33:57 | mit-mta | 200 | 0 | https://mta.mit.edu/ | f9d3f9eb493f3dd9 |
| 36 | 2026-12-18 18:33:58 | mit-school-of-engineering | 200 | 0 | https://engineering.mit.edu/ | bbb6b50364274968 |
| 37 | 2026-12-18 18:33:59 | northeastern-coe | 200 | 0 | https://coe.northeastern.edu/ | c50ba454348ed0e9 |
| 38 | 2026-12-18 18:33:59 | northeastern-dmsb | 200 | 0 | https://damore-mckim.northeastern.edu/ | 1b1db14da1254498 |
| 39 | 2026-12-18 18:34:00 | northeastern-khoury | 200 | 0 | https://www.khoury.northeastern.edu/ | 698c896310d3ee6f |
| 40 | 2026-12-18 18:34:01 | northeastern-policyschool | 200 | 0 | https://cssh.northeastern.edu/policyschool/ | c36eb7535e97d8ce |
| 41 | 2026-12-18 18:34:02 | tufts-anthropology | 200 | 0 | https://as.tufts.edu/anthropology | 766887e2ff72a434 |
| 42 | 2026-12-18 18:34:02 | tufts-as | 200 | 0 | https://as.tufts.edu/ | e8d733d39673e189 |
| 43 | 2026-12-18 18:34:03 | tufts-bme | 200 | 0 | https://engineering.tufts.edu/departments/biomedical-engineering | c9aa3e9ffa34da7e |
| 44 | 2026-12-18 18:34:04 | tufts-cbe | 200 | 0 | https://engineering.tufts.edu/departments/chemical-biological-engineering | d70f3ff9a61850c3 |
| 45 | 2026-12-18 18:34:05 | tufts-cee | 200 | 0 | https://engineering.tufts.edu/departments/civil-environmental-engineering | 8e786292f8c02347 |
| 46 | 2026-12-18 18:34:05 | tufts-commhealth | 200 | 0 | https://as.tufts.edu/commhealth | 5d6f701354f67a07 |
| 47 | 2026-12-18 18:34:06 | tufts-dmcb | 200 | 0 | https://medicine.tufts.edu/about/departments-offices/academic-departments/developmental-molecular-chemical-biology | 38d38eb2291ed612 |
| 48 | 2026-12-18 18:34:07 | tufts-ece | 200 | 0 | https://engineering.tufts.edu/departments/electrical-computer-engineering | 1cdd5ad12b1e6250 |
| 49 | 2026-12-18 18:34:07 | tufts-engineering | 200 | 0 | https://engineering.tufts.edu/ | 8d4949774436cbf1 |
| 50 | 2026-12-18 18:34:08 | tufts-mbm | 200 | 0 | https://medicine.tufts.edu/about/departments-offices/academic-departments/molecular-biology-and-microbiology | e38f3ba1641951f8 |
| 51 | 2026-12-18 18:34:09 | tufts-me | 200 | 0 | https://engineering.tufts.edu/departments/mechanical-engineering | 28e2b37d49364b5b |
| 52 | 2026-12-18 18:34:09 | tufts-medicine | 200 | 0 | https://medicine.tufts.edu/ | a3c7e1069ae803ae |
| 53 | 2026-12-18 18:34:10 | tufts-sociology | 200 | 0 | https://as.tufts.edu/sociology | 0836508253d55bf4 |
| 54 | 2026-12-18 18:34:11 | tufts-vet | 200 | 0 | https://vet.tufts.edu/ | 108916b633f21d53 |
| 55 | 2026-12-18 18:34:12 | umass-boston-biochemistry | 200 | 0 | https://www.umb.edu/science-mathematics/academic-departments/biochemistry/ | 933ccbf8dec3eaa0 |
| 56 | 2026-12-18 18:34:12 | umass-boston-mccormack | 200 | 0 | https://www.umb.edu/mccormack/ | 6f266c9c795bc716 |
| 57 | 2026-12-18 18:34:13 | umass-boston-school-for-environment | 200 | 0 | https://www.umb.edu/environment/ | a2e87db6892e127b |
| 58 | 2026-12-18 18:35:37 | bc-chemistry__about | 200 | 0 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/chemistry/about.html | 4111ea075e2d089e |
| 59 | 2026-12-18 18:35:38 | brandeis-biochemistry__home | 200 | 0 | https://www.brandeis.edu/biochemistry/index.html | abe4e59b39a2a17a |
| 60 | 2026-12-18 18:35:39 | brandeis-biology__values | 200 | 0 | https://www.brandeis.edu/biology/department-values/index.html | 7ea2f34921bc497b |
| 61 | 2026-12-18 18:35:40 | brandeis-computer-science__research | 200 | 0 | https://www.brandeis.edu/computer-science/research/index.html | a467ced3c257ebd1 |
| 62 | 2026-12-18 18:35:40 | brandeis-physics__research | 200 | 0 | https://www.brandeis.edu/physics/research/index.html | beec4ce98ebabaa0 |
| 63 | 2026-12-18 18:35:41 | bu-biochemcellbio__research | 200 | 0 | https://www.bumc.bu.edu/biochemcellbio/research/ | 80d1f16be0d78e70 |
| 64 | 2026-12-18 18:35:42 | bu-bme__about | 200 | 0 | https://www.bu.edu/eng/academics/departments-and-divisions/biomedical-engineering/department-resources/about-bme/ | 1c1990786ec9b5d0 |
| 65 | 2026-12-18 18:35:43 | bu-camed__about | 200 | 0 | https://www.bumc.bu.edu/camed/about/ | a2fe32b276d63d04 |
| 66 | 2026-12-18 18:35:44 | bu-cds__about | 200 | 0 | https://www.bu.edu/cds-faculty/explore/about/ | b71038470febb896 |
| 67 | 2026-12-18 18:35:45 | bu-dental__about | 200 | 0 | https://www.bu.edu/dental/about/ | a89b556a0aa58c54 |
| 68 | 2026-12-18 18:35:46 | bu-ece__research | 200 | 0 | https://www.bu.edu/eng/academics/departments-and-divisions/electrical-and-computer-engineering/research/ | fc6c324422b77443 |
| 69 | 2026-12-18 18:35:48 | bu-eng__about | 200 | 0 | https://www.bu.edu/eng/about-eng/ | 2a816a4acd599517 |
| 70 | 2026-12-18 18:35:48 | bu-pardee__about | 200 | 0 | https://www.bu.edu/pardeeschool/about/ | 8149a268edbb60f4 |
| 71 | 2026-12-18 18:35:49 | bu-ppb__about | 200 | 0 | https://www.bumc.bu.edu/ppb/about/ | 60c9d765a80f34ca |
| 72 | 2026-12-18 18:35:50 | bu-questrom__about | 200 | 0 | https://www.bu.edu/questrom/about/ | 608808128092590a |
| 73 | 2026-12-18 18:35:51 | bu-sargent__about | 200 | 0 | https://www.bu.edu/sargent/about-us/ | 798df9c33c7bf5ca |
| 74 | 2026-12-18 18:35:51 | bu-sph__about | 200 | 0 | https://www.bu.edu/sph/about/ | 0a38219e12b76633 |
| 75 | 2026-12-18 18:35:52 | bu-vim__about | 200 | 0 | https://www.bumc.bu.edu/virol-immunol-microbio/about/ | 7150364cbfa2955e |
| 76 | 2026-12-18 18:35:53 | harvard-eps__about | 200 | 0 | https://eps.harvard.edu/about/ | 96c85c02391b1b4c |
| 77 | 2026-12-18 18:35:54 | harvard-government__about | 404 | 0 | https://www.gov.harvard.edu/?page_id=295 | d6f1927d52321fe9 |
| 78 | 2026-12-18 18:35:55 | harvard-hbs__about | 200 | 0 | https://www.hbs.edu/about | afbe3ffb616e5fda |
| 79 | 2026-12-18 18:35:56 | harvard-hls__about | 200 | 0 | https://hls.harvard.edu/about/ | 03e5bc455f0a5049 |
| 80 | 2026-12-18 18:35:57 | harvard-hms-cellbio__about | 200 | 0 | https://cellbio.hms.harvard.edu/about-us | ce00bc00083a0bc6 |
| 81 | 2026-12-18 18:35:58 | harvard-hms-microbiology__about | 200 | 0 | https://micro.hms.harvard.edu/about-department | 189e0c89d5348f41 |
| 82 | 2026-12-18 18:35:58 | harvard-hms-neurobiology__about | 200 | 0 | https://neuro.hms.harvard.edu/life-department/about-us | 8c568dd9f71a0eba |
| 83 | 2026-12-18 18:35:59 | harvard-hsph-environmental-health__about | 200 | 0 | https://hsph.harvard.edu/department/environmental-health/about/ | 8afdd47db42f8614 |
| 84 | 2026-12-18 18:36:00 | mit-aeroastro__about | 200 | 0 | https://aeroastro.mit.edu/about-us/ | 3bccd7a89f776a32 |
| 85 | 2026-12-18 18:36:01 | mit-anthropology__about | 200 | 0 | https://anthropology.mit.edu/about | 334216e04c80aeff |
| 86 | 2026-12-18 18:36:01 | mit-cee__about | 200 | 0 | https://cee.mit.edu/about/ | 53ee03e952033884 |
| 87 | 2026-12-18 18:36:03 | mit-economics__about | 200 | 0 | https://economics.mit.edu/about | 7da3e3d0629ee37f |
| 88 | 2026-12-18 18:36:04 | mit-history__about | 200 | 0 | https://history.mit.edu/about/ | cc9c5a539d1b30d0 |
| 89 | 2026-12-18 18:36:05 | mit-school-of-engineering__about | 200 | 1 | https://engineering.mit.edu/about | e8f0edfe324f8177 |
| 90 | 2026-12-18 18:36:06 | northeastern-coe__about | 200 | 0 | https://coe.northeastern.edu/about/ | 9acee04054c94cad |
| 91 | 2026-12-18 18:36:07 | northeastern-dmsb__explore | 200 | 0 | https://damore-mckim.northeastern.edu/explore/ | b43c043d58e0925b |
| 92 | 2026-12-18 18:36:08 | northeastern-khoury__mission | 200 | 0 | https://www.khoury.northeastern.edu/mission-vision-values/ | 3e2f9aa1c82293f6 |
| 93 | 2026-12-18 18:36:09 | northeastern-policyschool__about | 200 | 0 | https://cssh.northeastern.edu/policyschool/about/ | 1e7fc8339d78fcf5 |
| 94 | 2026-12-18 18:36:10 | tufts-anthropology__about | 200 | 0 | https://as.tufts.edu/anthropology/about | 18b12b0b13429c0e |
| 95 | 2026-12-18 18:36:11 | tufts-as__about | 200 | 0 | https://as.tufts.edu/about | 483561df513067f2 |
| 96 | 2026-12-18 18:36:12 | tufts-commhealth__about | 200 | 0 | https://as.tufts.edu/commhealth/about | 00483e4f515bbd3d |
| 97 | 2026-12-18 18:36:12 | tufts-engineering__about | 200 | 0 | https://engineering.tufts.edu/about | a644c6aa5fc63914 |
| 98 | 2026-12-18 18:36:13 | tufts-medicine__about | 200 | 0 | https://medicine.tufts.edu/about/school-medicine/about-school-medicine | 98fbaece3d05bff5 |
| 99 | 2026-12-18 18:36:14 | tufts-sociology__about | 200 | 0 | https://as.tufts.edu/sociology/about | 73dec3989c821d60 |
| 100 | 2026-12-18 18:36:14 | tufts-vet__welcome | 200 | 0 | https://vet.tufts.edu/welcome | 51c91d96839eff52 |
| 101 | 2026-12-18 18:36:15 | umass-boston-mccormack__research | 200 | 0 | https://www.umb.edu/mccormack/research/ | 9828434d4af443fb |
| 102 | 2026-12-18 18:36:16 | umass-boston-school-for-environment__research | 200 | 0 | https://www.umb.edu/environment/research/ | 0f0319ceb1147a82 |
| 103 | 2026-12-18 18:38:11 | bc-chemistry__research | 200 | 0 | https://www.bc.edu/content/bc-web/schools/morrissey/departments/chemistry/research.html | 4e19a72affa71fd6 |
| 104 | 2026-12-18 18:38:12 | bu-biochemcellbio__chairswelcome | 200 | 0 | https://www.bumc.bu.edu/biochemcellbio/people/chairs-welcome/ | 4df80dc0944d717e |
| 105 | 2026-12-18 18:38:13 | bu-bme__mission | 200 | 0 | https://www.bu.edu/eng/academics/departments-and-divisions/biomedical-engineering/department-resources/about-bme/mission-statement/ | 5f41c30494d990b5 |
| 106 | 2026-12-18 18:38:14 | bu-sargent__mission | 200 | 0 | https://www.bu.edu/sargent/about-us/vision-mission-and-values/ | ba98ad702835be75 |
| 107 | 2026-12-18 18:38:15 | harvard-government__why | 200 | 0 | https://www.gov.harvard.edu/about/why-harvard-dept-of-govt/ | a9c8c8029e596cdb |
| 108 | 2026-12-18 18:38:16 | harvard-hms-neurobiology__research | 200 | 0 | https://neuro.hms.harvard.edu/our-research-0 | e2938ff0bd3c4242 |
| 109 | 2026-12-18 18:38:17 | tufts-engineering__mission | 200 | 0 | https://engineering.tufts.edu/about/mission | 29bf0a614a7dde07 |

## Points for the reviewer

- **Thin or promotion-stripped values.** harvard-hls (every About paragraph is a superlative; only "learning and scholarship across law and justice" remains), mit-economics (promotional paragraph; only its three activities kept), tufts-medicine (prepares providers and researchers, nothing on subjects), harvard-hbs ("influencing business and management practice" is the paragraph's own claim, kept without "worldwide"). Reject if a paragraph that is mostly promotion should not be used.
- **Paragraphs near student-facing text.** bu-dental's paragraph is third-person and lists all the school's programs, but sits under a heading addressed to students and among applicant-facing paragraphs. northeastern-dmsb's paragraph describes the school's experiential learning model. tufts-commhealth and tufts-anthropology describe the department through its courses (both departments are mainly undergraduate).
- **Page types.** harvard-government cites "Why the Department of Government" (under `/about/`); tufts-vet cites the school's "Welcome" page, a third-person overview (not a dean's letter), keyed `-about`; northeastern-dmsb cites the page linked as "Introduction", keyed `-overview`; harvard-hms-microbiology cites the page linked as "Welcome" whose h1 is "About the department"; brandeis-biology cites the Department Values page's "Mission Statement" paragraph, keyed `-mission`.
- **Unit-kind words.** mit-anthropology says "program" (the paragraph's own word; record unit_kind department). bu-cds says "faculty" (record name and unit_kind; the paragraph also says "academic unit"). northeastern-policyschool says "school" (record unit_kind department). mit-economics says "department" although the paragraph says "MIT Economics" and "our program". bu-sargent ("college", "health and rehabilitation sciences") and northeastern-khoury ("computer sciences college") take those words from the unit's name, not the paragraph.
- **Later paragraphs.** bu-ppb uses paragraph 5 (names the sciences and training programs) rather than the mission in paragraph 1, which names no subject; harvard-hsph-environmental-health uses paragraph 7 (research areas) rather than the promotional paragraph 6; harvard-eps uses the "Our Mission" paragraph and not the chair's welcome letter on the same page.
- **Locator quoting a year.** bu-cds's paragraph begins "Founded in 2019,"; the year is only in the locator anchor, not the value. The reviewer may prefer a longer anchor without it.
- **Leads left for an owner decision (held).** bu-biochemcellbio has a usable description only in the Chair's Welcome letter; tufts-engineering's mission is a bulleted list; harvard-hms-neurobiology's About pages render their text with scripts; brandeis-biochemistry's record `website_url` is a program page while the department's own homepage is `/biochemistry/index.html`.
- No email, phone or street address from any page is used or quoted in the batch files; the held reasons describe contact blocks without quoting them.
- Scratch: `<scratch>/prop-98/` holds `home/` and `about/` (fetched HTML), `fetchlog.jsonl` (every request with time, status, final URL, size, sha256), `drafts.json`, `runs.txt` and the scripts in `scripts/`.
