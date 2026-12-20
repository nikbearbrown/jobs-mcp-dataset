# Batch 106: academic-unit headquarters_area, second pass (proposer notes)

**6 proposals and 14 holds, covering all 20 targets** (12 Boston University units and 8 UMass Boston units held in batch 95). Base `ea0311861cd9ef659077a9f430f9b8227ac05ec2` (HEAD of `dataset/2026-12-18-reviewed-batches-2`, unchanged during the run). At that base every target record has `headquarters_area.value` all null, empty evidence and a null review status (`not_researched`). `current_value` is the all-null object, copied from the record.

Proposed values: **Boston 6** (all region "Massachusetts", country_code "US"): bu-ece, bu-sph-globalhealth, bu-sph-hlpm, bu-ssw, umass-boston-physics, umass-boston-school-for-environment. **No geocoder queries** (every cited city line is Boston, a municipality, with a Boston ZIP).

## Rules applied

- Brief rules 1 to 10 of the second pass. Up to five more pages linked from the unit's own pages, plus at most two parent pages that might name the unit (one exception below).
- Evidence is a block or sentence on the unit's own page, tied to the unit, or a parent page naming the unit with a street and city. School footers that don't name the unit are never used, even on the unit's own page.
- A street line with no city line is held. The city is not inferred from the school footer. This decided bu-me, bu-mse and bu-se.
- Rule 7 (several campuses) decided bu-ssw. It is proposed on a sentence that places the School itself in Boston, and flagged for the reviewer.
- Locators quote institutional street and city lines only. Rooms, floors, wing codes, phones, emails and people's names are omitted. Building names in locators: Photonics Center, Crosstown Center, Talbot Building. None of them is a person's full name.

## Fetch log

- `curl -L` GET with a generic desktop Chrome User-Agent, plus `Accept` and `Accept-Language`. No contact details in any header. One request at a time, at least 1.2 s apart (the script sleeps before each). No browser was used, and sec.gov was not fetched.
- 59 page requests, 2026-12-20 17:17:47 to 17:24:07 UTC, on two hosts: www.bu.edu (31) and www.umb.edu (28).
  - All returned HTTP 200, with no 403, 429, bot check, CAPTCHA or login wall.
  - One same-site redirect: the Questrom footer link https://www.bu.edu/questrom/about/contact-us went to the trailing-slash URL.
  - The UMass Boston Contact page contains a reCAPTCHA-protected contact form. It is a form on an ordinary page, not a challenge page, and the form was not used.
- Requests per unit:
  - bu-ece 2; bu-me 6; bu-mse 6; bu-se 5 (these three counts include the two shared ENG parent pages).
  - Each Questrom department 3 (including two shared Questrom parent pages).
  - bu-sph-globalhealth 3 and bu-sph-hlpm 3 (including the shared SPH administrative-offices page).
  - bu-ssw 4.
  - UMass Boston College of Science and Mathematics (CSM) departments 6 each (including three shared parent pages, see below); umass-boston-mccormack 4; umass-boston-school-for-environment 3.
- **Exception, parent pages:** for the five UMass Boston CSM departments I read three parent pages, not the brief's "one or two":
  - CSM Academic Departments and the CSM Dean's Office. Neither names a department with a location.
  - The university Contact page. I read it only to check whether UMass Boston labels its campus street line a mailing address anywhere. It does not, and it is not cited.
  - Each of these units still stayed within 6 requests.
- Scratch copies: <scratch>/prop-106/pages/ (fetchlog.tsv beside it: UTC time, URL, status, final URL, sha256 prefix). Text was read with a stdlib HTMLParser (`python3 -I`) that skips script, style and svg and marks header, nav and footer, then by eye. I grepped every cited page for "mailing", shipping, delivery, billing and "PO Box": none.

## Geocoder log

None used. extra-evidence.json is `{}` and reused-sources.json is `{}`.

## Per-line evidence used

- **bu-ece** → Boston. https://www.bu.edu/eng/academics/departments-and-divisions/electrical-and-computer-engineering/people/contact/ (fetched 17:17:53Z, sha 7f952075130d).
  - The department's own "Contact Us" page gives street line "8 Saint Mary’s Street" (office number omitted) and city line "Boston, MA 02215".
  - The "Directions to Office" text leads to the Photonics Center, where "The main ECE office" is.
  - This was the unreviewed lead; it is verified here.
- **bu-sph-globalhealth** → Boston. https://www.bu.edu/sph/departments/global-health/faculty-staff/ (17:20:19Z, 8a13b0563334).
  - Address block under the page heading: "801 Massachusetts Avenue", Crosstown Center, "Boston, MA 02118", followed by the department's own email.
  - The page is linked under "In this section" on the department page.
- **bu-sph-hlpm** → Boston. https://www.bu.edu/sph/departments/health-law-policy-and-management/faculty-staff/ (17:20:37Z, 5aa19008c271).
  - Address block under the page heading: "715 Albany Street", Talbot Building plus a department wing code, "Boston, MA 02118".
  - The page is linked under "In this section" on the department page.
- **bu-ssw** → Boston. https://www.bu.edu/ssw/about/plan-your-visit/ (17:20:51Z, 5501db58056f).
  - Under "Locations and Directions", item "Boston Campus - Charles River": "264 Bay State Road, Boston, MA 02215".
  - The same item says "BU School of Social Work is centrally located in a historic limestone building within the heart of BU’s Charles River Campus in Boston."
