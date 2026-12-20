# Batch 99: lab headquarters_area, second pass (proposer notes)

**11 proposals and 52 holds, covering all 63 targets** (labs held in batch 58: MIT incl. 23 Media Lab groups, MGH Wellman Center labs, mol.bio faculty profiles, GitHub Pages sites and others). Base `8b9b1aba3ef9ed963147ef97769ce37dddd2df6c`. At that base every proposed record has `headquarters_area.value` all null, no evidence, and `field_status.headquarters_area` = `not_researched`. `current_value` copies the record's value object exactly (`{"city": null, "region": null, "country_code": null}`, batch 58 form). I did not change git state.

Proposed values: Boston 8, Cambridge 3 (all region "Massachusetts", country_code "US"). No geocoder lines (`extra-evidence.json` is `{}`).

Dates: fetches ran 2026-12-20 03:05–03:17 UTC, which is the evening of 2026-12-19 in Boston (EST). `release_or_version` carries the real UTC timestamp; `accessed_on` and `checked_on` are 2026-12-19, as the brief says.

## Read first (reviewer)

1. **Three proposals with a weaker tie. Please judge each one.**
   - **mass-general-brigham-ruvkun-lab:** the footer of the lab's own site does not repeat the lab's name. The page-top block is the lab head's contact entry.
   - **mit-media-lab-conformable-decoders:** the group's Contact page has an "Inquiries" block (an administrative contact) that names the Media Lab but not the group.
   - **northeastern-university-ubiquitous-computing-for-health-and-well-being-lab:** the city appears only in the footer greeting "Hello from Boston." The next line, where the lab says where it is, gives a street but no city.

   Reject any of the three that you think falls short. The other eight are address blocks or location sentences that name the lab, on the lab's own site or on a page linked from it.
2. **harvard-university-khalil-lab:** the cited URL is `f_contact.html`, the frame that the lab's home page loads as its "CONTACT" box (`<iframe src="f_contact.html">`). That is why batch 58 did not see it. The postal locality is Allston, which becomes Boston under owner rule 5. The entry is the lab head's contact in the lab's contact box, not a CV or biography.
3. **mass-general-brigham-lee-lab is held only because of the URL scheme.** The lab's own home page (http://www.x-inactivation-lee-lab.org/) has a block labelled "Laboratory of" the lab head. The block gives the city line "Boston, MA 02114 USA" and ends "Copyright 2018 | Lee Lab". However, https fails with a TLS handshake error (tried twice, 10 s apart), and the proposal schema accepts only https URLs. The owner should decide whether to allow an http source.
4. **mass-general-brigham-kim-lab:** the site is titled "The Kim Lab @ MIT" and links to MIT Biology, but the record id names Mass General Brigham. No city could be read (the page text is images), so I held it without a "conflict:" prefix. The host link may need checking.
5. **massachusetts-general-hospital-yun-lab:** the lab's own Location page says the lab has two locations, one in Boston (MGH) and one in Cambridge, with neither marked as the main one. Held under rule 7.
6. The **mol.bio faculty profiles** carry the department's standard contact block, which is identical on every profile, so none was used. The four mol.bio proposals cite the lab's own website, linked from the profile as "Website".

## Rules applied

