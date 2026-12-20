# Batch 107: academic-unit headquarters_area, second pass (proposer notes)

**4 proposals and 13 holds, covering all 17 targets** (10 MIT units, 7 Northeastern University units, all held in batch 95). Base `ea0311861cd9ef659077a9f430f9b8227ac05ec2` (HEAD of `dataset/2026-12-18-reviewed-batches-2`, unchanged during the run). At the base, each proposed record has a `headquarters_area` value that is the all-null object, with no evidence and `review_status` null (not researched). `current_value` copies that object, as the brief asks.

Proposed values (all region "Massachusetts", country_code "US"):

- **Cambridge (2):** mit-dusp and mit-linguistics.
- **Boston (2):** northeastern-khoury and northeastern-nursing.

No geocoder query was needed. Both cities are municipalities written on the page, and no ZIP disagrees. `extra-evidence.json` is `{}`.

## Reviewer: look here first

1. **mit-linguistics.** The record's own host (linguistics.mit.edu) is refused, so the evidence is the philosophy section's site, https://philosophy.mit.edu/.
   - Its footer "Contact Us" block names the **Department of Linguistics and Philosophy**, with a street line and the city line "Cambridge, MA 02139-4307, USA".
   - The same page says philosophy is "one half" of that department and links the other half as "Linguistics Section" (linguistics.mit.edu, this record's website_url).
   - The block names the joint department, not the linguistics section alone, and it sits on the sibling section's site.
   - It is the same block behind the accepted Cambridge value on mit-philosophy.
   - Decide whether a block naming "Linguistics and Philosophy" names this unit. If not, hold.
2. **northeastern-khoury.** Khoury runs programmes at nine campuses and has a staff suite in Oakland. The Facilities page says "West Village H on the Boston campus is the home of the college’s Dean and Staff Collaboration Suite, which supports all Khoury College activities". The same page's footer Contact block gives West Village H's street and "Boston, MA 02115". I read this as rule 7's administrative location. Please confirm.
3. **northeastern-nursing.** The page lists Accelerated BSN programmes in Burlington, Charlotte and Fall River. Its Contact Information block is headed "School of Nursing / Office of the Dean" and gives a Boston street and city. I read a block headed Office of the Dean as the school's administrative location. The page has no "based in Boston" sentence. Please confirm, or hold.
4. **Consistency with three holds.** These three hinge on the same question as items 2 and 3:
   - **northeastern-bouve:** the footer gives Boston with an "Office of the Dean" email link, but the block is not headed as the dean's office.
   - **northeastern-coe:** the Visit page says "In addition to our Boston, Massachusetts campus, some graduate engineering programs are also offered at other Northeastern University locations", but it also says the college is located in Boston "and across our global university network".
   - **northeastern-csd:** programme tables say "Residential Campus (Boston)" and "Satellite Campus (Charlotte)", but there is no non-clinic address.

   I held all three. If the owner reads any of them as a main or administrative marking, they are the next candidates.

## Rules applied

- The value is where the unit physically sits, taken from a block or sentence tied to the unit, or from a parent or sibling page that names the unit.
- No value comes from a mailing-labelled block, a clinic address (CSD's Boston and Charlotte clinic locations), one person's office (the CSD, PBS and Sloan directories), or a school- or university-wide footer that does not name the unit (the Sloan "Find Us" footer, the SA+P footer on DUSP pages, the School of Engineering and School of Science blocks).
- **Two or more cities or campuses:** I accepted one city only where a page about the unit marks it as the administrative home (Khoury, Nursing). The rest are held: HST, Bouvé, COE, CSD and MES.
- **Locators** keep institutional street and city lines only. Rooms, floors, phones, faxes, emails and people's names are omitted. I also left out hall names in held reasons.
- **Refused hosts were not fetched:** be.mit.edu, physics.mit.edu and linguistics.mit.edu. For each, I looked for another official MIT host that names the department with a street and city. That worked only for linguistics (via philosophy.mit.edu). For BE and Physics, the School of Engineering and School of Science pages give no department location.

## Fetch log summary

- **Method:** `curl -L` GET, one request at a time with a sleep of at least 1.2 s, a generic desktop Chrome User-Agent plus Accept and Accept-Language, and no contact details in any header. No browser was used, and sec.gov was not fetched.
- **38 page requests,** 2026-12-20 17:18:50 to 17:24:32 UTC. All returned HTTP 200.
  - **One same-site redirect:** northeastern-pharm-sci's website_url → …/pharmaceutical-and-biomedical-sciences/.
  - **No refusals:** no 403, 429, bot check, CAPTCHA or login wall.
  - **No JavaScript shells,** so the needs-browser list is empty.
- **Per-unit request counts** (shared pages counted for each unit that used them; all within the cap of 6):
  - DUSP 2, HST 3, Linguistics 2, Physics 3, BE 3, each Sloan group 2 (its own page plus the shared staff directory).
  - Bouvé 3, CSD 2, Nursing 1, PBS 2, Khoury 5, COE 4, MES 2.
- **Files:** pages are saved in <scratch>/prop-107/pages/. The log is <scratch>/prop-107/fetchlog.tsv (UTC time, URL, status, final URL, sha256 prefix).
- **Reading:** a stdlib HTMLParser (`python3 -I`) that skips script, style, svg and noscript and marks header, nav and footer regions. I grepped for city, campus and "located/based/home/main/administrative/mailing" words, and read every cited block by eye in the raw HTML.

## Geocoder log

None used.

## Per-line evidence used

- **mit-dusp** → Cambridge. https://dusp.mit.edu/about, page body, "Visit" section: "The Department of Urban Studies and Planning is located at the MET Warehouse (Building W41) on 134 Massachusetts Avenue, Cambridge, MA." Fetched 17:18:57Z, sha a39a0c2b6f36.
- **mit-linguistics** → Cambridge. https://philosophy.mit.edu/, site footer "Contact Us" block: "Department of Linguistics and Philosophy", street line "77 Massachusetts Avenue" (room omitted), city line "Cambridge, MA 02139-4307, USA". The body says philosophy is "one half of the Department of Linguistics and Philosophy", and the footer links "Linguistics Section". Fetched 17:20:06Z, sha 7df81a6e1a36.
- **northeastern-khoury** → Boston. https://www.khoury.northeastern.edu/khoury-college-facilities/, page body, "West Village H" sentence on the Dean and Staff Collaboration Suite, plus the site footer "Contact" block: street line "440 Huntington Avenue", building line "West Village H" (room omitted), city line "Boston, MA 02115". Fetched 17:22:44Z, sha 4e7cd2f48884.
- **northeastern-nursing** → Boston. https://bouve.northeastern.edu/academics/school-of-nursing/, page body, "Contact Information" block headed "School of Nursing / Office of the Dean": street line "360 Huntington Ave", city line "Boston, MA 02115" (room and building omitted). Fetched 17:21:42Z, sha e629804e5e8e.

## Unreviewed lead from another run

**mit-dusp:** https://dusp.mit.edu/about. It is linked as "About" from the website_url page. It holds the department's own location sentence (Visit section), so I used it as the evidence. Verified at 17:18:57Z.

## Needs browser rendering

None.

## Sources

**new-sources.json (2 entries).**
- `unit-page-mit-dusp-about` (https://dusp.mit.edu/about) and `unit-page-northeastern-khoury-facilities` (https://www.khoury.northeastern.edu/khoury-college-facilities/).
- Both have source_type `official_organization_page`, checked_on 2026-12-20, and the brief's reuse line.
- Neither id nor URL is in dataset/sources.json, or in any other batch's new-sources file under review/batches (I compared after normalising scheme, `www.` and the trailing slash).

**reused-sources.json (2 entries).** Both reuse lines need widening to cover this use.

- **`org-page-mit-philosophy-home`** (https://philosophy.mit.edu/). This is the mit-linguistics evidence.
  - Current: "Name, link, the unit's city and state, and a short paraphrased self-description (page og:description tag) only; no street address, room, other page text or contact details."
  - Suggested: "Name, link, the unit's city and state, a short paraphrased self-description (page og:description tag), and the city and state of the footer contact block naming the Department of Linguistics and Philosophy, used for both of its sections (philosophy and linguistics; street address kept only as location evidence) only; no room, other page text or contact details."
- **`org-home-northeastern-nursing`** (https://bouve.northeastern.edu/academics/school-of-nursing/). This is the northeastern-nursing evidence.
  - Current: "Name, link and a short paraphrased self-description (page meta description) only; no other page text."
  - Suggested: "Name, link, a short paraphrased self-description (page meta description), and the unit's city and state from the Office of the Dean contact block named in the locator (street address kept only as location evidence) only; no other page text."

The geocoder was not used, so `census-geocoder-2026-12-18` is not listed.

## Holds (13; full reasons with URLs in held.json)

- **Refused own host, no other official MIT page with a department street and city:**
  - mit-be: read the engineering.mit.edu home, department and contact pages.
  - mit-physics: read the science.mit.edu home, academic departments and contact pages.
- **Two homes:** mit-hst. Its Contact page gives administrative offices at two sites (Cambridge and Boston), and its About page says HST has a home on each side of the Charles River.
- **MIT Sloan groups (5):** applied-economics, gem, it, ties, wos.
  - The group sub-navigation has no Contact, Visit or Staff page.
  - The only address on the group pages is the Sloan-wide "Find Us" footer, which does not name the group.
  - The "contact" link goes to the school-wide staff directory, a list of people.
- **Several campuses, none marked main or administrative:**
  - northeastern-bouve: Burlington and Charlotte campus staff, and the Charlotte clinic.
  - northeastern-coe: located in Boston "and across our global university network".
  - northeastern-csd: Boston and Charlotte, with clinic addresses only.
  - northeastern-mes: the Nahant Marine Science Center and fieldwork sites, as the batch 95 reviewer found.
- **No department address:** northeastern-pharm-sci.
  - The department block gives a phone only.
  - The school's administrative-offices line has no city.
  - The school's street-and-city block is labelled "Mailing Address".
  - The directory gives personal offices only.
