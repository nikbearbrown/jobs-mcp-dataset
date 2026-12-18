# Review notes: batch 97 (academic-unit recruiting routes)

Reviewer: independent reviewer agent (reviewer-97), 2026-12-18. Branch `dataset/2026-12-18-reviewed-batches-2`, HEAD `5d6bff0f813d99652739d3237e9b86430f59dc7b` (equals the batch's base_commit). Only `verdicts.jsonl` and this file were written in the repository. No record, `dataset/sources.json`, script or git state was changed.

## Summary

- **36 lines: 33 accepted, 3 rejected.** No line needs more evidence, and none conflicts.
- **Rejected (3), each because the target is not a recruiting page for the unit as checked today:**
  - `bc-computer-science`: the "Job Openings" page holds only student employment.
  - `harvard-eps`: the "Employment Opportunities" page holds two postdoctoral fellowship programmes and an undergraduate student employment section.
  - `bu-questrom`: the button points to an older SilkRoad ePostings board whose all-positions view is empty. BU's live boards are on jobs.silkroad.com.
- **HBS (11 lines) accepted with corrections.**
  - The 10 unit cards are one shared HBS content block. It sits in the body of the unit pages, so I treat it as section body content, not site chrome, and accept the lines as parent routes.
  - The locator override below says the block is shared.
  - Scope corrections cover HBS, the 10 units and the GSD, because the targets are not strictly faculty-only.
- **Sources.**
  - Add 8 of the 9 new sources, with corrected titles. Leave out `org-page-bu-questrom-faculty`.
  - Widen 25 of the 27 reused sources exactly as proposed. Do not widen `org-page-bc-computer-science-home` or `org-page-harvard-eps-home`.
  - `org-page-harvard-hms-cellbio-home` is not registered under any other ID.
- **Held items.** I spot-checked 6 held lines: 5 holds are justified and 1 is over-cautious. `harvard-scrb`'s link is also in the site's flyout navigation, not only the footer. The 27 parent-school-navigation holds should stay held in this batch (reasons below).

## Method

- **Reading.** I read the following:
  - README.md, CONTRIBUTING.md, the `recruiting_routes` item definition for `academic_unit` in dataset/record.schema.json, and scripts/apply_reviewed_batch.py.
  - careers-routes-review-notes.md and org-hosts-routes-review-notes.md.
  - The existing university, healthcare and academic-unit routes, for house style. The 54 existing academic-unit routes are Research Jobs `shared_or_parent_route` items with `link_ownership` null and `not_checked`. Verified parent routes use `shared_or_parent_route`, `parent` and a scope saying coverage is not established. SilkRoad boards are keyed by the jobs.silkroad.com path.
  - The batch's proposals, notes, new-sources.json, reused-sources.json and held.json.
  - I did not open the proposer's scratch folder or any other reviewer's folder.
- **Records.** For every line I checked the following:
  - `record_path` exists and `organization_id` equals `record_id`.
  - `recruiting_routes` is `[]` and `value_status.recruiting_routes` is `not_researched`, matching `current_status` and `current_value`.
  - `git diff 5d6bff0f` shows no change to the record at HEAD or in the working tree.
- **Sources.**
  - **New sources.** I normalised scheme, `www` and trailing slash. The 9 new IDs and URLs are not in dataset/sources.json, including near-variants such as hbs.edu/faculty/Pages, the bu.edu/cds-faculty homepage and seas.harvard.edu/about-us. The only clash with another pending batch is batch 95's `org-page-harvard-hms-cellbio-location`, which has the same URL as `org-page-harvard-hms-cellbio-home`.
  - **Reused sources.** Each of the 27 resolves to exactly one registry entry with the proposal's URL. Each current reuse line in notes.md matches dataset/sources.json at HEAD; `org-home-bc-engineering` already carries batch 95's city/state widening. A script confirmed that every widened line keeps every existing item and exclusion and adds only the clause "and a public navigation link to a recruiting page named in the locator".
- **Fetching.**
  - I fetched 77 URLs with curl (`-L`, max 10 redirects, 30 s timeout), a generic desktop Chrome User-Agent and only Accept and Accept-Language headers, about 1 s apart. All 77 answered HTTP 200; there were no bot checks, rate limits or access denials.
  - Pages were saved in my scratch folder and parsed with `python3 -I`, using standard-library HTMLParser scripts kept in a separate folder. For each cited anchor the scripts read text, resolved href, landmark chain (header, nav, main, aside, footer, with ids and classes) and enclosing menu label.
  - I did not contact Workday (myworkdayjobs.com or myworkdaysite.com), as.tufts.edu, jobs.tufts.edu or sec.gov. I used no browser, did not log in, and submitted or accepted nothing.
- **No vacancy details.** No job titles, counts or other vacancy details appear in the verdicts or in these notes. Target pages are described only by title, H1 and kind of section.

## Fetch log (2026-12-18, UTC)

Keys: record IDs (and `-home`, `-faculty`, `-joinus`) are linking pages; `t-*` are route targets; `h-*` are held spot-checks; `x-*` are the two extra HBS pages used to test whether the HBS card is site-wide.

| Fetched (UTC) | Key | URL | HTTP | Redirects → final URL | sha256 (16) |
|---|---|---|---|---|---|
| 18:26:40 | bc-biology | https://www.bc.edu/content/bc-web/schools/morrissey/departments/biology.html | 200 | 0 | `6cc77acb5179cb5f` |
| 18:26:41 | bc-carroll | https://www.bc.edu/content/bc-web/schools/carroll-school.html | 200 | 0 | `7bb280c7025b92ff` |
| 18:26:42 | bc-chemistry | https://www.bc.edu/content/bc-web/schools/morrissey/departments/chemistry.html | 200 | 0 | `3abec40a353980ef` |
| 18:26:44 | bc-computer-science | https://www.bc.edu/content/bc-web/schools/morrissey/departments/computer-science.html | 200 | 0 | `f23363d1dc245ae0` |
| 18:26:45 | bc-eesc | https://www.bc.edu/content/bc-web/schools/morrissey/departments/eesc.html | 200 | 0 | `6443c1c30d5ad4e6` |
| 18:26:46 | bc-engineering | https://www.bc.edu/content/bc-web/schools/morrissey/departments/engineering.html | 200 | 0 | `6fac68748fce853f` |
| 18:26:47 | bc-math | https://www.bc.edu/content/bc-web/schools/morrissey/departments/math.html | 200 | 0 | `61c1e60f142e742b` |
| 18:26:48 | bc-physics | https://www.bc.edu/content/bc-web/schools/morrissey/departments/physics.html | 200 | 0 | `c5689a55ad00a31a` |
| 18:26:49 | bc-psychology-neuroscience | https://www.bc.edu/content/bc-web/schools/morrissey/departments/psychology-neuroscience.html | 200 | 0 | `bcb9e6309a10291b` |
| 18:26:51 | bc-sociology | https://www.bc.edu/content/bc-web/schools/morrissey/departments/sociology.html | 200 | 0 | `4f4c14b51766d8a9` |
| 18:26:52 | brandeis-mathematics | https://www.brandeis.edu/mathematics/undergraduate/index.html | 200 | 0 | `6c5cffc2f145a97d` |
| 18:26:54 | bu-cds-home | https://www.bu.edu/cds-faculty/ | 200 | 0 | `d39802c12195bb1e` |
| 18:26:56 | bu-cds-joinus | https://www.bu.edu/cds-faculty/culture-community/join-us/ | 200 | 0 | `8d319a6042f70f2a` |
| 18:26:57 | bu-questrom-home | https://www.bu.edu/questrom | 200 | 1 → https://www.bu.edu/questrom/ | `0538a911f931c090` |
| 18:26:59 | bu-questrom-faculty | https://www.bu.edu/questrom/faculty/ | 200 | 0 | `4fab9d35d1212275` |
| 18:27:00 | bu-sargent | https://www.bu.edu/sargent/ | 200 | 0 | `d252a5c9661f3642` |
| 18:27:01 | bu-ssw | https://www.bu.edu/ssw/ | 200 | 0 | `ff865965cd662642` |
| 18:27:03 | dana-farber-civ | https://www.dana-farber.org/research/departments-centers/cancer-immunology-virology | 200 | 0 | `f7f0f8fe9fc77daf` |
| 18:27:04 | harvard-eps | https://eps.harvard.edu/ | 200 | 0 | `8e5bbac1656ce6ad` |
| 18:27:06 | harvard-gsd | https://www.gsd.harvard.edu/ | 200 | 0 | `0e602ddcb4cc1232` |
| 18:27:07 | harvard-gse | https://www.gse.harvard.edu/ | 200 | 0 | `a5c6458abc18521b` |
| 18:27:08 | harvard-hbs-home | https://www.hbs.edu/ | 200 | 0 | `73c42e75d3cc61fb` |
| 18:27:10 | harvard-hbs-faculty | https://www.hbs.edu/faculty | 200 | 0 | `bbebae99ca9bd416` |
| 18:27:11 | harvard-hbs-am | https://www.hbs.edu/faculty/units/am/Pages/default.aspx | 200 | 1 → https://www.hbs.edu/faculty/academic-units/accounting-and-management | `f36dbdb3415471ce` |
| 18:27:13 | harvard-hbs-bgie | https://www.hbs.edu/faculty/units/bgie/Pages/default.aspx | 200 | 1 → https://www.hbs.edu/faculty/academic-units/business-government-and-the-international-economy | `d9096eaf1bf65a47` |
| 18:27:15 | harvard-hbs-em | https://www.hbs.edu/faculty/units/em/Pages/default.aspx | 200 | 1 → https://www.hbs.edu/faculty/academic-units/entrepreneurial-management | `a11de9a557d68292` |
| 18:27:16 | harvard-hbs-finance | https://www.hbs.edu/faculty/units/finance/Pages/default.aspx | 200 | 1 → https://www.hbs.edu/faculty/academic-units/finance | `b080b106609cbed6` |
| 18:27:18 | harvard-hbs-gm | https://www.hbs.edu/faculty/units/gm/Pages/default.aspx | 200 | 1 → https://www.hbs.edu/faculty/academic-units/general-management | `f0caf3e9586e37dd` |
| 18:27:20 | harvard-hbs-marketing | https://www.hbs.edu/faculty/units/marketing/Pages/default.aspx | 200 | 1 → https://www.hbs.edu/faculty/academic-units/marketing | `0d4ffbe0c0028244` |
| 18:27:22 | harvard-hbs-nom | https://www.hbs.edu/faculty/units/nom/Pages/default.aspx | 200 | 1 → https://www.hbs.edu/faculty/academic-units/negotiation-organization-and-markets | `19f37138165e3848` |
| 18:27:23 | harvard-hbs-ob | https://www.hbs.edu/faculty/units/ob/Pages/default.aspx | 200 | 1 → https://www.hbs.edu/faculty/academic-units/organizational-behavior | `8739780d6ce46962` |
| 18:27:25 | harvard-hbs-strategy | https://www.hbs.edu/faculty/units/strategy/Pages/default.aspx | 200 | 1 → https://www.hbs.edu/faculty/academic-units/strategy | `0d377083aa538b7c` |
| 18:27:27 | harvard-hbs-tom | https://www.hbs.edu/faculty/units/tom/Pages/default.aspx | 200 | 1 → https://www.hbs.edu/faculty/academic-units/technology-and-operations-management | `6c29eccf3bad6e8c` |
| 18:27:29 | harvard-hms-cellbio | https://cellbio.hms.harvard.edu/ | 200 | 0 | `a4579328acb8950b` |
| 18:27:30 | harvard-hms-dbmi | https://dbmi.hms.harvard.edu/ | 200 | 0 | `b22d7a4af58428c0` |
| 18:27:31 | harvard-hms-hcp | https://hcp.hms.harvard.edu/ | 200 | 0 | `a7d0b387786b68cc` |
| 18:27:33 | harvard-hsph-biostatistics | https://hsph.harvard.edu/department/biostatistics/ | 200 | 0 | `18ec79c261cbb1e6` |
| 18:27:34 | harvard-hsph-ghp | https://hsph.harvard.edu/department/global-health-population/ | 200 | 0 | `41fa9992324d0224` |
| 18:27:35 | harvard-seas | https://seas.harvard.edu/ | 200 | 0 | `be901b22a5210b8e` |
| 18:27:36 | t-bc-biology | https://www.bc.edu/content/bc-web/schools/morrissey/departments/biology/about/open-positions.html | 200 | 0 | `91224723e88ba7ae` |
| 18:27:38 | t-bc-carroll | https://www.bc.edu/content/bc-web/schools/carroll-school/faculty-research/jobs.html | 200 | 0 | `772342e3a3d44eaa` |
| 18:27:39 | t-bc-chemistry | https://www.bc.edu/content/bc-web/schools/morrissey/departments/chemistry/about/open-positions.html | 200 | 0 | `18984cf2e3bfd706` |
| 18:27:40 | t-bc-computer-science | https://www.bc.edu/content/bc-web/schools/morrissey/departments/computer-science/about/job-openings.html | 200 | 0 | `6825be205094268f` |
| 18:27:41 | t-bc-eesc | https://www.bc.edu/content/bc-web/schools/morrissey/departments/eesc/about/openings.html | 200 | 0 | `f0f626a61b6ec920` |
| 18:27:42 | t-bc-engineering | https://www.bc.edu/content/bc-web/schools/morrissey/departments/engineering/about/open-positions.html | 200 | 0 | `9c132c746d780f8e` |
| 18:27:43 | t-bc-math | https://www.bc.edu/content/bc-web/schools/morrissey/departments/math/about/open-positions.html | 200 | 0 | `41eb4761498d75fa` |
| 18:27:45 | t-bc-physics | https://www.bc.edu/content/bc-web/schools/morrissey/departments/physics/about/open-positions.html | 200 | 0 | `554b0fe1c5cc6308` |
| 18:27:46 | t-bc-psychology-neuroscience | https://www.bc.edu/content/bc-web/schools/morrissey/departments/psychology-neuroscience/about/openings.html | 200 | 0 | `606a206dab303d52` |
| 18:27:47 | t-bc-sociology | https://www.bc.edu/content/bc-web/schools/morrissey/departments/sociology/about/open-positions.html | 200 | 0 | `4644da4d734da9fc` |
| 18:27:49 | t-brandeis-mathematics | https://www.brandeis.edu/mathematics/jobs-open/index.html | 200 | 0 | `f6f9d40e0a1e8b1c` |
| 18:27:50 | t-bu-cds | https://www.bu.edu/cds-faculty/culture-community/join-us/faculty-positions/ | 200 | 0 | `b01ac4f1e4e8cfb3` |
| 18:27:51 | t-bu-questrom | https://bu.silkroad.com/epostings/index.cfm?fuseaction=app.allpositions&company_id=15509&version=1 | 200 | 0 | `8905de8ac3fda0a1` |
| 18:27:53 | t-bu-sargent | https://www.bu.edu/sargent/about-us/work-with-us/ | 200 | 0 | `08bd13c88ba04e2d` |
| 18:27:54 | t-bu-ssw | https://www.bu.edu/ssw/about/work-with-us/ | 200 | 0 | `a809dda0c8e1a9ea` |
| 18:27:55 | t-dana-farber-civ | https://www.dana-farber.org/research/departments-centers/cancer-immunology-virology/careers | 200 | 0 | `35460944d6bb7d1c` |
| 18:27:57 | t-harvard-eps | https://eps.harvard.edu/about/employment-opportunities/ | 200 | 0 | `c7c053b055077382` |
| 18:27:58 | t-harvard-gsd | https://www.gsd.harvard.edu/offices-and-facilities/faculty-affairs/open-positions/ | 200 | 0 | `0ad700d16693f316` |
| 18:27:59 | t-harvard-gsd-careers | https://www.gsd.harvard.edu/about/careers-at-the-gsd/ | 200 | 0 | `8d7d6a0ee73a3c74` |
| 18:28:02 | t-harvard-gse | https://www.gse.harvard.edu/about/careers | 200 | 0 | `afb13b297ac9ee90` |
| 18:28:03 | t-harvard-hbs-positions | https://www.hbs.edu/faculty/positions | 200 | 0 | `78862ca09672c42d` |
| 18:28:04 | t-harvard-hbs-employment | https://www.hbs.edu/employment | 200 | 0 | `1706b5bbd16f0425` |
| 18:28:06 | t-harvard-hms-cellbio | https://cellbio.hms.harvard.edu/about-us/careers | 200 | 0 | `71b48f4fefb2ac0f` |
| 18:28:08 | t-harvard-hms-dbmi | https://dbmi.hms.harvard.edu/careers | 200 | 0 | `cd60bd38308a9e9e` |
| 18:28:09 | t-harvard-hms-hcp | https://hcp.hms.harvard.edu/about/employment-opportunities | 200 | 0 | `307dcc1914fffec4` |
| 18:28:10 | t-harvard-hsph-biostatistics | https://hsph.harvard.edu/department/biostatistics/job-openings/ | 200 | 0 | `0af32de69058e205` |
| 18:28:11 | t-harvard-hsph-ghp | https://hsph.harvard.edu/department/global-health-population/faculty-academic-and-staff-open-positions/ | 200 | 0 | `c81c9ddf62f2f90e` |
| 18:28:12 | t-harvard-seas | https://seas.harvard.edu/about-us/employment-jobs | 200 | 0 | `42c7109b57c0ec0e` |
| 18:28:13 | h-harvard-seas-cs | https://seas.harvard.edu/computer-science | 200 | 0 | `21e01b92922a4898` |
| 18:28:15 | h-bu-questrom-is | https://www.bu.edu/questrom/faculty/academic-departments/information-systems/ | 200 | 0 | `9dc16fd0d0f0f480` |
| 18:28:17 | h-harvard-scrb | https://hscrb.harvard.edu/ | 200 | 0 | `e6912679958fdc04` |
| 18:28:19 | h-t-harvard-scrb | https://hscrb.harvard.edu/jobs/ | 200 | 0 | `1c99d8e6af88d68d` |
| 18:28:21 | h-northeastern-biology | https://cos.northeastern.edu/biology/ | 200 | 0 | `08f05f9bdf621c48` |
| 18:28:22 | h-harvard-hms-microbiology | https://micro.hms.harvard.edu/ | 200 | 0 | `984127275fc52fe2` |
| 18:28:24 | h-t-harvard-hms-microbiology | https://micro.hms.harvard.edu/academics/research-positions | 200 | 0 | `8982a7b4c906d885` |
| 18:28:25 | h-mit-history | https://history.mit.edu/ | 200 | 0 | `5698060863bd2c64` |
| 18:30:23 | x-hbs-academic-units | https://www.hbs.edu/faculty/academic-units | 200 | 0 | `0359e6f8d655574b` |
| 18:30:24 | x-hbs-publications | https://www.hbs.edu/faculty/publications | 200 | 0 | `48322955bd2feabc` |

## Tally

| Verdict | Lines |
|---|---|
| accepted | 33 |
| rejected | 3 (bc-computer-science, bu-questrom, harvard-eps) |
| needs_more_evidence | 0 |
| conflict | 0 |

By route type:
- 23 of the 25 `official_careers_page` / `employer` lines are accepted; the 2 rejected are bc-computer-science and harvard-eps.
- 10 of the 11 `shared_or_parent_route` / `parent` lines are accepted (the 10 HBS units); the 1 rejected is bu-questrom.

## Locator overrides

These are for `apply_reviewed_batch.py --locator-override`. They replace the proposer's locator in record evidence for the 10 HBS unit lines, so that the evidence says the card is a shared HBS block. The other 23 accepted lines keep the proposer's locator, which matches what I found.

```json
{
 "harvard-hbs-am": "Unit page body: shared HBS \"Faculty Positions\" call-to-action card (the same block appears on every HBS academic-unit page and on the HBS Faculty & Research page), link \"More on Faculty Positions\" to https://www.hbs.edu/faculty/positions (HTTP 200 on 2026-12-18, no redirect); the HBS Faculty & Research local navigation also links \"Faculty Positions\" there; page reached from https://www.hbs.edu/faculty/units/am/Pages/default.aspx by 1 redirect",
 "harvard-hbs-bgie": "Unit page body: shared HBS \"Faculty Positions\" call-to-action card (the same block appears on every HBS academic-unit page and on the HBS Faculty & Research page), link \"More on Faculty Positions\" to https://www.hbs.edu/faculty/positions (HTTP 200 on 2026-12-18, no redirect); the HBS Faculty & Research local navigation also links \"Faculty Positions\" there; page reached from https://www.hbs.edu/faculty/units/bgie/Pages/default.aspx by 1 redirect",
 "harvard-hbs-em": "Unit page body: shared HBS \"Faculty Positions\" call-to-action card (the same block appears on every HBS academic-unit page and on the HBS Faculty & Research page), link \"More on Faculty Positions\" to https://www.hbs.edu/faculty/positions (HTTP 200 on 2026-12-18, no redirect); the HBS Faculty & Research local navigation also links \"Faculty Positions\" there; page reached from https://www.hbs.edu/faculty/units/em/Pages/default.aspx by 1 redirect",
 "harvard-hbs-finance": "Unit page body: shared HBS \"Faculty Positions\" call-to-action card (the same block appears on every HBS academic-unit page and on the HBS Faculty & Research page), link \"More on Faculty Positions\" to https://www.hbs.edu/faculty/positions (HTTP 200 on 2026-12-18, no redirect); the HBS Faculty & Research local navigation also links \"Faculty Positions\" there; page reached from https://www.hbs.edu/faculty/units/finance/Pages/default.aspx by 1 redirect",
 "harvard-hbs-gm": "Unit page body: shared HBS \"Faculty Positions\" call-to-action card (the same block appears on every HBS academic-unit page and on the HBS Faculty & Research page), link \"More on Faculty Positions\" to https://www.hbs.edu/faculty/positions (HTTP 200 on 2026-12-18, no redirect); the HBS Faculty & Research local navigation also links \"Faculty Positions\" there; page reached from https://www.hbs.edu/faculty/units/gm/Pages/default.aspx by 1 redirect",
 "harvard-hbs-marketing": "Unit page body: shared HBS \"Faculty Positions\" call-to-action card (the same block appears on every HBS academic-unit page and on the HBS Faculty & Research page), link \"More on Faculty Positions\" to https://www.hbs.edu/faculty/positions (HTTP 200 on 2026-12-18, no redirect); the HBS Faculty & Research local navigation also links \"Faculty Positions\" there; page reached from https://www.hbs.edu/faculty/units/marketing/Pages/default.aspx by 1 redirect",
 "harvard-hbs-nom": "Unit page body: shared HBS \"Faculty Positions\" call-to-action card (the same block appears on every HBS academic-unit page and on the HBS Faculty & Research page), link \"More on Faculty Positions\" to https://www.hbs.edu/faculty/positions (HTTP 200 on 2026-12-18, no redirect); the HBS Faculty & Research local navigation also links \"Faculty Positions\" there; page reached from https://www.hbs.edu/faculty/units/nom/Pages/default.aspx by 1 redirect",
 "harvard-hbs-ob": "Unit page body: shared HBS \"Faculty Positions\" call-to-action card (the same block appears on every HBS academic-unit page and on the HBS Faculty & Research page), link \"More on Faculty Positions\" to https://www.hbs.edu/faculty/positions (HTTP 200 on 2026-12-18, no redirect); the HBS Faculty & Research local navigation also links \"Faculty Positions\" there; page reached from https://www.hbs.edu/faculty/units/ob/Pages/default.aspx by 1 redirect",
 "harvard-hbs-strategy": "Unit page body: shared HBS \"Faculty Positions\" call-to-action card (the same block appears on every HBS academic-unit page and on the HBS Faculty & Research page), link \"More on Faculty Positions\" to https://www.hbs.edu/faculty/positions (HTTP 200 on 2026-12-18, no redirect); the HBS Faculty & Research local navigation also links \"Faculty Positions\" there; page reached from https://www.hbs.edu/faculty/units/strategy/Pages/default.aspx by 1 redirect",
 "harvard-hbs-tom": "Unit page body: shared HBS \"Faculty Positions\" call-to-action card (the same block appears on every HBS academic-unit page and on the HBS Faculty & Research page), link \"More on Faculty Positions\" to https://www.hbs.edu/faculty/positions (HTTP 200 on 2026-12-18, no redirect); the HBS Faculty & Research local navigation also links \"Faculty Positions\" there; page reached from https://www.hbs.edu/faculty/units/tom/Pages/default.aspx by 1 redirect"
}
```

## Field corrections

These scope corrections are for accepted lines. Apply them to the route object before writing:
- **HBS.** The target page is mainly faculty positions, but it also has an "Other Positions" fellowships section and a "Research Associates" link to https://www.hbs.edu/ra.
- **GSD.** The target says GSD faculty positions "and other academic positions" are listed there.

```json
{
 "harvard-hbs": {
  "proposed_value[0].scope": "Unit's own faculty positions page: mainly faculty positions, with links to fellowships and research associate roles. Current vacancies not verified."
 },
 "harvard-gsd": {
  "proposed_value[0].scope": "Unit's own page for faculty and other academic openings; staff positions not covered. Current vacancies not verified."
 },
 "harvard-hbs-am": {
  "proposed_value[0].scope": "Parent school's faculty positions page, linked from a shared school-wide card on the unit's page: mainly faculty positions, with links to fellowships and research associate roles. Coverage of this unit not established."
 },
 "harvard-hbs-bgie": {
  "proposed_value[0].scope": "Parent school's faculty positions page, linked from a shared school-wide card on the unit's page: mainly faculty positions, with links to fellowships and research associate roles. Coverage of this unit not established."
 },
 "harvard-hbs-em": {
  "proposed_value[0].scope": "Parent school's faculty positions page, linked from a shared school-wide card on the unit's page: mainly faculty positions, with links to fellowships and research associate roles. Coverage of this unit not established."
 },
 "harvard-hbs-finance": {
  "proposed_value[0].scope": "Parent school's faculty positions page, linked from a shared school-wide card on the unit's page: mainly faculty positions, with links to fellowships and research associate roles. Coverage of this unit not established."
 },
 "harvard-hbs-gm": {
  "proposed_value[0].scope": "Parent school's faculty positions page, linked from a shared school-wide card on the unit's page: mainly faculty positions, with links to fellowships and research associate roles. Coverage of this unit not established."
 },
 "harvard-hbs-marketing": {
  "proposed_value[0].scope": "Parent school's faculty positions page, linked from a shared school-wide card on the unit's page: mainly faculty positions, with links to fellowships and research associate roles. Coverage of this unit not established."
 },
 "harvard-hbs-nom": {
  "proposed_value[0].scope": "Parent school's faculty positions page, linked from a shared school-wide card on the unit's page: mainly faculty positions, with links to fellowships and research associate roles. Coverage of this unit not established."
 },
 "harvard-hbs-ob": {
  "proposed_value[0].scope": "Parent school's faculty positions page, linked from a shared school-wide card on the unit's page: mainly faculty positions, with links to fellowships and research associate roles. Coverage of this unit not established."
 },
 "harvard-hbs-strategy": {
  "proposed_value[0].scope": "Parent school's faculty positions page, linked from a shared school-wide card on the unit's page: mainly faculty positions, with links to fellowships and research associate roles. Coverage of this unit not established."
 },
 "harvard-hbs-tom": {
  "proposed_value[0].scope": "Parent school's faculty positions page, linked from a shared school-wide card on the unit's page: mainly faculty positions, with links to fellowships and research associate roles. Coverage of this unit not established."
 }
}
```

No other field changes are needed. `ats_provider` null and `board_key` null are right on every accepted line, because no route URL or redirect shows an ATS host. `verified_on` 2026-12-18, `verification_status` verified and `geography_scope` [] match house style. The applier adds `evidence` and `review_status`.

## Sources

### New sources (`new-sources.json`)

Add 8 of the 9 entries, with these title corrections. The proposed titles leave out the parent institution (for example "Department of Chemistry: Homepage"). House style is `<display name> (<parent>): homepage` or `: unit web page`, as in `org-page-bc-biology-home` and `org-page-harvard-gse-home`.

Leave out `org-page-bu-questrom-faculty`, because its line is rejected. The applier adds a new source only when an accepted line uses it, so passing the original file is also safe, but the corrected titles should be used. The exact entries:

```json
{
 "org-page-bc-chemistry-home": {
  "title": "Department of Chemistry (Boston College): homepage",
  "url": "https://www.bc.edu/content/bc-web/schools/morrissey/departments/chemistry.html",
  "source_type": "official_organization_page",
  "checked_on": "2026-12-18",
  "reuse": "Public navigation link to a recruiting page named in the locator only; no posting content, vacancy details or other page text."
 },
 "org-page-bc-math-home": {
  "title": "Department of Mathematics (Boston College): homepage",
  "url": "https://www.bc.edu/content/bc-web/schools/morrissey/departments/math.html",
  "source_type": "official_organization_page",
  "checked_on": "2026-12-18",
  "reuse": "Public navigation link to a recruiting page named in the locator only; no posting content, vacancy details or other page text."
 },
 "org-page-bc-physics-home": {
  "title": "Department of Physics (Boston College): homepage",
  "url": "https://www.bc.edu/content/bc-web/schools/morrissey/departments/physics.html",
  "source_type": "official_organization_page",
  "checked_on": "2026-12-18",
  "reuse": "Public navigation link to a recruiting page named in the locator only; no posting content, vacancy details or other page text."
 },
 "org-page-bu-cds-join-us": {
  "title": "Faculty of Computing & Data Sciences (Boston University): Join Us page",
  "url": "https://www.bu.edu/cds-faculty/culture-community/join-us/",
  "source_type": "official_organization_page",
  "checked_on": "2026-12-18",
  "reuse": "Public navigation link to a recruiting page named in the locator only; no posting content, vacancy details or other page text."
 },
 "org-page-harvard-gsd-home": {
  "title": "Harvard Graduate School of Design (Harvard University): unit web page",
  "url": "https://www.gsd.harvard.edu/",
  "source_type": "official_organization_page",
  "checked_on": "2026-12-18",
  "reuse": "Public navigation link to a recruiting page named in the locator only; no posting content, vacancy details or other page text."
 },
 "org-page-harvard-hbs-faculty-research": {
  "title": "Harvard Business School (Harvard University): Faculty & Research page",
  "url": "https://www.hbs.edu/faculty",
  "source_type": "official_organization_page",
  "checked_on": "2026-12-18",
  "reuse": "Public navigation link to a recruiting page named in the locator only; no posting content, vacancy details or other page text."
 },
 "org-page-harvard-hms-cellbio-home": {
  "title": "Department of Cell Biology (Harvard HMS) (Harvard University): unit web page",
  "url": "https://cellbio.hms.harvard.edu/",
  "source_type": "official_organization_page",
  "checked_on": "2026-12-18",
  "reuse": "Public navigation link to a recruiting page named in the locator only; no posting content, vacancy details or other page text."
 },
 "org-page-harvard-seas-home": {
  "title": "Harvard John A. Paulson School of Engineering and Applied Sciences (Harvard University): unit web page",
  "url": "https://seas.harvard.edu/",
  "source_type": "official_organization_page",
  "checked_on": "2026-12-18",
  "reuse": "Public navigation link to a recruiting page named in the locator only; no posting content, vacancy details or other page text."
 }
}
```

- **`org-page-harvard-hms-cellbio-home`.** Its URL https://cellbio.hms.harvard.edu/ is not registered in dataset/sources.json under any ID, after normalising scheme, `www` and trailing slash. Batch 95's pending `org-page-harvard-hms-cellbio-location` has the same URL. Batch 95's only line using it (`harvard-hms-cellbio`) is `needs_more_evidence`, so batch 95 will not add it. Add this batch's ID. If the batch 95 line is ever accepted, it must reuse `org-page-harvard-hms-cellbio-home` with a widened reuse line, not add a second entry for the URL.

### Reused sources (`reused-sources.json`)

- **25 sources: widen as proposed.** These are the exact "Widened reuse" texts in notes.md, all checked against dataset/sources.json at HEAD:
  - `org-page-bc-biology-home`, `org-home-bc-carroll`, `org-home-bc-eesc`, `org-home-bc-engineering`
  - `org-page-bc-psychology-neuroscience-home`, `org-page-bc-sociology-home`, `org-page-brandeis-mathematics-undergraduate`
  - `org-page-bu-sargent-home`, `org-home-bu-ssw`, `org-page-dana-farber-cancer-immunology-virology-home`, `org-page-harvard-gse-home`
  - the 10 `org-page-harvard-hbs-*-unit-page` entries
  - `org-page-harvard-hms-dbmi-home`, `org-page-harvard-hms-hcp-home`, `org-page-harvard-hsph-biostatistics-home`, `org-page-harvard-hsph-ghp-home`
- **2 sources: do not widen**, because their lines are rejected. Keep the current reuse lines:
  - `org-page-bc-computer-science-home`: "Name, link and a short paraphrased self-description (homepage paragraph named in the locator) only; no other page text."
  - `org-page-harvard-eps-home`: "Name, link, and the unit's city and state only; no street address, room, other page text or contact details."
- **Pending-batch overlap.** `org-home-bc-carroll` is reused by batch 95, which held its line and left the entry unwidened. If another pending batch widens any of these entries first, merge the clauses.

## Decisions on the points raised

1. **HBS unit cards (10 lines): accepted as `shared_or_parent_route` / `parent`.**
   - The card is a shared HBS block, not unit-written content. It is the same CMS `ctaBanner` entry (`2o4eM8o0afM5VnDZAmc9uF`) with the same text about HBS seeking candidates in all fields, on all 10 unit pages and on https://www.hbs.edu/faculty. The academic-units index carries the same card text.
   - It is section body content, not site-wide chrome. It sits in `<main>` of each unit page, and it does not appear on the HBS homepage or https://www.hbs.edu/faculty/publications.
   - So the unit page itself, in its body, points readers to the HBS faculty positions page. That supports a parent route whose scope says coverage of the unit is not established.
   - The locator override discloses the shared block.
   - This differs from the 27 held lines, whose links sit only in school-wide header, shortcut or menu chrome shown on every page of the school site.
2. **BU Questrom `board_key`: moot, because the line is rejected.**
   - The ePostings URL `bu.silkroad.com/epostings/index.cfm?...company_id=15509` loads a BU Human Resources-branded SilkRoad shell whose all-positions view is empty.
   - BU's HR careers page and the existing `boston-university` routes use jobs.silkroad.com/BU/External and /BU/Faculty. The Questrom button therefore looks stale.
   - Had the line been accepted, `board_key` should stay null. House style keys only jobs.silkroad.com path boards, and a query-string `company_id` should not be turned into an invented key.
3. **Pages two clicks from the homepage: acceptable in all three cases.** Each linking page is on the unit's own site and is linked from the unit homepage's own primary or local navigation:
   - **HBS.** The homepage local navigation links "Faculty & Research" to https://www.hbs.edu/faculty, which has "Faculty Positions" in its local navigation and body.
   - **Questrom.** The homepage main navigation links "Faculty" to https://www.bu.edu/questrom/faculty/. That line is rejected, but for its target, not for the two-click path.
   - **BU CDS.** The homepage primary navigation links "Join Us" under "People" to the Join Us page, whose banner button is "Faculty Positions".

   Citing the second page as the source, with the homepage path in the locator, is the right form.
4. **GSD: the header faculty-only link is the right choice.**
   - The GSD header has "Open Faculty Positions" in the secondary menu and "View Open Faculty Positions" as a button in the People panel.
   - "Careers" to https://www.gsd.harvard.edu/about/careers-at-the-gsd/ appears only in the GSD footer (desktop and mobile footer menus). That page is broader, covering faculty and staff.
   - The GSD is the unit, so its footer is its own footer, not Harvard's. Still, this batch's rule excluded footer-only links, and the header route is valid on its own terms.
   - The scope correction above makes the coverage honest (faculty and other academic positions).
   - The broader page is a good lead for a second GSD route if a later batch allows a unit's own footer.
5. **The 27 units held for parent-school navigation: keep them held in this batch.** No line was proposed for them, and the group is not uniform. Leads for a separate batch, if the maintainer adopts a rule that school-wide navigation is enough for a sub-unit parent route:
   - **Viable (if the rule is adopted):**
     - **7 SEAS departments.** The SEAS "Employment & Jobs" page was confirmed HTTP 200 today; it is a SEAS-wide positions page.
     - **bc-carroll-bls and bc-carroll-mo.** These are the strongest leads. The Carroll "Faculty Openings" page is organised in sections named for each Carroll department, including Business Law & Society and Management and Organization, so the parent page visibly covers these units.
     - **northeastern-policyschool** (CSSH faculty positions page) and **tufts-dental-bcts** (Tufts Dental careers page). I did not re-fetch either target.
   - **Not viable:**
     - **5 Questrom departments.** Their only lead is the same stale ePostings board.
     - **6 BU SPH departments.** The proposer found the SPH "For Faculty & Staff" page is about posting student jobs; I did not re-fetch it.
     - **5 Tufts medical departments.** Their lead depends on jobs.tufts.edu, which was unreachable in earlier reviews.
6. **Rejections on page content (bc-computer-science, harvard-eps).**
   - Both links are in the units' own navigation and both targets answer. The content, as checked, is student employment (BC CS) or fellowship programmes plus undergraduate employment (EPS). The brief excludes both.
   - These are rejections of the route as proposed today. Either could be re-proposed if the page later carries faculty or staff postings.
7. **Proposer's fetch-etiquette note.** The proposer's script sent four more requests to the Northeastern Workday host after its first 429. I sent nothing to that host. Future proposer scripts should stop a host's queue on the first 429 or 403.
8. **bu-sph existing route (proposer's point 12).** Not checked in this review; it is outside the batch.

## Held spot-checks (6 of 112, chosen across reasons)

| Held line | Proposer's reason (short) | Reviewer read (2026-12-18) | Hold justified? |
|---|---|---|---|
| harvard-seas-cs | parent-school navigation | The page's only recruiting link is "Employment & Jobs" in the SEAS off-canvas Shortcuts menu (`aside#left-off-canvas-menu > nav#block-shortcuts`), shared by all SEAS pages. "Careers" in the body goes to the undergraduate programme's careers page, which is for students. | Yes |
| bu-questrom-is | parent-school navigation | There is no department-level recruiting link. "Recruiters", "RECRUIT", "Post Jobs & Internships" and "Recruit on Campus" are Questrom-wide links for employers hiring students. The Questrom Faculty page's board is stale (see bu-questrom). | Yes |
| harvard-scrb | footer only | "Career Opportunities" to https://hscrb.harvard.edu/jobs/ is in the footer, and also in the site's flyout menu (`aside.bc-c-flyout-wrapper > nav[aria-label=Site Navigation]`, secondary main menu), which is HSCRB's own navigation. The target (HTTP 200, title "Career Opportunities \| HSCRB") is the unit's own page with sections for faculty and academic appointments, research assistants and administrative or lab staff. | No, over-cautious. Lead: `official_careers_page` / `employer` citing the flyout navigation link. Other "footer only" holds (for example harvard-radcliffe, mit-sloan, northeastern-bouve) may also have hamburger or flyout menus and are worth rechecking. |
| northeastern-biology | 429 on target | The body CTA button "view openings" (inside main) links https://northeastern.wd1.myworkdayjobs.com/careers?q=biology. I did not contact Workday. It is also a keyword-search URL, which elsewhere in this batch was treated as unsuitable. | Yes |
| harvard-hms-microbiology | student-facing | Main navigation "Research Positions" (under Academics) goes to a page whose only content points graduate students to the HMS Program in Graduate Education career navigator job postings. | Yes |
| mit-history | no recruiting link | There is no jobs or careers link in the navigation or body. The only match, "Affiliated Lecturers" under People, is a people-directory category. | Yes |

Result: 5 justified, 1 over-cautious (harvard-scrb).

## Rights and privacy

- All pages are third-party sites with no stated open licence. Copies were kept only in my session scratch folder; only sha256 prefixes are recorded here.
- The reuse basis ("public navigation link to a recruiting page named in the locator only") fits what is taken.
- No contact details, job titles, counts or other vacancy details are recorded in the verdicts or these notes.
