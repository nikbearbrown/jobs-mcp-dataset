# Batch 107 review notes: academic-unit headquarters_area, second pass (MIT and Northeastern), 2026-12-20

I reviewed this batch independently. I refetched every cited page and the pages needed to test each judgement. I did not open the proposer's `prop-107` folder or any other reviewer's folder. I wrote only `verdicts.jsonl` and this file, and changed no records, sources, scripts or git state.

## Summary

**2 accepted, 2 needs_more_evidence, 0 rejected, 0 conflict** (4 lines).

- **Accepted (2):**
  - **mit-dusp → Cambridge.** The department's own About page says it "is located at the MET Warehouse (Building W41) on 134 Massachusetts Avenue, Cambridge, MA."
  - **northeastern-khoury → Boston.** The college's Facilities page puts "the home of the college’s Dean and Staff Collaboration Suite, which supports all Khoury College activities" in West Village H on the Boston campus. That is a college-wide administrative location under rule 7, and no page names a second one.
- **Needs more evidence (2):**
  - **mit-linguistics.** The footer block names the joint Department of Linguistics and Philosophy, not this unit, and sits on the sibling Philosophy site. Its street line, 77 Massachusetts Avenue, is MIT's Institute-wide address, and another MIT unit's Contact page labels it "Our mailing address".
  - **northeastern-nursing.** Its street line, 360 Huntington Avenue, is labelled "Mailing Address" on a sibling page of the same college's site (rule 3). The school also has a Boston campus and a Charlotte campus, each with its own School of Nursing contact block. A block headed "Office of the Dean" does not, on its own, mark Boston as the main or administrative location.

Before applying:

1. Register the two new sources as written (`unit-page-mit-dusp-about`, `unit-page-northeastern-khoury-facilities`). Neither needs a correction.
2. **Do not widen** `org-page-mit-philosophy-home` or `org-home-northeastern-nursing`. The lines they would support are not accepted.
3. **Owner follow-up, outside this batch (section 5).** The mailing-street finding also touches values already in the dataset:
   - mit-philosophy rests on the same 77 Massachusetts Avenue block.
   - northeastern-cos and northeastern-dmsb rest on 360 Huntington Avenue blocks.

   No city is in doubt, but the evidence no longer passes rule 3 as written.

## 1. Method and fetch log

- **Repository:** HEAD `ea0311861cd9ef659077a9f430f9b8227ac05ec2` (branch `dataset/2026-12-18-reviewed-batches-2`), equal to the proposals' `base_commit`. At the base, all four records have `headquarters_area.value` all null, `review_status` null and `value_status.headquarters_area` `not_researched`. Each `current_value` is an exact copy. `scripts/check_proposals.py` passes (format only).
- **HEAD moved during the review** to `3dace4b2` (the batch 103 and 105 merges). I re-ran the checks there. None of the four records changed. Neither new id nor URL is now in dataset/sources.json. The two reused reuse lines are unchanged.
- **Fetching:**
  - `curl -L` GET with a generic desktop Chrome User-Agent, `Accept` and `Accept-Language`, and no contact details in any header.
  - One request at a time, at least 1.5 s apart.
  - No browser. sec.gov and the refused hosts (be.mit.edu, physics.mit.edu, linguistics.mit.edu, www.math.harvard.edu) were not contacted.
  - 19 requests, all HTTP 200. There were two same-site redirects (a trailing slash on www.mit.edu/contact, and pharm-sci to its renamed path). No 403, 429, challenge, CAPTCHA or login wall.
- **Reading:** a stdlib HTMLParser (`python3 -I`) that skips script, style, svg and noscript and marks header, nav and footer regions. I grepped for city, campus, "located/based/home/main/administrative/mailing/dean", read each cited block by eye, and checked every quoted locator string by exact match against the extracted text (all present).
- **Geocoder:** none needed. All cities are municipalities written on the page, and no ZIP disagrees (02139 Cambridge, 02115 Boston; the DUSP sentence has no ZIP).

