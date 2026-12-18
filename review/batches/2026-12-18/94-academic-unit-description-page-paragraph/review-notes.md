# Review notes: batch 94, academic-unit `description` from one paragraph on the unit's own page

Independent review, 2026-12-18.

- **HEAD:** `a459deb` (branch dataset/2026-12-18-reviewed-batches-2). **Proposal base:** `906f903`.
- The commits since the base (`97d02ac`, `a459deb`) change no academic-unit record.
- Model agreement is not validation. Every verdict comes from my own fetch and reading of the page. I did not open the proposer's scratch folder.

## Tally

- **Accepted: 59.**
- **Rejected: 2,** each with an exact reworded sentence (below): bc-computer-science and harvard-seas-applied-math.
- **Needs more evidence: 0. Conflict: 0.**
- **Locator overrides: 5,** given below. Each is already written as `checked_locator` in verdicts.jsonl.
  - Two are required: harvard-hms-genetics and harvard-hms-sysbio.
  - Three are clarity fixes: bu-anatneuro, bu-questrom-is and northeastern-pharm-sci.
- **Reuse lines:** all 21 widened lines are replaced with explicit ones (below). The 40 new sources are right as proposed.

## Method

1. **Fetch.** I fetched all 61 cited URLs once with curl between 17:56:07 and 17:57:48 UTC on 2026-12-18.
   - Each fetch used a generic desktop Chrome User-Agent and only Accept and Accept-Language headers, with about 1.3 s between requests.
   - All 61 returned HTTP 200 with no redirect and no challenge page.
   - I used no browser and did not fetch sec.gov. I did not retry any host that returned 403 in batch 89c.
2. **Redirects.** I fetched the record `website_url` wherever it differs from the cited URL:
   - The nine HBS `/faculty/units/<x>/Pages/default.aspx` URLs each redirect in one hop to the cited `/faculty/academic-units/<name>` page.
   - northeastern-pharm-sci `.../pharmaceutical-sciences/` redirects in one hop to `.../pharmaceutical-and-biomedical-sciences/`.
   - northeastern-biology and northeastern-psychology redirect by adding a trailing slash.
3. **Parsing.** I parsed each page with `python3 -I` in my own scratch folder.
   - I removed script, style, noscript, nav, header, footer and template elements.
   - I counted non-empty `p` elements, skipping any inside h1–h3, and took the nearest preceding h1–h3 as the heading.
   - I found each paragraph by its anchor, then checked its overall position and its position under the heading.
   - Where two paragraphs share an anchor (bu-anatneuro, bu-questrom-is), I read every candidate and settled it by position.
   - The proposer's positions and headings matched mine for all 61. The only exceptions are the two HMS headings discussed below.
