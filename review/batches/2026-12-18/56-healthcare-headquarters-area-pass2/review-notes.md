# Review notes: batch 56, healthcare headquarters_area (pass 2)

**Result: both lines accepted.**

| record_id | Proposed value | Verdict |
|---|---|---|
| joslin-diabetes-center | Boston, Massachusetts, US | accepted |
| mass-general-brigham | Somerville, Massachusetts, US | accepted (ROR says Boston; recorded in `ambiguity`) |

Reviewed 2026-12-18 by an independent reviewer who did not write the proposals. I wrote only `verdicts.jsonl` and this note. I changed no record, source, receipt, script, git state or branch. I did not open the proposer's scratchpad folders or any other reviewer's folder. I filled no forms, clicked no cookie banners and met no CAPTCHA.

## How I fetched the pages

I used `curl` with a generic desktop-browser User-Agent and no email address. The saved copies are in `<scratch>/reviewer-44/b56/pages/`. I extracted the text with my own parser, `<scratch>/reviewer-44/scripts/pagetext.py`, run with `python3 -I`.

| URL | HTTP | Final URL | Title | sha256 of the HTML I saved |
|---|---|---|---|---|
| https://joslin.org/patients-visitors/location-directions | 200 | same | Location & Directions \| Joslin Diabetes Center | a91695b4…ec5ab |
| https://www.massgeneralbrigham.org/en/about/contact-us | 200 | same | Contact Us \| Mass General Brigham | 9b2cd3ce…f4d1 |

I also fetched these supporting pages, read-only:
- https://www.joslin.org/ returns 301 to https://joslin.org/.
- https://joslin.org/about/joslin-move
- The public ROR API records for 0280a3n32 and 04py2rh25.

## Checks

1. **Quoted text on the page.** All quoted strings appear verbatim in the extracted page text:
   - **Joslin.** Both sentences: "Joslin Diabetes Center is located at the Carl J. Shapiro Clinical Center within Beth Israel Deaconess Medical Center" and "We are located in Boston’s Longwood Medical and Academic Area" (with a curly apostrophe).
   - **MGB.** The FAQ question "What is the Mass General Brigham main corporate office address and phone number?", the answer heading "Mass General Brigham Corporate Headquarters:", and an address line ending "Somerville, MA 02145". The MGB page is server-rendered, so curl sees the same text a browser shows.
2. **Page belongs to the organization.**
   - The Joslin page is on joslin.org. The record's `website_url` https://www.joslin.org/ 301-redirects to https://joslin.org/.
   - The MGB page is on www.massgeneralbrigham.org, the record's own `website_url` domain.
3. **Fair `headquarters_area`.**
   - **Joslin.** It is a specialty center whose site names no separate corporate office, so the main-campus city applies.
     - The location page puts it in Boston's Longwood Medical Area.
     - Joslin's own "on the move" page says three things: the clinics moved into BIDMC's Shapiro building, the research labs moved to the Center for Life Science on Blackfan Street, and "the Joslin administrators will also move to locations close to the clinics". All of these are in Boston.
     - ROR 0280a3n32 gives Boston, Massachusetts, US.
     - Boston is right.
   - **MGB.** It is a health system, so the convention is its stated corporate headquarters. The organization's own contact page names "Corporate Headquarters" in Somerville, MA.
     - ROR 04py2rh25 (API record last modified 2026-09-22) gives Boston. ROR's place is a coarse assignment that matches the flagship hospitals.
     - The organization's explicit statement is the stronger evidence, and the line's `ambiguity` records the disagreement. Somerville is right; Boston would be wrong under the convention.
4. **Still empty at HEAD.** At 871f073 both records have `headquarters_area.value` = {city: null, region: null, country_code: null}, `evidence: []` and `value_status.headquarters_area` = `not_researched`, as the lines state. Both lines validate against `proposals/proposal.schema.json`.
5. **New sources.** Neither URL is in `dataset/sources.json`, and neither new source id (`org-page-joslin-diabetes-center-location`, `org-page-mass-general-brigham-contact`) is already in use. The two entries in `new-sources.json` have the same keys and `source_type` as the existing `org-page-massachusetts-general-hospital-location` entry.
6. **No street address or phone in the locators.**
   - **Joslin.** The locator quotes a building name and a neighbourhood only.
   - **MGB.** The locator quotes the FAQ question wording, which contains the words "address and phone number" but no number. It quotes the heading and only the city, state and ZIP part of the address. There is no street line and no phone number, which matches the ZIP-bearing locators already applied for BIDMC and Dana-Farber.

## Notes for the applier

- **Joslin's `evidence_summary`** mentions the street number of the shared footer address. That field is review prose, so do not copy it into the record or the receipt.
- **The Joslin locator quotes two sentences** (about 30 words). That is in line with the batch 53 page-text locators, but if the maintainer wants it shorter, the second sentence alone carries the city.
- **Region** is spelled out as "Massachusetts" and `country_code` is "US", matching the healthcare records applied in a220fc6.