| UTC | URL | status | final URL / redirect | sha256 prefix | purpose |
|---|---|---|---|---|---|
| 2026-12-20T17:29:02Z | https://dusp.mit.edu/about | 200 | same | a39a0c2b6f36 | mit-dusp evidence (identical to proposer) |
| 2026-12-20T17:29:04Z | https://philosophy.mit.edu/ | 200 | same | 97f0647ab932 | mit-linguistics evidence (proposer 7df81a6e1a36; block reads the same) |
| 2026-12-20T17:29:06Z | https://www.khoury.northeastern.edu/khoury-college-facilities/ | 200 | same | 4e7cd2f48884 | northeastern-khoury evidence (identical to proposer) |
| 2026-12-20T17:29:08Z | https://bouve.northeastern.edu/academics/school-of-nursing/ | 200 | same | 67fb8e99d6d5 | northeastern-nursing evidence (proposer e629804e5e8e; email-protection tokens rotate; block reads the same) |
| 2026-12-20T17:29:59Z | https://philosophy.mit.edu/directions | 200 | same | 1630e067b24e | where the joint department physically sits |
| 2026-12-20T17:30:06Z | https://languages.mit.edu/contact-us/ | 200 | same | 061d79aceacd | MIT sibling page labelling 77 Massachusetts Avenue a mailing address |
| 2026-12-20T17:30:14Z | https://www.mit.edu/ | 200 | same | f9a17b932d0f | MIT footer and link to Contact |
| 2026-12-20T17:30:18Z | https://www.mit.edu/contact | 200 | https://www.mit.edu/contact/ (1 redirect) | 88752dbeeb51 | MIT Institute-wide contact address |
| 2026-12-20T17:30:34Z | https://www.khoury.northeastern.edu/global-campuses/ | 200 | same | 971f2c3641a9 | Khoury: any second administrative home? |
| 2026-12-20T17:30:36Z | https://www.khoury.northeastern.edu/visit/ | 200 | same | 145ac7b8ae6f | Khoury: same question |
| 2026-12-20T17:30:38Z | https://www.khoury.northeastern.edu/get-info/ | 200 | same | e6d6cafa5c7e | Khoury: Contact link in the footer nav |
| 2026-12-20T17:31:39Z | https://bouve.northeastern.edu/programs/accelerated-bachelor-of-science-in-nursing-charlotte-nc/ | 200 | same | e58c6efb064c | Nursing: second campus contact block |
| 2026-12-20T17:32:26Z | https://hst.mit.edu/about/contact-us | 200 | same | a32ec93e62fe | held spot-check mit-hst |
| 2026-12-20T17:32:28Z | https://hst.mit.edu/about | 200 | same | c9fccd722bcc | held spot-check mit-hst |
| 2026-12-20T17:32:33Z | https://bouve.northeastern.edu/ | 200 | same | 1e045bc1bc98 | held spot-check northeastern-bouve |
| 2026-12-20T17:32:47Z | https://bouve.northeastern.edu/academics/school-of-pharmacy-and-pharmaceutical-sciences/pharmaceutical-sciences/ | 200 | …/pharmaceutical-and-biomedical-sciences/ (1 redirect) | b55433da3e62 | held spot-check northeastern-pharm-sci; the 360 Huntington Avenue "Mailing Address" label |
| 2026-12-20T17:33:16Z | https://coe.northeastern.edu/visit/ | 200 | same | 2580f849a00f | held spot-check northeastern-coe |
| 2026-12-20T17:33:21Z | https://mitsloan.mit.edu/faculty/academic-groups/ties/about-us | 200 | same | 79f16331f392 | held spot-check mit-sloan-ties |
| 2026-12-20T17:33:28Z | https://cos.northeastern.edu/marine-environmental-sciences/ | 200 | same | 6fa0b84fbb27 | held spot-check northeastern-mes |

Files: pages are in <scratch>/reviewer-107/pages/, and the log is <scratch>/reviewer-107/fetchlog.tsv.

## 2. Per-line findings

**mit-dusp: accepted, Cambridge.**
- "About" is in the site's Main navigation under Department.
- The "Visit" section has the exact sentence quoted in the locator. It names the department and gives a current physical location.
- The history list's "2026: The School of Architecture and Planning moved to the MET Warehouse" is a past move that agrees with the current sentence.
- No other city or campus is given for the department, and the SA+P footer is not used.
- Source `unit-page-mit-dusp-about`: the id is unused, and the URL is not in dataset/sources.json or in any other batch folder. The title is accurate and the reuse line is the standard one.

**mit-linguistics: needs_more_evidence.** The quoted lines are on the page, but neither test passes.
- **(a) Does the block describe this exact unit? No.**
  - The block is "Massachusetts Institute of Technology / Department of Linguistics and Philosophy / 77 Massachusetts Avenue, [room] / Cambridge, MA 02139-4307, USA", followed by the Philosophy section's phone and email.
  - It names the joint department, which is the parent of this record ("Linguistics", website linguistics.mit.edu). It sits on the sibling Philosophy section's site.
  - The page mentions Linguistics only as the link "Linguistics Section" under Useful Links, with no location.
  - Taking it as this unit's location means passing a parent's block, seen through a sibling's site, off as the unit's. The owner's parent-page rule forbids that.