4. **Copying check.** For every value I computed the longest shared word run against all visible page text plus meta content.
   - Text was lower-cased, hyphens and slashes were split, and "&" was read as "and".
   - Every run over 4 words is a proper name or the unit's own name:
     - mit-dusp (7, the department's name)
     - bu-sph-biostatistics (6, "Boston University School of Public Health")
     - harvard-seas-cs (6, "at the" + "Harvard School of Engineering")
     - northeastern-chemistry (5, the unit name + "department")
     - northeastern-pt (5, the unit name)
     - tufts-vet-cp (5, "Cummings School of Veterinary Medicine")
     - umass-boston-computer-science (5, "College of Science and Mathematics")
   - Every other run is 4 words or fewer. Each line's longest run is in its verdict reason.
5. **Record state at HEAD.** All 61 records have `description.value` null, no evidence, and `value_status.description` `not_researched`.
   - The display_name, website_url and host_organization_id of each record fit its page.
   - No parent is named unless the cited paragraph names it, except harvard-seas-applied-math (rejected).
6. **Sources.**
   - None of the 40 new IDs or URLs is registered (after normalising scheme, www and the trailing slash).
   - Each new URL is cited once and equals its proposal URL exactly.
   - All 21 reused IDs are registered with the same URL and the city-and-state-only reuse line the notes quote.
   - `scripts/check_proposals.py` reports "61 candidate lines pass format checks".
7. **Content rules.**
   - Every value is one sentence starting "A" or "An".
   - No value has a digit, a person's name, a ranking or promotion. The words "leading", "top" and "world" appear only as "leading and managing", "top managers" and "worldwide".
   - No batch file has an email, phone number or street address. harvard-hsph-molecular-metabolism's page has a street-address paragraph; it is not used or quoted anywhere.

## Locator overrides (one JSON object; already the `checked_locator` in verdicts.jsonl)

```json
{"harvard-hms-genetics": "Homepage, opening paragraph of body text (the department's introductory paragraph, before the heading \"Recent Research\"; the \"Support Our Research\" heading just before it in the source is a sidebar donation block), beginning \"The Department of Genetics\"",
 "harvard-hms-sysbio": "Homepage, opening paragraph of body text (its own text block below the page title \"Welcome to the Department of Systems Biology\", separate from the \"Protect our Research\" donation block), beginning \"The Department of Systems\"",
 "northeastern-pharm-sci": "Homepage, opening paragraph of body text (the first paragraph of the main content, under the page's opening banner heading), beginning \"The Department of Pharmaceutical\"",
 "bu-questrom-is": "Homepage, second paragraph of body text (the first under the heading \"Mission Statement\"), beginning \"Our mission is to produce\"",
 "bu-anatneuro": "Homepage, second paragraph of body text (the second under the heading \"Home\"), beginning \"Anatomy & Neurobiology is\""}
```

- **harvard-hms-genetics (required).** "Support Our Research" is an h2 in a sidebar table. The intro paragraph follows it in source order, but a reviewer looking under that heading finds a donation block.
- **harvard-hms-sysbio (required).** The paragraph's nearest heading is an empty h2 in its own Squarespace block. "Protect our Research" is a separate block: grid area 2/2/9/11 on desktop, against 17/10/30/25 for the paragraph.
- **northeastern-pharm-sci (clarity).** The proposed locator quotes the banner heading "Ranked #1 for NIH research funding …". The override keeps the position and drops the ranking claim from public evidence.
- **bu-questrom-is (clarity).** Paragraphs 1 and 2 both begin "Our mission is". The value uses paragraph 2, the only one that says "information and technology", so the override lengthens the anchor.
- **bu-anatneuro (clarity).** Paragraphs 1 and 3 are the bare title "Anatomy & Neurobiology", and paragraph 4 duplicates paragraph 2. The override lengthens the anchor.

## Reuse lines for the 21 reused sources (replace the proposed widened lines)

**The proposed widened lines are not used.** They say "(homepage paragraph named in the locator)". Each of these sources is already cited, with a different locator, for `headquarters_area` (for example, brandeis-chemistry's footer contact block). That makes "the locator" ambiguous, so each line below names the paragraph. Every existing exclusion is kept.

| Source ID | Exact `reuse` |
|---|---|
| org-page-brandeis-chemistry-home | Name, link, the unit's city and state, and a short paraphrased self-description (homepage, second body paragraph, under "A tradition of innovation and excellence", beginning "As a chemistry") only; no street address, room, other page text or contact details. |
| org-page-bu-anatneuro-home | Name, link, the unit's city and state, and a short paraphrased self-description (homepage, second body paragraph, under "Home", beginning "Anatomy & Neurobiology is") only; no street address, room, other page text or contact details. |
| org-page-dana-farber-cancer-immunology-virology-home | Name, link, the unit's city and state, and a short paraphrased self-description (homepage, opening paragraph under "Department of Cancer Immunology and Virology") only; no street address, room, other page text or contact details. |
| org-page-harvard-hms-genetics-home | Name, link, the unit's city and state, and a short paraphrased self-description (homepage, the department's introductory paragraph, beginning "The Department of Genetics") only; no street address, room, other page text or contact details. |
| org-page-harvard-hbs-am-unit-page | Name, link, the unit's city and state, and a short paraphrased self-description (unit page, opening paragraph under "Overview") only; no street address, room, other page text or contact details. |
| org-page-harvard-hbs-bgie-unit-page | Name, link, the unit's city and state, and a short paraphrased self-description (unit page, opening paragraph under "Overview") only; no street address, room, other page text or contact details. |
| org-page-harvard-hbs-em-unit-page | Name, link, the unit's city and state, and a short paraphrased self-description (unit page, opening paragraph under "Overview") only; no street address, room, other page text or contact details. |
| org-page-harvard-hbs-gm-unit-page | Name, link, the unit's city and state, and a short paraphrased self-description (unit page, opening paragraph under "Overview") only; no street address, room, other page text or contact details. |
| org-page-harvard-hbs-marketing-unit-page | Name, link, the unit's city and state, and a short paraphrased self-description (unit page, second paragraph under "About the Unit") only; no street address, room, other page text or contact details. |
| org-page-harvard-hbs-nom-unit-page | Name, link, the unit's city and state, and a short paraphrased self-description (unit page, opening paragraph under "Overview") only; no street address, room, other page text or contact details. |
| org-page-harvard-hbs-ob-unit-page | Name, link, the unit's city and state, and a short paraphrased self-description (unit page, opening paragraph under "Overview") only; no street address, room, other page text or contact details. |
| org-page-harvard-hbs-strategy-unit-page | Name, link, the unit's city and state, and a short paraphrased self-description (unit page, opening paragraph under "Overview") only; no street address, room, other page text or contact details. |
| org-page-harvard-hbs-tom-unit-page | Name, link, the unit's city and state, and a short paraphrased self-description (unit page, opening paragraph under "Overview") only; no street address, room, other page text or contact details. |
| org-page-mit-sap-home | Name, link, the unit's city and state, and a short paraphrased self-description (homepage, opening paragraph under "MIT School of Architecture and Planning") only; no street address, room, other page text or contact details. |
| org-page-northeastern-biology-home | Name, link, the unit's city and state, and a short paraphrased self-description (homepage, opening paragraph under "Biology") only; no street address, room, other page text or contact details. |
| org-page-northeastern-chemistry-home | Name, link, the unit's city and state, and a short paraphrased self-description (homepage, second body paragraph, under "Research in Chemistry and Chemical Biology") only; no street address, room, other page text or contact details. |
| org-page-northeastern-physics-home | Name, link, the unit's city and state, and a short paraphrased self-description (homepage, second body paragraph, under "Research Opportunities") only; no street address, room, other page text or contact details. |
| org-page-northeastern-psychology-home | Name, link, the unit's city and state, and a short paraphrased self-description (homepage, second body paragraph, under "Research in Psychology") only; no street address, room, other page text or contact details. |
| org-page-northeastern-pt-home | Name, link, the unit's city and state, and a short paraphrased self-description (homepage, opening body paragraph, beginning "The main focus") only; no street address, room, other page text or contact details. |
| org-page-tufts-gsbs-home | Name, link, the unit's city and state, and a short paraphrased self-description (homepage, opening body paragraph, the PhD-programs card beginning "GSBS is home") only; no street address, room, other page text or contact details. |
| org-page-umass-boston-computer-science-home | Name, link, the unit's city and state, and a short paraphrased self-description (homepage, opening paragraph under "Welcome to the Department of Computer Science") only; no street address, room, other page text or contact details. |

The 40 new sources are right as proposed: "Name, link and a short paraphrased self-description (homepage paragraph named in the locator) only; no other page text."
- Each is cited once, so the locator is unambiguous.
- The same wording was accepted in 87i.

One optional fix: several new titles don't name the host, so two different units both get "Department of Biology: homepage" (bc-biology, umass-boston-biology). Adding the host in parentheses, as the reused sources do, would make them unique. It isn't required.

## Rejected lines: reworded sentences

- **bc-computer-science.** The paragraph lists its specialties as faculty "research and broader scholarship", not as areas of education. The proposed "offering education and research in areas such as …" attaches the list to both. Reworded (longest run 4, "boston college computer science"):
  > A Boston College computer science department that educates students and whose faculty research areas such as natural language processing, programming languages, data visualization, data mining and computing ethics.
- **harvard-seas-applied-math.** "At Harvard SEAS" is not in the cited paragraph 2. Harvard appears only in paragraph 1, and SEAS only in the page title. Reworded (longest run 3, "faculty and students"):
  > An applied mathematics unit whose faculty and students use mathematics to model, predict and control phenomena, studying how models relate to observations.

## Decisions on the proposer's flagged points

- **"Division" (bu-mse, bu-se): accepted.** The pages call each unit a division: "an interdisciplinary academic division" and "The Division of Systems Engineering". The record display names say "Division …" too.
  - The schema's `unit_kind` enum includes `division`, so under the owner's 2026-12-18 rule both records' `unit_kind` (`department`) should probably become `division`.
  - That is a separate field change. It belongs in its own batch or schema-review item, not in this description batch.
- **"Unit" (HBS): accepted.** "Unit" is HBS's own designation, and the record names say "… Unit (Harvard HBS)". The enum has no "unit", so `department` stays.
- **"Unit" (Harvard SEAS): accepted as a neutral word.**
  - SEAS's own designation is "area": each page lists an "Area Chair". The enum cannot express "area" (only `other`), and an "applied mathematics area" would read as a subject area.
  - "Unit" therefore claims no designation and doesn't contradict `department`.
  - ESE's value uses the paragraph's own word, "program".
  - Whether the seven SEAS records should keep `unit_kind` `department` (or become `other`) is a separate identity question for review.
- **harvard-seas-applied-math, parent from the page title: rejected,** with the reworded sentence above.
- **harvard-hms-genetics and harvard-hms-sysbio, donation-block headings: accepted, with the required locator overrides.** In both, the paragraph is the department's own introduction.
- **Narrow values (bu-physics, harvard-hbs-gm, umass-boston-engineering, tufts-gsbs): accepted.** Each is true, is about the unit as a whole and claims no exclusivity.
  - **tufts-gsbs** comes from the PhD-programs card. Its sentence is still about the school ("GSBS is home to …"). The MD/PhD and MS cards are left out, not contradicted.
  - **umass-boston-engineering:** paragraph 1 is a generic unit line ("applies mathematical and scientific principles …") and gives no better description.
- **Paragraphs addressed to students: both accepted.**
  - **brandeis-chemistry:** the value rests on the department-wide clause about the span of faculty research. "Advanced laboratory courses for majors" is something the unit offers. Paragraph 1 is promotional ("world-class").
  - **bc-psychology-neuroscience:** the paragraph is written in the third person, not as a welcome or admissions text. It covers both of the department's degree offerings, so it describes the unit, not one program.

## Held lines: spot-check of 6 (record website_url fetched 18:03 UTC, all HTTP 200, no redirect)

| Record | Finding | Hold |
|---|---|---|
| umass-boston-biochemistry | The page is "Welcome to the Biochemistry Program", offered by the Departments of Biology and Chemistry: a BS and a certificate. The record is "Department of Biochemistry", `department`. This is an identity conflict. umass-boston-biology's accepted value (Biology and Biochemistry majors) agrees with it. | Correct; keep in review |
| harvard-hms-neurobiology | The only `p` is a LinkedIn follow prompt. A self-description does exist, but in an h3 that also carries a founding year. The held reason's "no self-description" is slightly inaccurate; a later pass might use that heading, without the year, if the rules allow. | Correct for this method |
| tufts-sociology | Announcements about named people, plus link prompts. | Correct |
| brandeis-biochemistry | The website_url is the BS in Biochemistry page, which covers degree requirements only. | Correct |
| bu-sph-hlpm | A policy lab, an MPH certificate and a school-wide center; nothing about the department itself. | Correct |
| mit-economics | One-line program cards and a slogan heading. | Correct |

The four 403-host holds (harvard-math, mit-be, mit-linguistics, mit-physics) were not refetched.

## Not checked or changed

- **Held lines:** I spot-checked only 6 of the 61.
- **Read only:** I changed no records, sources, scripts or git state. In this folder I wrote only `verdicts.jsonl` and this file.
- **Scratch folder:** `<scratch>/reviewer-94/`.
  - `pages/` holds the 61 fetched pages, with fetch times, status and sha256 in `meta.tsv`.
  - `held/` holds the 6 spot-checked pages.
  - `longest.txt` holds the run results.
  - `overrides.json` holds the locator overrides.