- City is where the lab physically sits, taken from an address block or location sentence on the lab's own site that is visibly tied to the lab (its name, email, copyright line, or a location label). Host footers and general contact pages that do not name the lab were not used. That rules out the Wellman Center Contact page, the MIT identity footer, the MIT Sloan "Find Us" footer, the Boston Children's and UMass Boston footers, and the mol.bio department block.
- Lab sites reached from a host page: when `website_url` is a host page (a Wellman Center lab page, a mol.bio profile, a Media Lab group page), I followed its link to the lab's own website ("Group Website", "Website", "For more information, please visit …") and read up to five pages from that site's navigation: Contact, About, People/Team, Join/Positions, Location. Media Lab groups: I read the overview page once. Where it links a group website, I read that site's home and contact pages; otherwise I held with "no group-level location".
- Institution without a city is held: Koch Institute at MIT, MIT's Morningside Academy for Design, Northeastern University, MGH Cancer Center, UMass Boston.
- Two cities with none marked main is held (Yun lab). For Xavier lab, "at the Massachusetts General Hospital and Broad Institute" names two institutions and no city, so it is held.
- City or state stated only in the lab head's biography is held (Climate Dynamics Lab).
- Allston becomes Boston (owner rule 5). No postal locality needed the geocoder. Every ZIP matches its city.
- State derived from another record once: UbiWell. The page names Boston, and its footer names Northeastern University, whose record gives Boston, Massachusetts. This is stated in `evidence_summary`.
- Street addresses appear only in locators, as institutional street and city lines. Rooms, floors, suites, building codes, phones, emails and people's names are left out. Lab names that contain a surname (Nadkarni Lab, Hasan Laboratory, Ruvkun Lab, Diaz Cuadros Laboratory, Orefice Lab, Tearney Lab) are kept as the lab's own name. Evidence summaries and ambiguity notes carry no street.

## Fetch log summary

- Method: `curl -L` GET with a generic desktop Chrome User-Agent plus Accept and Accept-Language headers. No contact details were in any header. Requests went one at a time, at least 1.2 s apart (`tools/fetch.py` enforced the gap and a 6-page cap per lab). No browser was used. Not fetched: sec.gov, www.broadinstitute.org, aizenberglab.seas.harvard.edu, shakhnovich.faculty.chemistry.harvard.edu.
- **129 page requests**, 2026-12-20T03:05:22Z to 03:16:59Z. At most 4 requests per lab.
  - 122 returned HTTP 200.
  - 2 returned HTTP 521 from mol.bio (faculty/3217 and faculty/271). Each was retried once 18–20 s later and returned 200.
  - 1 returned HTTP 404: https://molbio.mgh.harvard.edu/sadreyevweb/, the Sadreyev profile's "Website" link.
  - 4 got no response:
    - DNS failure on https://opera-beta.media.mit.edu/ (Opera of the Future "Group Website") and https://octresearch.org/ (Bouma "Group Website"). These were not retried, because they are not 5xx or TLS errors.
    - TLS handshake failure, twice, on https://www.x-inactivation-lee-lab.org/ (Lee lab; the http copy returned 200).
- **Refusals: none.** No 403, 429, bot-check page, CAPTCHA or login wall. The fetcher flagged "captcha" on several Weebly, Wix and Squarespace pages; each was only a reCAPTCHA script or setting in a normal page. The UMass Boston page contains a hidden "honeypot link" to an outside API host; I did not follow it.
- Redirects, all to the same lab site unless noted:
  - The record's ubiwell.github.io redirects to ubiwell.io, the lab's own domain.
  - nadkarnilab, resenv and conformabledecoders go from http to https.
  - The Cuenca `website_url` has its path shortened.
  - www.leoriella.com drops the www.
  - The neu-autonomy team page gains a trailing slash.
  - The biomech and molecular "Group Website" links redirect back to the Media Lab group overview pages.
- Requests per host:
  - www.media.mit.edu 24, wellman.massgeneral.org 13, mol.bio 8, mitsloan.mit.edu 5.
  - 3 each: yefee.github.io, www.x-inactivation-lee-lab.org, www.wrelab.science, www.thejoneslaboratory.com, www.pagelab.wi.mit.edu, selfassemblylab.mit.edu, research.childrenshospital.org, neu-autonomy.github.io, elia-lab.org.
  - All other hosts 1–2 each.
- Scratch: `<scratch>/prop-99/`
  - `pages/` holds the bodies, with response headers in `*.hdr`.
  - `fetchlog.tsv` has the columns listed in `fetchlog.columns.txt`: UTC time, record id, URL, status, final URL, redirect count, sha256 prefix, saved file, curl error.
  - `tools/` holds the fetcher, the stdlib HTML text extractor and the build script.
