# Batch 104 review notes: academic-unit headquarters_area, second pass (Harvard University units), 2026-12-20

Reviewer: independent reviewer. I refetched every cited page and the SEAS pages around it, read the pages myself, and did not open the proposer's scratch folder. I wrote only `verdicts.jsonl` and this file. I changed no records, sources or git state.

## Summary

**3 accepted, 3 needs_more_evidence, 0 rejected, 0 conflict** (6 lines).

| verdict | lines | value |
|---|---|---|
| accepted | harvard-seas-applied-math, harvard-seas-applied-physics, harvard-seas-ese | Cambridge, Massachusetts, US |
| accepted | harvard-scrb (with a locator override for the state) | Cambridge, Massachusetts, US |
| needs_more_evidence | harvard-seas-bioengineering, harvard-seas-cs (proposed Boston) | hold under owner rule 7 |

- **Bioengineering and Computer Science: not accepted.** Official SEAS pages, including the area's own page for Bioengineering, give each area a current home in Cambridge as well as Allston (Boston), and no page marks Allston as its main or home location. Both lines need an official page that does.
  - The key page is the SEAS "Cambridge" page (https://seas.harvard.edu/about-us/our-campus/cambridge), linked from the Visit Us menu. The proposer did not read it.
- **The three Cambridge-only areas are accepted.** For a SEAS area, "Cambridge is home for all SEAS faculty in ..." states where the area sits. The Cambridge page names the areas at area level in Cambridge buildings, and the Allston and Science & Engineering Complex pages do not name them.
- **harvard-scrb is accepted, as a judgment call.**
  - The city comes from the Contact page's physical "Getting here" sentence, not from the mailing block.
  - The footer's "HSCRB Administration" label supplies the rule 7 administrative marking.
  - If the owner rules that nothing in a block that repeats a mailing address may be used, hold this line instead (details in section 3).
  - My locator override takes the state from the cited page itself, because the proposal took it from the harvard-university record.
- **Holds:** I spot-checked six held lines and agree with all six. The harvard-hsph-iid reason misses one paragraph on the department page; it should be added (section 4).
- **Sources:** both new sources are fine, with no id or URL collision, and both are needed. There are no reused sources and no geocoder lines. All four JSON sections below are `{}` except Locator overrides (harvard-scrb).

## 1. Method and fetch log

- **Base:** `ea0311861cd9ef659077a9f430f9b8227ac05ec2`, which is also the working-tree HEAD.
  - All six proposed records (and the seven held ones) have `headquarters_area.value` all null, no evidence, and `value_status.headquarters_area` `not_researched`.
  - `current_value` in each proposal is the all-null object, copied exactly.
  - `scripts/check_proposals.py` passes: "6 candidate lines pass format checks".
- **Fetching:**
  - `curl -L` GET with a generic desktop Chrome User-Agent plus `Accept` and `Accept-Language`, and no contact details in any header.
  - One request at a time, 1.5 s apart. No browser.
  - Hosts not contacted: hms.harvard.edu, gsas.harvard.edu, www.fas.harvard.edu, www.math.harvard.edu, sec.gov, and also cellbio.hms.harvard.edu.
  - All 18 requests returned HTTP 200 at the requested URL, with no redirect and no bot check.
- **Reading:** I used a stdlib HTMLParser (`python3 -I`) that skips script, style and SVG and marks header, nav, main and footer regions, then read each location statement by eye.
- **Scratch:** <scratch>/reviewer-104/ (pages/, fetchlog.tsv, tools/).

| UTC | URL | status | sha256 prefix | use |
|---|---|---|---|---|
| 17:28:26 | https://seas.harvard.edu/about-us/visit-us | 200 | a60c335d8e35 (= proposer) | cited by five lines |
| 17:28:27 | https://hscrb.harvard.edu/contact/ | 200 | 3308fea466e5 (proposer 0d48601506f1; page carries a per-minute `ver=202612201728` asset string) | cited by harvard-scrb |
| 17:28:52 | https://seas.harvard.edu/about-us/visit-us/allston | 200 | 2785f963a6ec | check: second homes |
| 17:28:54 | https://seas.harvard.edu/about-us/visit-us/allston/science-engineering-complex | 200 | 4b51acd1cbb6 | check: second homes, harvard-seas hold |
| 17:28:55 | https://seas.harvard.edu/about-us/our-campus/cambridge | 200 | 7563c057cf70 | check: second homes |
| 17:30:27 | https://seas.harvard.edu/applied-mathematics | 200 | 3587b149144e | area page |
| 17:30:29 | https://seas.harvard.edu/applied-physics | 200 | b87abf023b84 | area page |
| 17:30:30 | https://seas.harvard.edu/environmental-science-engineering | 200 | fb16edaa26e6 | area page |
| 17:30:32 | https://seas.harvard.edu/bioengineering | 200 | 302b079a622e | area page |
| 17:30:34 | https://seas.harvard.edu/computer-science | 200 | 0f59068c14cc | area page |
| 17:31:17 | https://seas.harvard.edu/office-dean | 200 | dd6113059eda | harvard-seas hold |
| 17:31:18 | https://seas.harvard.edu/electrical-computer-engineering | 200 | 4c3ef542af1c | harvard-seas-ece hold |
| 17:31:20 | https://seas.harvard.edu/materials-science-mechanical-engineering | 200 | ae01cd5dcc9e | harvard-seas-msme hold |
| 17:31:31 | https://hsph.harvard.edu/department/molecular-metabolism/ | 200 | f819227eeb6a | harvard-hsph-molecular-metabolism hold |
| 17:31:33 | https://hsph.harvard.edu/department/immunology-infectious-diseases/ | 200 | 0069fba664df | harvard-hsph-iid hold |
| 17:32:07 | https://hscrb.harvard.edu/labs/administration/ | 200 | 028ea911a1e5 | harvard-scrb check |
| 17:32:09 | https://hscrb.harvard.edu/ | 200 | 6d0a99a143e6 | harvard-scrb check |
| 17:32:11 | https://hscrb.harvard.edu/why-hscrb/ | 200 | f17c62e7e90c | harvard-scrb check |

Every Allston and Cambridge page was reached from links on the Visit Us page's "In About Us" menu. The three hscrb pages are linked from the Contact page's menu.

**Geocoder:** `extra-evidence.json` is `{}`, so there is nothing to rerun. No line needs a query:
- Cambridge is a municipality.
- Allston maps to Boston by rule 5, and the Visit Us page itself says "the Allston neighborhood of Boston".
- The harvard-scrb city comes from a sentence, not a postal line.

## 2. Per-line findings

### The five SEAS area lines (shared source: the SEAS Visit Us page)

- **The page.** The quoted sentences are in the body's second-to-last paragraph, below the list of buildings:
  > "Cambridge is home for all SEAS faculty in Applied Mathematics, Applied Physics, and Environmental Science and Engineering. Allston houses the Bioengineering, Computer Science, Data Science, and Computational Science and Engineering programs along with most SEAS administrative offices. Faculty from Electrical Engineering and Materials Science/Mechanical Engineering are split between locations in Cambridge and Allston."
  - Every area page's footer links to the page as "Visit Us".
  - The footer lines "150 Western Ave, Allston, MA 02134" and "29 Oxford Street, Cambridge, MA 02138" are present. Using them for the state only is fine.
- **The area pages.** None of the five has a location statement, contact page or visit page. I fetched all five.
- **Is "home for all SEAS faculty in X" a statement of the area's location?**
  - Yes, for these units. A SEAS area has no office or street address of its own. It is its faculty, their research groups and its degree programs. Where all of its faculty sit is where it sits.
  - The SEAS Cambridge page supports this reading at area level. It says Pierce Hall "houses SEAS administrative offices alongside academic areas including Applied Mathematics, Environmental Science and Engineering, and Materials Science and Mechanical Engineering".
- **Other official SEAS pages, read for a second home in the other city.**
  - **Allston page:** "Allston houses the SEAS Bioengineering, Computer Science, Data Science, and Computational Science and Engineering programs, some Electrical Engineering and Materials Science/Mechanical Engineering faculty, and most SEAS administrative offices."
  - **Science & Engineering Complex page** (150 Western Avenue): "Areas/Offices: Dean's Office; Administration; Bioengineering; Computer Science; Data Science, and Computational Science and Engineering programs, some Electrical Engineering and Materials Science/Mechanical Engineering". It also says "approximately half of the SEAS faculty" have labs and offices there.
  - **Cambridge page**, building by building:
    - Gordon McKay Laboratory serves Materials Science and Mechanical Engineering.
    - Cruft "houses Applied Physics–affiliated research groups alongside programs in Environmental Science and Engineering, and Materials Science and Mechanical Engineering".
    - Pierce Hall: as quoted above.
    - Maxwell Dworkin: "In addition to its primary role supporting Computer Science and Electrical Engineering, the building includes Applied Mathematics offices".
    - Engineering Sciences Lab "now supports laboratory-intensive research and teaching, particularly in Bioengineering and Environmental Science and Engineering".
    - Northwest Building: SEAS spaces "include administrative offices and academic and research areas serving Bioengineering, Environmental Science and Engineering, and Materials Science and Mechanical Engineering".

| record | verdict | why |
|---|---|---|
| harvard-seas-applied-math | accepted, Cambridge | "Home for all SEAS faculty" in Cambridge; the Cambridge page puts the area in Pierce Hall and Maxwell Dworkin; no Allston page names it. |
| harvard-seas-applied-physics | accepted, Cambridge | Same sentence; McKay (Visit Us list) and Cruft (Cambridge page); no Allston page names it. |
| harvard-seas-ese | accepted, Cambridge | Same sentence; four Cambridge buildings on the Cambridge page; no Allston page names it (one Allston-page news tag is not location evidence). |
| harvard-seas-bioengineering | needs_more_evidence | Second home in Cambridge, none marked main (rule 7). See below. |
| harvard-seas-cs | needs_more_evidence | Second home in Cambridge, none marked main (rule 7). See below. |

**Bioengineering (the proposer's flagged point).** I read the Cambridge space as a second home for the area, not just lab space. Rule 7 says hold.
- The area's own page says it "combines faculty and research centers from across our campuses and Harvard teaching hospitals".
- The Cambridge page uses area-level wording for two Cambridge buildings: the Engineering Sciences Lab serves research and teaching "particularly in Bioengineering", and the Northwest Building has "academic and research areas serving Bioengineering".
- The Visit Us building list also puts "laboratory-intensive bioengineering work" in the Engineering Sciences Lab.
- "Allston houses the ... Bioengineering ... programs" says where the program is housed. Unlike the Cambridge sentence, it does not say "all", and nothing calls Allston the area's main or home location.
- Boston may well be the main location. An official page saying so would settle the line.

**Computer Science.** I hold this one on the Cambridge page's Maxwell Dworkin entry (33 Oxford Street, Cambridge): "Today, Maxwell Dworkin accommodates classrooms, teaching laboratories, faculty offices, ... In addition to its primary role supporting Computer Science and Electrical Engineering, ...".
- That is a present-tense statement putting a Computer Science home, a building with faculty offices, in Cambridge.
- The Visit Us page's own Maxwell Dworkin entry no longer names Computer Science, so the SEAS pages disagree. I can't discount the Cambridge page as stale: it is the more detailed page, and its text was revised for the post-renovation Engineering Sciences Lab.
- The Allston statements do not mark Allston as main. Rule 7 says hold.
- What would settle it: an official SEAS page saying the Computer Science area, or all its faculty, are in Allston, or calling Allston its home.

**Locators.** The proposer's SEAS locator is accurate. It quotes the sentences exactly, says where they sit, and carries no room, floor, phone, email or person's name. I keep it for the three accepted lines.

### harvard-scrb (accepted, with locator override)

- **The city line is the unit's own and is not a mailing address.**
  - The Contact page has three sections: "Mailing address" (the department, an administrative suite, 7 Divinity Avenue, Cambridge, MA 02138), "General inquiries" and "Getting here".
  - Under "Getting here": "The [building name omitted] building complex is located on Harvard’s Cambridge campus."
  - That is a physical location sentence on the department's own Contact page, under its own heading, apart from the mailing block. It names the institution and the city, so it counts under rule 4.
  - "Harvard's Cambridge campus" describes a campus by its city. It is not an institution name that merely contains a city.
- **Two cities, so rule 7 applies.**
  - The footer's "Where We Are" map legend (screen-reader text "Map and addresses of HSCRB locations") lists 9 sites: 3 in Cambridge and 6 in Boston.
  - The department's own Why HSCRB? page says its 20 faculty and their labs work "in several locations": Harvard's Cambridge campus, four Boston hospital sites, and the Broad Institute in Cambridge. The proposer did not read this page.
  - So the line needs a main or administrative marking.
- **The administrative marking.**
  - The visible footer card under "Where We Are" is headed "Contact us". Its first line is "HSCRB Administration" (the vCard `building` field), followed by the same building complex.
  - The card's street and city lines repeat the mailing street line, so under rule 3 they are not evidence. The proposer did not use them, and neither do I.
  - I accept the card's label and building line as showing which building houses the department's administration. Batch 95 did the same with building names in Boston College's mailing-format blocks: it accepted the building and asked only for the building's own physical location.
  - Here the building's city comes from the separate, physical Getting here sentence on the same page.
  - The Administration page (https://hscrb.harvard.edu/labs/administration/) describes the administrative team and gives no location.
- **The judgment call.**
  - The stricter reading is that the "HSCRB Administration" label belongs to a block that reproduces the mailing address ("Bauer Administrative Suite" on the Contact page and "HSCRB Administration" in the footer play the same role), and so falls with it.
  - On that reading only Getting here is left. It names the city but does not say "main" or "administrative", so the line should be held.
  - I accept, because the value does not rest on any mailing line, but the orchestrator may prefer the strict reading.
- **State.**
  - The proposal takes Massachusetts from the harvard-university record (IPEDS HD2024, Cambridge, Massachusetts). The locator doesn't cite that record, so the published evidence would not show where the state came from.
  - My override takes the state from the same page's footer location list: entry "Harvard University - Northwest Building", "52 Oxford Street" / "Cambridge, MA 02138", for the state only. That entry is not a copy of the mailing line.
  - The building name in the Getting here sentence contains a person's full name and stays omitted.
- **Base:** all null, `not_researched`, `current_value` exact.

## 3. Points the proposer asked the reviewer to check

1. **"Home for the faculty" as a location statement.** Yes, for SEAS areas: see section 2. The Cambridge page confirms it at area level.
2. **Bioengineering's Cambridge lab space.** It is a second home. Hold (needs_more_evidence).
3. **harvard-scrb.** Accepted on the reading above; the strict alternative is stated there.
4. **harvard-seas.** The hold is right. See section 4.
5. **The CAPTCHA field on the cellbio Contact Us page.** I did not contact cellbio.hms.harvard.edu.
   - A CAPTCHA widget inside a contact form on a page served in full is not a challenge page or a wall. Making the next requests was within the stop rule, in my reading.
   - None of that host's pages is cited by a proposal.

## 4. Held lines: spot-check (6 lines)

I agree with all six holds below. For harvard-seas and harvard-hsph-iid the reason should be extended, as noted.

| record | pages read | result |
|---|---|---|
| harvard-seas | Office of the Dean, SEC page, Allston page, Visit Us, Cambridge page | Hold right, owner question well posed. See the note below. |
| harvard-seas-ece | Visit Us, Allston page, Cambridge page, area page | Hold right. Visit Us says EE faculty are "split between locations in Cambridge and Allston". The Allston page has "some Electrical Engineering ... faculty". The Cambridge page gives Maxwell Dworkin a "primary role supporting Computer Science and Electrical Engineering". The area page has no location. |
| harvard-seas-msme | Visit Us, Allston page, Cambridge page, area page | Hold right. Split per Visit Us; "some ... Materials Science/Mechanical Engineering faculty" in Allston; Cambridge page: McKay, Cruft, Pierce Hall and the Northwest Building. The area page has no location. |
| harvard-hsph-molecular-metabolism | department page | Hold right. Header "Location" block: "665 Huntington Avenue" / "Building 2, 1st Floor", with no city line. The only city is in the school-wide footer ("677 Huntington Avenue, Boston, MA 02115"), which does not name the unit. The owner question in the reason is the right one. |
| harvard-hsph-iid | department page | Hold right, but the reason misses a paragraph. See the note below. |
| harvard-math | Visit Us (already fetched); FAS, GSAS and math hosts not contacted | Hold right. The only reachable mention is that Cambridge engineering facilities are "adjacent or within close proximity to buildings housing the departments of ... Mathematics". That is proximity, not a city statement. |

**harvard-seas.** The newer pages lean Allston (Boston) as the administrative home:
- The Office of the Dean's "Where to find us" gives the Science and Engineering Complex at 150 Western Ave, Allston.
- The SEC page says "SEAS Administration and the labs and offices of approximately half of the SEAS faculty are housed in this building" and lists "Dean's Office; Administration".
- The Allston page has "most SEAS administrative offices".

But two current statements still put the centre in Cambridge:
- Visit Us: Pierce Hall "is at the center of the SEAS campus and activities. SEAS Administration and faculty offices are housed in this building".
- Cambridge page: Pierce Hall "serves as a central hub of academic and administrative activity".

Add the SEC page's "SEAS Administration" and "Dean's Office" lines to the owner question.

**harvard-hsph-iid.** The hold reason says the department page gives only an email and the school footer. The body's "Team and Facilities" paragraph does say where the department sits: its operations "extend across several Harvard Chan School buildings, with offices and laboratories on multiple floors of Building 1, Building 2, and the FXB Building", and "faculty have access to workspaces at HMS and affiliated Harvard hospitals". These are building names with no street or city, so rule 4 still holds the line, pending the owner's decision on building directories. The reason should quote this paragraph so the next pass need not find it again.

Not spot-checked: harvard-hms-cellbio. I did not contact its host. Batch 95's reviewer already confirmed its "Our mailing address" label.

## 5. Sources

- **New sources (2).** Neither id is in dataset/sources.json at the base, and neither URL is there after normalising scheme, `www.` and trailing slash. Neither appears in any other batch folder.
  - `unit-page-harvard-seas-visit-us` (https://seas.harvard.edu/about-us/visit-us):
    - The title "Harvard John A. Paulson School of Engineering and Applied Sciences: Visit Us page" is accurate and plain; the page title is "Visit Us | Harvard John A. Paulson School of Engineering and Applied Sciences".
    - The reuse line covers city and state from the location sentence.
    - It is still needed: the three accepted Cambridge lines cite it.
    - Its id uses the parent school's record id (harvard-seas) rather than an area's. That is reasonable for one school page cited by several area lines.
  - `unit-page-harvard-scrb-contact` (https://hscrb.harvard.edu/contact/): the title "Harvard Department of Stem Cell and Regenerative Biology: Contact page" matches the department name in the page's own block. The reuse line covers city and state.
- **Reused sources:** `{}` is correct. No cited URL is already registered, and no geocoder was used.
- **Registered pages the proposer read but did not cite:** `org-page-harvard-seas-*-home`, `org-home-harvard-scrb` and others. They need no widening, because they are not cited.

## Locator overrides

```json
{
 "harvard-scrb": "page body, \"Getting here\" section: sentence \"The [building name omitted] building complex is located on Harvard\u2019s Cambridge campus.\" (the building name contains a person's full name, so it is left out here); and the site footer on the same page, \"Where We Are\" block, visible entry headed \"Contact us\" whose first line is \"HSCRB Administration\", followed by the same building complex (used only to show that the department's administration is in that complex; the entry's street and city lines, \"7 Divinity Avenue\" and \"Cambridge, MA 02138\", repeat the street line the page body labels \"Mailing address\" and are not used as location evidence). State: from the same footer's list of HSCRB locations (screen-reader text \"Map and addresses of HSCRB locations\", also the map pins), entry \"Harvard University - Northwest Building\", city line \"Cambridge, MA 02138\" (used for the state only)."
}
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
