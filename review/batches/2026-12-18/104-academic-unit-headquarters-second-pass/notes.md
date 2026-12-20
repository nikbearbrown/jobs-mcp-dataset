# Batch 104: academic-unit headquarters_area, second pass (Harvard University units), proposer notes

**6 proposals and 7 holds, covering all 13 targets** (the Harvard lines batch 95 held). Base `ea0311861cd9ef659077a9f430f9b8227ac05ec2`, the HEAD of `dataset/2026-12-18-reviewed-batches-2`. At that base, every proposed record has `headquarters_area` all null with no evidence, and `value_status.headquarters_area` is `not_researched`. `current_value` is the all-null object, copied from the record.

Proposed values (all region "Massachusetts", country_code "US"):

| city | lines | units |
|---|---|---|
| Cambridge | 4 | harvard-seas-applied-math, harvard-seas-applied-physics, harvard-seas-ese, harvard-scrb |
| Boston | 2 | harvard-seas-bioengineering, harvard-seas-cs |

Held: harvard-seas, harvard-seas-ece, harvard-seas-msme, harvard-hms-cellbio, harvard-hsph-iid, harvard-hsph-molecular-metabolism, harvard-math.

No geocoder query was needed, so `extra-evidence.json` is `{}`. No cited URL is already in dataset/sources.json, so `reused-sources.json` is `{}`.

## Read first (reviewer)

1. **The five SEAS area lines rest on one SEAS page that names the areas:** https://seas.harvard.edu/about-us/visit-us. Every area page's site footer links to it as "Visit Us". Its closing paragraph reads:

   > "Cambridge is home for all SEAS faculty in Applied Mathematics, Applied Physics, and Environmental Science and Engineering. Allston houses the Bioengineering, Computer Science, Data Science, and Computational Science and Engineering programs along with most SEAS administrative offices. Faculty from Electrical Engineering and Materials Science/Mechanical Engineering are split between locations in Cambridge and Allston."

   - The paragraph above it calls the campus "in both Cambridge and the Allston neighborhood of Boston", so Allston maps to Boston (rule 5).
   - ECE and MSME are held because the page says they are split between the two cities (rule 7).
   - None of the seven area pages has a location statement or a contact, about or visit page of its own. I fetched all seven.
2. **Bioengineering: one point against the line.** The same page's building list says the Engineering Sciences Lab (58 Oxford Street, Cambridge) "was recently renovated to provide facilities for laboratory-intensive bioengineering work". I read that as lab space, not a second home for the area: the summary paragraph puts the Bioengineering program in Allston and names the two split areas separately. If you read it as a second location, hold the line under rule 7.
3. **harvard-scrb (Cambridge) is the line most open to judgment.**
   - The department's own Contact page (https://hscrb.harvard.edu/contact/) labels "7 Divinity Avenue, Cambridge, MA 02138" its "Mailing address". The site footer's "Contact us" entry headed "HSCRB Administration" repeats that street line, so the street and city lines are not used (rule 3).
   - The value rests on two things:
     - the Contact page's "Getting here" sentence: "The [building] building complex is located on Harvard’s Cambridge campus.";
     - the footer naming that same complex as "HSCRB Administration", which marks it as the administrative location under rule 7.
   - The footer's map list also gives department sites in Boston (hospitals, HMS) and elsewhere in Cambridge. That is why batch 95 held the line.
   - The state comes from the harvard-university record (Cambridge, Massachusetts), not from the mailing lines.
   - If you think the administration label falls with the mailing street line, this line should be held.
4. **The harvard-seas hold needs an owner decision.**
   - The Office of the Dean page gives "Where to find us", Location: Science and Engineering Complex, 150 Western Ave, Allston, MA 02134.
   - The Visit Us page says Allston houses "most SEAS administrative offices".
   - The same Visit Us page also says Pierce Hall (29 Oxford Street, Cambridge) "is at the center of the SEAS campus and activities" and houses "SEAS Administration".
   - I held the line because the statements conflict.
5. **A CAPTCHA field on a page that loaded:** the cellbio Contact Us page (HTTP 200, content served in full) contains a CAPTCHA field inside its contact form. It is not a challenge page and did not block reading, so I made two more requests to cellbio.hms.harvard.edu after it (Conference Rooms, About Us). Flagging it in case you read the stop rule more strictly.

## Rules applied

- Value = the municipality where the unit physically sits. Allston → Boston (rule 5).
- Evidence is a location sentence that names the unit:
  - for the SEAS areas, a parent-school page that names each area;
  - for SCRB, the unit's own Contact page.
- School-wide footers were not used as unit evidence. The SEAS footer lines are cited for the state only, next to a sentence that names the area and the city.
- Rule 3: no mailing-labelled line was used. Unlabelled copies of a mailing street line were not used either (cellbio footer, SCRB footer street line).
- Rule 7: units with two cities and none marked main or administrative were held (SEAS, ECE, MSME).
- Locators carry institutional street and city lines only. No rooms, floors, phones, emails or people's names. The SCRB building name contains a person's full name, so it is written as "[building name omitted]".

## Fetch log