- A script checked every double-quoted phrase in each locator against the saved page text (whitespace-normalised), and all were found. Each `release_or_version` timestamp and sha256 prefix matches the fetch log. `scripts/check_proposals.py` passes: 11 lines.

## Geocoder log

None. No proposed line needed it: Boston and Cambridge are municipalities, Allston is handled by rule 5, and no ZIP disagrees with its city. `prop-99/geo/geolog.tsv` has only a header.

## Per-line address block used

- **massachusetts-general-hospital-tearney-lab** → Boston. https://www.tearneylab.org/ (lab site linked from the Wellman lab page as "Group Website"). Home page address block headed "The Tearney Lab" / "Massachusetts General Hospital": street "55 Fruit Street", city line "Boston, MA 02114". The Wellman Center Contact page (Boston, Somerville, Charlestown) was not used.
- **massachusetts-general-hospital-nadkarni-lab** → Boston. https://nadkarnilab.mgh.harvard.edu/ (linked from the Wellman lab page). Sentence "Our laboratory is located at the Wellman Center for Photomedicine at Massachusetts General Hospital, Harvard Medical School.", plus footer block "NADKARNI LAB" with "40 Blossom St, Boston, MA 02114".
- **massachusetts-general-hospital-hasan-lab** → Boston. https://hasanlab.mgh.harvard.edu/contact-us-2/ (the lab site's "Contact Us"). Block "Our office location": "40 Blossom Street, Boston, MA 02114", with the lab's shared email and the footer "© 2026 THE HASAN LABORATORY".
- **mass-general-brigham-orefice-lab** → Boston. https://www.oreficelab.org/contact-us. Block "Orefice Lab" / "DEPARTMENT OF MOLECULAR BIOLOGY, MGH": "185 Cambridge Street", "Boston, Ma 02114".
- **mass-general-brigham-diaz-cuadros-lab** → Boston. https://www.diazcuadroslab.org/contact. Block "Diaz Cuadros Laboratory" / "Department of Molecular Biology, Massachusetts General Hospital": "185 Cambridge St.", "Boston, MA 02114".
- **mass-general-brigham-ruvkun-lab** → Boston (flagged). https://www.ruvkun.hms.harvard.edu/. Site footer: "185 Cambridge Street", "Boston, MA 02114". The page-top lab-head block gives "Department of Molecular Biology, Massachusetts General Hospital" and "185 Cambridge Street, Boston, MA 02114".
- **harvard-university-khalil-lab** → Boston. https://khalillab.github.io/f_contact.html, the home page's CONTACT frame: "Harvard University", "Harvard Science & Engineering Complex", "150 Western Ave", "Allston, MA 02134".
- **northeastern-university-ubiquitous-computing-for-health-and-well-being-lab** → Boston (flagged). https://ubiwell.github.io/, which redirects to https://ubiwell.io/. Footer: "Hello from Boston.", then a sentence beginning "We are located on the" and ending "of 216 Mass Ave."; the footer links name Northeastern University. The state comes from the northeastern-university record.
- **mit-sloan-behavioral-lab** → Cambridge. https://mitsloan.mit.edu/centers-initiatives/behavioral-research-lab/participants (the lab's "For Participants" page, Directions section). Sentence beginning "The BRL is located at 400 Main Street (MIT Building E19)" and ending "Cambridge, MA 02142.". The school-wide footer was not used.
- **mit-media-lab-constructive-communication** → Cambridge. https://www.ccc.mit.edu/contact/ (the group's own site, the "Group Website" on its Media Lab page). Block "Location:": "MIT Media Lab, CCC", "75 Amherst Street, E14/E15", "Cambridge, MA 02139-4307 USA".
- **mit-media-lab-conformable-decoders** → Cambridge (flagged). https://conformabledecoders.media.mit.edu/contact.html (the "Group Website" Contact page). "Inquiries" block: "MIT Media Lab", "Massachusetts Institute of Technology", "20 Ames Street", "Cambridge, MA 02142". The "Press" block, which is the Media Lab press office, was not used.

## Needs browser rendering (3)