- **(b) Is 77 Massachusetts Avenue MIT's Institute-wide mailing address? Yes.**
  - MIT's own Contact page (https://www.mit.edu/contact/, "Contact Info") gives "Massachusetts Institute of Technology / 77 Massachusetts Avenue / Cambridge, MA 02139, USA" for the whole Institute.
  - The MIT Global Languages Contact page (https://languages.mit.edu/contact-us/, already registered as `org-page-mit-global-languages-location`) says that unit's headquarters is in Building 14 at 160 Memorial Drive, Cambridge, MA. It then gives "Our mailing address is: MIT Global Languages / 77 Massachusetts Avenue, [room code] / Cambridge, MA 02139 USA".
  - The joint department's own Directions page (https://philosophy.mit.edu/directions) sends visitors to "Building 32 on the campus map", not to 77 Massachusetts Avenue. The footer's room code is also a Building 32 room.
  - So this is the 140 Commonwealth Avenue pattern: the Institute's street plus a building-room code. Rule 3's sibling test fails the unlabelled copy.
- **Verdict.** Cambridge is very likely right. I chose needs_more_evidence rather than rejected, as batch 95 did for the BC 140 Commonwealth lines. A qualifying source could be:
  - a browser-rendered read of linguistics.mit.edu (refused to curl); or
  - an MIT page that names the Linguistics section with a physical street and city.

**northeastern-khoury: accepted, Boston.**
- **The evidence.** The Facilities page, in the About menu, says: "West Village H on the Boston campus is the home of the college’s Dean and Staff Collaboration Suite, which supports all Khoury College activities." Under "A home for collaboration and innovation" it says: "In Boston, Khoury College has staff, faculty, and students in multiple buildings across campus, including West Village H…". The footer "Contact" block gives 440 Huntington Avenue / West Village H [room] / Boston, MA 02115.
- **Why it meets rule 7.** The sentence is on the college's own page and is about the college. It places the Dean and the staff suite that supports *all* of the college's activities in Boston, which is a statement of where the college is administered. The same page describes the only other suite, Oakland's, as local support for faculty, staff and students there.
- **No second administrative home.**
  - The Global Campuses page lists nine teaching campuses, plus campus directors and two regional associate deans (East Coast, West Coast). Each is tied to programme campuses; none is described as an administrative seat or main office.
  - The Visit and Contact (get-info) pages add nothing new.
- **No mailing problem.** No page I read labels 440 Huntington Avenue a mailing address, and the city rests on the sentences in any case.
- **Source.** `unit-page-northeastern-khoury-facilities`: the id is unused, the URL is new, and the title is accurate.

**northeastern-nursing: needs_more_evidence.**
- **The block.** The school's own Contact Us section (#contact) has the quoted block: "School of Nursing" / "Office of the Dean" / [building and room] / "360 Huntington Ave" / "Boston, MA 02115".
- **Rule 3.**
  - On a sibling page of the same Bouvé site (the pharm-sci department page), the School of Pharmacy and Pharmaceutical Sciences block reads "Administrative Offices Located at 140 Fenway". It then gives "Mailing Address: Northeastern University School of Pharmacy and Pharmaceutical Sciences / 360 Huntington Avenue, [room code] / Boston, MA 02115".
  - So 360 Huntington Avenue is Northeastern's mailing street, and the unlabelled copy on the Nursing page is not location evidence.
- **Rule 7.**
  - The page's accreditation section names a "School of Nursing Boston campus" and a "School of Nursing, Charlotte campus". The navigation lists ABSN programmes in Burlington, Charlotte and Fall River.
  - The Charlotte ABSN page, linked from the school's navigation, has a "Contact Information" block "Northeastern University School of Nursing / Charlotte Campus" with a Charlotte, NC street and city.
- **My answer on the dean's office question.**
  - A block headed "Office of the Dean" tells you where the dean's office is. It does not say that the office is the school's main or administrative location across its campuses.
  - The Khoury sentence does say so ("which supports all Khoury College activities"), and that is the line I draw between the two.
  - I would not accept the heading alone, but the line fails rule 3 regardless.

## 3. The coordinator's three questions, in short

1. **Does the joint block describe mit-linguistics?** No. It names the parent Department of Linguistics and Philosophy, on the sibling section's site. And 77 Massachusetts Avenue is MIT's Institute-wide address: MIT's Contact page gives it, and the Global Languages Contact page labels it "Our mailing address".
2. **Do dean's-office or "home of the Dean" statements meet rule 7?**
   - The Khoury sentence does. It names the unit, the city and a suite serving all the unit's activities.
   - A bare contact block headed "Office of the Dean" does not, on its own, where the unit publishes a second campus contact block (Nursing's Charlotte Campus block).
3. **Does any page name a second administrative home?**
   - Khoury: none found (Oakland is described as a local support suite).
   - Nursing: no second dean's office, but a School of Nursing Charlotte Campus contact block exists.

## 4. Held lines: spot-check (6 of 13)

I agree with all six holds.

| record | pages read | result |
|---|---|---|
| mit-hst | https://hst.mit.edu/about/contact-us, https://hst.mit.edu/about | "HST administrative offices are located at two sites": one in Cambridge, MA and one on Longwood Avenue, Boston, MA. The About page says "HST has a home on each side of the Charles River." There are two administrative homes and neither is main. **Hold right.** |
| northeastern-bouve | https://bouve.northeastern.edu/ | The footer block is the college's building (named after a person) / Northeastern University / 360 Huntington Avenue / Boston, MA 02115, with "Email: Office of the Dean" and "Email: Marketing and Communications" links. It is not headed as the dean's office, the site lists the Charlotte Speech-Language Center, and its street line is the one the sibling pharm-sci page labels "Mailing Address". **Hold right.** The proposer's "next candidate" note should be dropped: even an Office-of-the-Dean reading fails rule 3. |
| northeastern-coe | https://coe.northeastern.edu/visit/ | The page says the college "is located in the heart of Boston, Massachusetts and across our global university network". "In addition to our Boston, Massachusetts campus…" lists other locations without calling Boston main. The address block is 360 Huntington Ave., the mailing-labelled street. **Hold right** on both counts. |
| mit-sloan-ties | https://mitsloan.mit.edu/faculty/academic-groups/ties/about-us | The group's sub-navigation is About Us, Faculty Centers & Initiatives, PhD Program, Courses and Programs, Publications and Working Papers and Seminars, with no contact or location page. "contact" goes to the school-wide staff directory. The only address is the school-wide "Find Us" footer (MIT Sloan School of Management, Cambridge, MA), which does not name the group. **Hold right.** |
| northeastern-mes | https://cos.northeastern.edu/marine-environmental-sciences/ | The department's own "Contact Us" block is [room] [hall named after a person] / 360 Huntington Avenue / Boston, MA 02115. Its "email the department" link uses the Marine Science Center's mailbox. The page places fieldwork at Nahant, MA (with Panama and Friday Harbor) and features the Marine Science Center. **Hold right.** The street line is also the mailing-labelled one, so rule 3 would hold it even if the two-site question were settled. |
| northeastern-pharm-sci | https://bouve.northeastern.edu/academics/school-of-pharmacy-and-pharmaceutical-sciences/pharmaceutical-sciences/ (redirects to …/pharmaceutical-and-biomedical-sciences/) | The department block gives "Department Office" with a phone only. The school's line "Administrative Offices Located at 140 Fenway" belongs to the school and has no city. The school's street-and-city block is labelled "Mailing Address". **Hold right.** |

Not rechecked: mit-be and mit-physics (refused hosts, held on that ground). Also not rechecked: the other four Sloan groups (same template as TIES) and northeastern-csd (its only addresses are clinic addresses, and its programme tables name Boston and Charlotte).

## 5. Owner follow-up (outside this batch's verdicts)

Rule 3's sibling test, applied as the brief requires, shows two institution-wide mailing streets:

- **MIT's 77 Massachusetts Avenue.** The Global Languages Contact page labels it "Our mailing address".
- **Northeastern's 360 Huntington Avenue.** The Bouvé pharm-sci page labels it "Mailing Address".

Values already in the dataset that rest on unlabelled copies of these lines:

- **mit-philosophy:** `org-page-mit-philosophy-home`, the same footer block as mit-linguistics.
- **northeastern-cos:** `org-page-northeastern-cos-location`, street line "360 Huntington Avenue".
- **northeastern-dmsb:** `org-page-northeastern-dmsb-location`, Office of the Dean block, "360 Huntington Avenue".
- **Possibly MIT lab records** accepted on 77 Massachusetts Avenue blocks in batch 102 (for example Civic Data Design Lab and Data + Feminism Lab).

The cities (Cambridge, Boston) are not in doubt. The open question is whether the owner wants these re-evidenced, or wants rule 3 to exempt an institution's own campus street when the block names the unit and a campus building. I made no change.

## 6. Sources

- **New (2):** both are fine as written. Each id is unused, each URL is absent from dataset/sources.json and from batches 103 to 106, the titles are plain and accurate, and the reuse line is standard.
- **Reused (2):** neither should be widened, because neither line is accepted. If the owner later accepts either line, these are the widenings the proposer suggested; I would use them as written:
  - `org-page-mit-philosophy-home`. Current text: "Name, link, the unit's city and state, and a short paraphrased self-description (page og:description tag) only; no street address, room, other page text or contact details."
  - `org-home-northeastern-nursing`. Current text: "Name, link and a short paraphrased self-description (page meta description) only; no other page text." Possible replacement: "Name, link, a short paraphrased self-description (page meta description), and the unit's city and state from the Office of the Dean contact block named in the locator (street address kept only as location evidence) only; no other page text."

## Locator overrides

```json
{}
```

## Source corrections

```json
{}
```

## Reused-source reuse replacements

```json
{}
```

## Extra-evidence corrections

```json
{}
```
