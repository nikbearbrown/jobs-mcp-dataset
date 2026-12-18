# Role-level sources: scoping (2026-12-18)

Read-only research. No dataset file was changed. Sample: 30 of the 1,162 `role` display names, taken at even steps through the alphabetical list. Sample list and ESCO script output are in the session scratchpad, not in the repo.

## Executive summary

- No official, reusable source gives tasks, tools or requirements for a job title as such. Every source found describes an occupation, a position series or a certification.
- ESCO is the only candidate that is both open and matches titles. 7 of 30 sample titles (23%) hit an ESCO English label exactly (2 preferred labels, 5 alternative labels). But an ESCO occupation is an occupation in this dataset's sense. Its description and skills belong to the occupation, not to our title.
- ESCO is therefore safe for two things only: an external ID (needs a schema change) and alias evidence. It is not safe for `description`, `example_tasks` or `capability_requirements`.
- OPM series are occupation-level too. 0 of 30 sample titles equal a series name. Series text names official position titles only inside each standard, which was not machine-readable in this pass.
- Microsoft Learn and AWS describe real role-based credentials, but their terms forbid reuse without consent. 0 of 30 sample titles match. Not usable.
- Recommended pilot: add an `esco` external-ID scheme and fill `external_ids` only, for roles with an exact ESCO label match. No prose fields. About 23% of roles (roughly 270, extrapolated from a sample of 30; the real count needs a full run).

## 1. ESCO

- URLs: API `https://ec.europa.eu/esco/api/search?text=<title>&type=occupation&language=en`; detail `https://ec.europa.eu/esco/api/resource/occupation?uri=<uri>&language=en`. Both returned JSON with a plain browser User-Agent, no login, no bot check.
- Reuse terms: the ESCO download page (`https://esco.ec.europa.eu/en/use-esco/download`) says the dataset can be downloaded "free of charge". The only explicit licence text I found is on the Commission legal notice (`https://commission.europa.eu/legal-notice_en`): EU-owned content is under "CC BY 4.0", with credit and change notes. I did not find an ESCO-specific licence page (two guessed URLs gave 404). The owner should confirm ESCO's own statement before bulk import. A bulk download is the better route than the API for a full run.
- What it names: occupations, each with a preferred label, alternative labels, a description, an ISCO-based code (accountant = 2411.1), a URI, and linked essential and optional skills (26 and 31 for accountant).
- Role or occupation? Occupation. The alternative labels act as synonyms. "Instrument specialist" is an alternative label of "metrology technician". "Real estate agent" is an alternative label of "letting agent". Those are title-to-occupation links, the same level as our `role_of` link to O*NET.
- Sample match (exact, normalised, English, top 10 hits): 7/30.
  - Preferred label: Asbestos Abatement Worker, Hospital Pharmacist.
  - Alternative label: Curriculum Coordinator, Instrument Specialist, Material Damage Appraiser, Real Estate Agent, Sound Engineer.
  - Misses include Family Physician, MRI Tech, Project Geologist, District Court Judge. Using only the top 10 hits may hide a few more matches.
- Fields it could support:
  - `external_ids`: yes (URI and code).
  - `aliases`: partly, as evidence that a title is a synonym. Not as our role's own aliases.
  - `description`, `example_tasks`, `tools`, `qualification_requirements`: only as occupation facts. They would break the 2026-12-18 rule if put on a role.
- Schema change: add `esco` to the external-ID scheme enum (now sec_cik, wikidata, ipeds, onet_soc, soc, other, work_lexicon). A second change is optional: a way to say "matched by alternative label", so a reviewer can tell exact from synonym.
- Risk of blurring: high. ESCO's description reads like a role description but covers a whole occupation. The skill links are the same. Copying them is the same mistake as copying O*NET tasks.

## 2. U.S. OPM classification standards and the Handbook of Occupational Groups and Families