- mit-dusp-civic-data-design: https://civicdatadesignlab.mit.edu/
- mit-dusp-data-feminism: https://dataplusfeminism.mit.edu/
- mit-media-lab-responsive-environments: http://resenv.media.mit.edu/, the group website linked from the Media Lab overview. It redirects to https and its sections are filled in by JavaScript.

## Sources

**new-sources.json:** 10 entries, ids `lab-page-<record_id>-<page>` (home, contact or participants). source_type is `official_organization_page`, checked_on is 2026-12-19, and the reuse line is the one in the brief. I checked them against dataset/sources.json and the other 2026-12-18 batches' new-sources (scheme, `www.` and trailing slash normalised): no id, title or URL collides.

**reused-sources.json:** 1 entry.
- `org-page-northeastern-university-ubiquitous-computing-for-health-and-well-being-lab-home` (https://ubiwell.github.io/)
  - Current reuse line: "Name, link and a short paraphrased self-description (homepage opening paragraph) only; no other page text."
  - That does not cover a city or state. Suggested widening: "Name, link, a short paraphrased self-description (homepage opening paragraph), and the lab's city and state from the location statement named in the locator (street address kept only as location evidence); no other page text."

The geocoder was not used, so it is not listed.

## Holds (52; reasons in held.json)

- **Media Lab groups (21).**
  - No group website and no group-level location (12): affective-computing, camera-culture, city-science, critical-matter, cyborg-psychology, fluid-interfaces, future-sketches, lifelong-kindergarten, personal-robots, signal-kinetics, social-algorithms, viral-communications.
  - "Group Website" redirects back to the Media Lab overview (2): biomechatronics, molecular-machines.
  - Group site read, but no address on it (3): nano-cybernetic-biotrek, tangible-media, sculpting-evolution.
  - Group website does not resolve: opera-of-the-future.
  - Only off-site link is the group head's personal page: multisensory-intelligence.
  - Only place names are event locations: space-enabled.
  - Needs browser rendering: responsive-environments.
- **Wellman Center labs (7).**
  - Anderson, Redmond, Tsao, Vakoc and Wu: the lab page has no address and no lab website link, and the center Contact page does not name the lab (it lists center sites in two municipalities).
  - Bouma: its group website (octresearch.org) does not resolve.
  - Yun: two cities.
- **mol.bio labs (3).** Lee: the lab site is http only. Sadreyev: the lab website link returns 404. Xavier: two institutions, no city.
- **Institution without a city (7):** mit-jones-lab-at-mit (Koch Institute), mit-arch-self-assembly-lab (Morningside Academy for Design), mass-general-brigham-elia-lab (MGH CCR), northeastern-university-autonomy-and-intelligence-laboratory, northeastern-university-interact-animal-lab, northeastern-university-water-resources-ecohydrology-lab (also mentions Nahant for a postdoc and two possible departments), umass-boston-ssl ("UMass Boston" with no city line).
- **Host footer only (4):** mit-dusp-political-economy-lab and mit-lmp (MIT identity footer), mit-sloan-cryptoeconomics (MIT Sloan footer), mass-general-brigham-cuenca-lab (Boston Children's footer).
- **No location on the pages read (8):** mass-general-brigham-kim-lab (text in images), mass-general-brigham-neuroscience-statistics-research-lab, mass-general-brigham-stott-lab, mass-general-brigham-riella-lab, mit-arch-design-intelligence, whitehead-institute-for-biomedical-research-page-lab, northeastern-university-slavov-laboratory, northeastern-university-climate-dynamics-lab (city only in the lab head's biography).
- **Needs browser rendering (2, besides responsive-environments above):** mit-dusp-civic-data-design, mit-dusp-data-feminism.
- Tally: 21 + 7 + 3 + 7 + 4 + 8 + 2 = 52.
- **Leads for a later pass:**
  - An https-capable copy of the Lee lab block, or an owner decision on http sources.
  - Browser rendering for the three needs-browser sites.
  - Whether the Kim lab record's host is right.
  - Whether the Bouma and Opera of the Future group websites come back.