- **umass-boston-physics** → Boston. https://www.umb.edu/science-mathematics/academic-departments/physics/contact/ (17:21:51Z, 941a826cb7ba).
  - Contact Information block: "Department of Physics", a room code, "University of Massachusetts Boston", "100 Morrissey Blvd.", "Boston, MA 02125 -3393".
  - The page is linked as "Contact" from the department page.
- **umass-boston-school-for-environment** → Boston. https://www.umb.edu/environment/ (17:23:04Z, 68280f117e1e).
  - Under the heading "Why Choose the School for the Environment?": "Our campus is a living laboratory, within the major city of Boston and surrounded by coastal resources and watersheds."

## Points for the reviewer (look here first)

1. **bu-ssw (rule 7).** The school lists campuses in Boston, Worcester, Bedford, West Barnstable (Cape Cod) and Fall River. The About page says "programs across two campuses and online". No page uses "main", "home" or "headquarters".
   - The line rests on the Contact & Visit sentence that the School itself "is centrally located … in Boston". Every other location is introduced as "the BUSSW … Campus" at a host college.
   - Read, not cited: At a Glance calls those sites the "Off-Campus" MSW program, and the Worcester Hybrid an "off-campus/online part-time format".
   - The page's Student Services list separates the "On-Campus (Boston -Charles River) Program" from the "Off-Campus & Worcester Hybrid Program".
   - The administrative offices' main phone is the Boston campus number.
   - If this is not enough under rule 7, hold.
2. **umass-boston-school-for-environment.** The evidence is a sentence, not an address block. The School's own Contact Us block gives only a room in the Integrated Sciences Complex.
   - The Institutes, Centers & Facilities page lists centers "Based in Gloucester MA" and "Based in Provincetown MA" and the Nantucket Field Station (a facility). I treated these as research sites, not a second home.
   - Decide whether "Our campus … within the major city of Boston" on the School's own page meets rules 2 and 4.
3. **umass-boston-physics.** The street line (100 Morrissey Blvd.) is UMass Boston's single campus-wide street, the same as the university footer. The block names the department and its room, and gives a city line.
   - No UMass Boston page read labels that line a mailing address. Contrast BC's 140 Commonwealth Avenue, where sibling pages labelled it "Mailing Address".
   - The ZIP+4 form is postal in style but unlabelled.
4. **bu-sph-hlpm.** The street line equals the SPH footer street (715 Albany Street). The block is the department's own: its page path, Related menu and wing code. This is the same pattern as batch 95's accepted bu-sph-envhealth and bu-sph-epi. There is no department email in the block.
5. **bu-sph-globalhealth.** The block doesn't repeat the department name. It is tied to the unit by its page path, its Related menu and the department's own email (as with the accepted bu-sph-biostatistics). Its street differs from the school footer.
6. **bu-ece.** The cited page is the lead URL. It is not linked from the department home page as fetched, but it sits on the department's own path, under its section menu.
   - The ENG Offices & Leadership page gives the same street (8 St. Mary’s St.) for ECE, without a city. This corroborates the street only.

## Holds (14; reasons with URLs in held.json)

- **Street but no city (3): bu-me, bu-mse, bu-se.** The ENG Offices & Leadership page (https://www.bu.edu/eng/about-eng/engineering-offices-leadership/) names each unit with a street line and room:
  - Mechanical Engineering: "110 Cummington St."
  - Materials Science & Engineering: "15 St. Mary’s St."
  - Systems Engineering: "15 St. Mary’s St."

  None of the three has a city line; the only city line is the College of Engineering footer. The units' own Contact pages (MSE, SE) list people and emails only, and ME links no contact page.

  **Next lead:** an owner decision on "street line on a parent page that names the unit, city only in the same page's college footer" would settle these three (all would be Boston).
- **Questrom (5): is, mo, mppl, otm, si.** The department pages have no contact, about or visit link. Questrom Contact Us lists administrative offices only, and Academic Departments gives no location. Only the school footer has an address.
- **UMass Boston, building or room only (5): biochemistry, biology, chemistry, engineering, mathematics.**
  - Unit blocks give a building or room. Faculty & Staff and one more own page each give nothing more.
  - CSM parent pages name no department with a location.
  - Biochemistry's page describes a program run by Biology and Chemistry, and its contact is one person's office.
  - Mathematics' page mentions past moves (Park Square, Columbia Point), not a current location statement.
- **umass-boston-mccormack (1).** No contact block or contact page; only event room codes. Academics, Research and Student Success pages have no location.

## Needs browser rendering

None. Every page read was server-rendered HTML.

## Hosts that refused

None.

## Unreviewed lead from another run

- bu-ece: https://www.bu.edu/eng/academics/departments-and-divisions/electrical-and-computer-engineering/people/contact/. Fetched (HTTP 200, no redirect). It carries the department's own Contact Us block (8 Saint Mary’s Street, Boston, MA 02215) and is used as this line's evidence.

## Sources

**new-sources.json:** six entries, ids `unit-page-<record_id>-<page>`, source_type `official_organization_page`, checked_on 2026-12-20, with the brief's reuse line.
- No id collides with dataset/sources.json or with another batch's new-sources file.
- No URL is registered in either (scheme, `www.` and trailing slash normalised).

**reused-sources.json:** `{}`. No cited URL is in dataset/sources.json. Two related records already have other URLs registered, and neither is cited here:
- bu-ssw's homepage is `org-home-bu-ssw`.
- umass-boston-school-for-environment's Research page is `org-page-umass-boston-school-for-environment-research`.