- URLs: `https://www.opm.gov/policy-data-oversight/classification-qualifications/classifying-general-schedule-positions/` and the Handbook PDF `.../occupationalhandbook.pdf` (200, 1.3 MB; I read it as text).
- Reuse terms: OPM's overview page says its standards "establish official position titles". Reuse terms are not stated on the pages I read (the website-policies URL I tried was a 404). U.S. government works are normally public domain under 17 U.S.C. 105. I did not check that statute page, so the owner should confirm. Treat as likely reusable, not yet verified.
- What it names: 396 occupational series, such as "0510 – Accounting Series", with a short scope statement. The Handbook text itself gives series scope bullets, not titles. Official position titles ("Accountant") live in each series' standard, which is a separate PDF per series. The guessed URL for the 0510 standard was a 404, so I did not read one.
- Role or occupation? Occupation-level (a series), with titling rules per series. Closer to a role than ESCO, because it names titles. But it is for federal positions only.
- Sample match: 0/30 sample titles equal a series name. Title-level matches would need all standards parsed.
- Fields it could support: `aliases` or `external_ids` (series code, scheme `other` today) and a scope description. Qualification text sits in separate OPM qualification standards. These were not read.
- Risk of blurring: high for series scope text. Lower for a title list, if each title is read from the standard that names it.

## 3. Vendor role-based certifications

- Microsoft Learn catalog: `https://learn.microsoft.com/api/catalog/?type=certifications` (153 certifications, 25 generic role tags such as administrator, developer, data-analyst). Terms of use: `https://learn.microsoft.com/en-us/legal/termsofuse`. They say you may not copy, reproduce or create derivative works "without prior written consent". Not reusable.
- AWS: terms at `https://aws.amazon.com/terms/` state that site content is AWS property and protected by copyright. Not reusable.
- What they name: product-bound roles ("Azure Administrator Associate"). Each certification page has a candidate profile with responsibilities and tools. These are real role-level facts.
- Sample match: 0/30 for both. Titles are product-bound and none of the 30 match.
- Fields it could support: tasks, tools, requirements, if licensed. Only for a few hundred tech roles.
- Risk: the text is role-level, which is good. The risk is licence, not blurring. Linking to the vendor page (no copy) is fine as a pointer in `external_ids` scheme `other`.

## 4. Other official sources

Not measured on the sample unless stated.

- Statistics Canada licence, `https://www.statcan.gc.ca/en/reference/licence`: grants a "royalty-free, non-exclusive licence" to use, reproduce, publish and sell. This is the open licence behind Canada's NOC (NOC pages themselves were not read; the guessed NOC URL gave 404). NOC lists example job titles under each unit group. That gives title-to-occupation links only, so it is alias evidence, not role facts. Lead, unmeasured.
- UK ONS SOC 2020 (`https://www.ons.gov.uk/methodology/classificationsandstandards/standardoccupationalclassificationsoc/soc2020`): has a Volume 2 coding index of job titles. Page is reachable. I did not check its licence text or download it. Same level as NOC: title to occupation.
- U.S. Apprenticeship.gov Occupation Finder (`https://www.apprenticeship.gov/apprenticeship-occupations`): reachable. It lists apprenticeable occupations, which are real trade titles with work-process schedules. Not checked in depth. A possible later source for trade roles only.

## Recommended first pilot (for owner approval)

- Field: `external_ids` only. Add scheme `esco` (value = ESCO occupation URI).
- Source: ESCO, English labels, exact normalised match only. Prefer the bulk CSV download over the API.
- Size: start with the 30-title sample set plus 70 more, 100 roles total. Expect about 23 matches. Each accepted record cites the ESCO URI and the matching label.
- Keep out: ESCO description, skills and tasks. Record "matched by alternative label" in the evidence note, and send those to review before acceptance.
- Before the pilot: confirm the ESCO-specific licence statement, and approve the schema enum change.
- Not recommended yet: any prose field. No reusable source found names the role itself. Tasks, tools and requirements for roles should wait for evidence that names the role, such as a licensed job-posting corpus or an employer's own role page.