- Method: `curl -L` GET, one request at a time, 1.5 s pause before each. Generic desktop Chrome User-Agent with Accept and Accept-Language, and no contact details in any header. No browser. sec.gov and www.math.harvard.edu were not fetched.
- 32 page requests, 2026-12-20 17:18:23 to 17:23:36 UTC.
  - 30 returned HTTP 200. Two had a same-site redirect: the IID labs-facilities trailing slash, and www.harvard.edu//programs/ → /programs/.
  - 2 returned HTTP 403.
- Log: <scratch>/prop-104/fetchlog.tsv. Columns: UTC start time, URL, status, final URL, html sha256 prefix, redirect count, file name. Pages are saved in <scratch>/prop-104/pages/.
- Requests per unit (the cap is 6). A shared page counts for each unit that used it.

  | unit | requests |
  |---|---|
  | harvard-seas | 4 (home, Visit Us, Office of the Dean, School Overview) |
  | each of the 7 SEAS areas | 2 (own page, plus the shared Visit Us page) |
  | harvard-scrb | 4 (home, Contact, Administration, Mission and Values) |
  | harvard-hms-cellbio | 5 (home, Contact Us, Conference Rooms, About Us, hms.harvard.edu) |
  | harvard-hsph-iid | 6 (department, Staff, Labs and Facilities, school Location and Facilities, school Contact, school Departments) |
  | harvard-hsph-molecular-metabolism | 5 (department, Staff, plus the same three school pages) |
  | harvard-math | 4 (www.harvard.edu, gsas.harvard.edu, www.harvard.edu programs, www.fas.harvard.edu) |

- **Refusals.** I did not contact any of these hosts again after the first refusal:
  - **hms.harvard.edu:** an Incapsula bot-check shell (HTTP 200, 212 bytes) at 17:21:25Z.
  - **gsas.harvard.edu:** HTTP 403 with a Cloudflare "Just a moment..." challenge at 17:23:12Z.
  - **www.fas.harvard.edu:** HTTP 403 "Access Denied" at 17:23:36Z.

## Geocoder log

None. No proposed line has a postal locality that is not a municipality, and none has a city that disagrees with its ZIP code.

## Per-line evidence used

| unit | value | evidence |
|---|---|---|
| harvard-seas-applied-math | Cambridge | Visit Us, closing paragraph: "Cambridge is home for all SEAS faculty in Applied Mathematics, …". State from the footer line "29 Oxford Street, Cambridge, MA 02138" (state only). Fetched 17:18:30Z, sha256 a60c335d8e35. |
| harvard-seas-applied-physics | Cambridge | Same sentence ("… Applied Physics, …"). |
| harvard-seas-ese | Cambridge | Same sentence ("… and Environmental Science and Engineering."). |
| harvard-seas-bioengineering | Boston | Visit Us: "Allston houses the Bioengineering, Computer Science, … programs …", plus "the Allston neighborhood of Boston". State from the footer line "150 Western Ave, Allston, MA 02134" (state only). |
| harvard-seas-cs | Boston | Same sentence and footer line. |
| harvard-scrb | Cambridge | Contact page "Getting here": "… building complex is located on Harvard’s Cambridge campus."; footer entry "HSCRB Administration" for the same complex (its street line is not used). Fetched 17:20:04Z, sha256 0d48601506f1. State from the harvard-university record. |

## Needs browser rendering

No target is held for browser rendering. One non-unit page was a JavaScript shell: https://www.harvard.edu/programs/ (its program list is empty without scripts). I tried it only as a route to a parent page for harvard-math, and it would probably not give a location even if rendered.

## Unreviewed leads from another run

None of the 13 targets carried an `unreviewed_lead_from_another_run`.

## Sources

- **new-sources.json (2 entries).** Neither id collides with dataset/sources.json. Neither URL is in dataset/sources.json or in any batch's new-sources file (scheme, `www.` and trailing slash normalised).
  - `unit-page-harvard-seas-visit-us` (https://seas.harvard.edu/about-us/visit-us) is cited by five lines: one source for one URL.
  - `unit-page-harvard-scrb-contact` (https://hscrb.harvard.edu/contact/).
- **reused-sources.json:** `{}`. Pages I read that are already registered were not cited: `org-home-harvard-scrb`, `org-page-harvard-seas-home`, the seven `org-page-harvard-seas-*-home` ids, `org-page-harvard-hms-cellbio-home`, `org-page-harvard-hms-cellbio-about`, `org-home-harvard-hsph-iid`, `org-page-harvard-hsph-molecular-metabolism-home` and `org-home-harvard-university`. None of them needs widening.
- **Check:** `python3 scripts/check_proposals.py review/batches/2026-12-18/104-academic-unit-headquarters-second-pass/proposals.jsonl` returned "6 candidate lines pass format checks."

## Leads for a later pass

- **harvard-hms-cellbio:** an HMS page that places Cell Biology in a Quad building with street and city, if a later run can read hms.harvard.edu.
- **harvard-math:** a GSAS program page or FAS department page with the department's address, if a later run can read those hosts.
- **harvard-hsph-molecular-metabolism:** owner question on a street-only department block, listed in held.json.
- **harvard-seas:** owner question on whether the Office of the Dean's location (Allston, i.e. Boston) marks the school's administrative home.

## Orchestrator change after review

The `harvard-hsph-iid` hold reason in held.json gained the reviewer's addition about the department page's "Team and Facilities" paragraph (buildings named, no street or city). No other file was changed.
