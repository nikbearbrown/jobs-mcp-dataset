# Review notes: batch 58, lab headquarters_area from lab web pages

Reviewer: independent reviewer, 2026-12-18 (EST). I fetched every cited page myself. I did not open the proposer's scratchpad. held.json was not reviewed.

## Summary

**310 accepted, 1 conflict, 2 needs_more_evidence, 0 rejected** (313 lines).

All 313 cited pages loaded (HTTP 200). Each page is on the record's own `website_url` host, or on the site that URL redirects to. A script, ignoring whitespace, found every quoted phrase in the proposals' locators and every `checked_locator` quote on its page. Every target field is still null and `not_researched` at HEAD 8d63ba2. Every URL matches exactly one source entry.

Not accepted:
- **Line 40, dana-farber-cancer-institute-alec-kimmelman-lab: conflict.** The lab's own site places the lab at NYU Langone in New York and never mentions Dana-Farber. The record id and host link still say Dana-Farber. Fix the host link, or retire the record, before giving this record a New York headquarters.
- **Line 217, northeastern-university-civic-a-i-lab: needs_more_evidence.** The only city on the page is in the Khoury College footer template, which shows the college's building address, main phone number and TTY line. The lab's own text names no city.
- **Line 219, northeastern-university-day-laboratory: needs_more_evidence.** The only city is Northeastern's standard footer line: the university address and main phone number. This is easy to fix: the lab's own contact page gives a Boston office address (details below).

Before applying the accepted lines:
1. **Widen the reuse line of the 43 existing source entries these lines reuse** (section 5). Those lines currently cover only host affiliation or the organization name, not a location.
2. **Line 245 (Moore Bone Lab): trim the locator.** It quotes a room number ("Lab Room …"), which breaks the batch's own reuse line ("no street address, room, phone"). The `checked_locator` in verdicts.jsonl omits it.
3. **Line 161 (Kozberg Lab): correct the ambiguity note.** The page writes "Charlestown, MA 02029" (a ZIP typo), but the note says it reads 02129. The proposed value, Boston, is unaffected.

No proposal or new-sources entry contains a street address, phone number, email address or person's name, apart from the room number in line 245 (checked by script).

## 1. How I fetched

- **Tools:** `curl` GET with a generic desktop Chrome User-Agent string (no contact details) and `Accept`/`Accept-Language` headers. Redirects were followed; I fetched one page at a time and slept 0.6 s between fetches. I read the pages with `python3 -I` (a stdlib HTML parser plus regex) and did not use a browser.
- **Main run:** 313 cited URLs, 04:15:07 to 04:21:37 EST. All returned HTTP 200.
  - 6 pages arrived through a redirect on the same site: lines 58, 73, 135, 141, 268 and 300.
  - I found no bot-challenge pages, no sgcaptcha, and no 403 or 429 responses. Lines 168 and 203 include Cloudflare's passive JavaScript snippet but served full content.
- **Redirect checks:** 8 GETs at 04:22 EST, on record `website_url`s whose host differs from the cited URL's host. All redirect to the cited site: kahnelabharvard.com → kahnelab.chemistry.harvard.edu, web.northeastern.edu/munoz → munoz.sites.northeastern.edu, gabuzdalab/frazierlab.dana-farber.org → labs.dana-farber.org/…, plus four www/no-www hops.
- **Two extra pages:** at 04:23 EST, https://www.boston.gov/neighborhood/charlestown (200) and https://daylab.northeastern.edu/contact/ (200).
- **Not fetched:** sec.gov.
- **Scratch files:** <scratch>/reviewer-58/ (pages/, meta.tsv, redirects.txt, extra/, tools/).

## 2. Counts by verdict

| verdict | lines |
|---|---|
| accepted | 310 |
| conflict | 1 (line 40) |
| needs_more_evidence | 2 (lines 217, 219) |
| rejected | 0 |

Accepted values by city:
- Boston: 245. This includes the 21 Charlestown lines.
- Cambridge: 53
- Nahant: 6
- Medford: 2
- Brookline, Somerville, Lexington and Burlington: 1 each

Every value uses the full state name "Massachusetts" and country code "US". The conflict line is New York, New York, US.

## 3. Non-accepted lines

**Line 40: dana-farber-cancer-institute-alec-kimmelman-lab (conflict)**
- Cited page: https://www.thekimmelmanlab.org/contact-us.html, which is the record's `website_url` site.
- The page has a location banner: "THE KIMMELMAN LAB IS LOCATED IN THE SMILOW RESEARCH BUILDING AT THE PERLMUTTER CANCER CENTER, NYU LANGONE HEALTH IN NYC". Its contact block ends "New York, NY 10016".
- New York is right for the lab this site describes. But the record id and `host_organization_id` (source research-jobs-labs) make it a Dana-Farber lab, and the page never mentions Dana-Farber. The lab has evidently moved, so the host link, or the record itself, is stale.
- Applying New York now would leave a Dana-Farber-hosted record headquartered in New York City and hide that problem.
- Fix: decide the host first. Either re-host the record to NYU Langone or retire it. After that, this source supports New York, New York, US as proposed.

**Line 217: northeastern-university-civic-a-i-lab (needs_more_evidence)**
- The only city on https://civicai.khoury.northeastern.edu/ is in the footer "Contact" block: the Khoury College building address, the college's main phone number and its TTY line. That is the host school's site-wide footer template, not a lab-written address.
- The lab's own text says only that it is "a research laboratory in Northeastern University's Khoury College of Computer Science". That names no city, and Khoury has campuses outside Boston.
- Boston is likely, but the page does not show it for the lab. The site has no contact or about page in its menu, so a lab-specific statement is needed from elsewhere.

**Line 219: northeastern-university-day-laboratory (needs_more_evidence)**
- On the cited home page, https://daylab.northeastern.edu/, the only location is a footer line ending "Boston, Massachusetts 02115". It is Northeastern's boilerplate (the university address and main phone number, the same as the university's own footer) and appears on every page. It is not a lab address.
- Fix: re-cite https://daylab.northeastern.edu/contact/ (fetched 04:23 EST, HTTP 200). Its "Office Address" is in the Mugar Life Sciences Building and ends "Boston, MA 02115". Register that URL and the line can be accepted as Boston.

## 4. Flagged cases

**Kimmelman lab (line 40):** conflict, as described above.

**Labs whose only address is the Broad Institute (all accepted as Cambridge):**
- Line 124, Sellers: Dana-Farber host. The contact page gives only "The Broad Institute … Cambridge, MA 02142", and the lab email is on broadinstitute.org.
- Line 258, Chen: Harvard host. The page says "Broad Institute of MIT and Harvard … Cambridge, MA, 02142".
- Line 265, Liu group: Harvard host. Cambridge, MA 02142.
- Line 274, Bhattacharyya: MGB host. A block headed "Bhattacharyya lab" gives the Broad address. MGH appears only as an affiliation.
- Line 306, Choudhary: MGB host. The lab-head block lists a Brigham renal-division affiliation, but its only street address is the Broad.

In each case the lab's own page gives the Broad as its address, so the lab sits in Cambridge. `host_organization_id` is a separate relation and is not contradicted; none of these pages says the lab has left its host.

Line 304 (Raychaudhuri) is the opposite case. The site is on a broadinstitute.org host, but the lab block gives a Boston address, and Boston was proposed and accepted.

**Two sites:**
- Both sites in the same city:
  - Line 123, Shih: Dana-Farber and Wyss Institute sites, both Boston. The page title also says "Boston, MA".
  - Line 130, Gaab: "Cambridge Lab" and "Neuroimaging Lab", both Cambridge.
  - Line 275, BioTranslation: "Lab 1" and "Lab 2", both Boston.
  - Line 180, Solt: the lab at the Navy Yard (Charlestown) and the department address in Boston, both Boston.
  - Lines 45 and 212 each give a separate office and lab address, both in Boston.
- Sites in different cities:
  - Line 157, Yang: a "Laboratory" entry in Cambridge and a "Clinic" entry in Boston. The laboratory entry is the lab, so Cambridge is accepted. The written ZIP, 02138, is probably a slip for 02139; the city is unaffected.

**Footer address of the lab's home school:** I counted such an address only when it is tied to the lab on the lab's own site: next to the lab's name, email, copyright line or room. A host-institution boilerplate footer repeated across the institution's sites does not count on its own.
- Accepted:
  - Line 129, Child-Centered AI Lab: the custom footer has the lab name, "Email the lab" and the Harvard Graduate School of Education address.
  - Line 131, Government Performance Lab: the footer address block carries the lab's own email address.
  - Line 141, Growth Lab: the footer carries the lab's own email address.
  - Line 246, SecLab: the Northeastern street address sits directly under "© 2011-2026 NEU SecLab".
  - Lines 37, 136 and 248 are contact blocks on the lab's site, not template footers.
- Needs more evidence: line 217 (Khoury template footer) and line 219 (Northeastern boilerplate).
- Other footers that look template-like were checked and are lab-specific:
  - research.bidmc.org "Find Us" blocks and *.bwh.harvard.edu footers: each lab's text differs, with lab names, rooms and divisions.
  - hscrb.harvard.edu lab pages: the cited "Contact Information" block is lab-specific and sits above the department's multi-site footer.
  - Line 279 (hsph.harvard.edu): a lab "Location" block separate from the school footer.

**Nahant labs (lines 216, 221, 224, 225, 237, 242): all accepted.**
- Nahant is a town (a municipality), and the Marine Science Center is Northeastern's Nahant campus.
- Lines 221, 225 and 237 use a contact block headed by the lab head, on the lab's own contact page.
- Line 224: the sentence "The Grabowski Lab is located at the Marine Science Center in Nahant, Massachusetts." is on the cited /contact-us/ page, whose title is "Prospective Students and Current Opportunities".
- Line 242, sustainability-science-lab: the page also gives a School of Public Policy & Urban Affairs address in Boston, MA 02120, which is the lab head's school office. But the lab is placed in Nahant three times:
  - the sentence "We are located in the Marine Science Center (MSC) at historic East Point in Nahant, Massachusetts."
  - the block "Sustainability Science Lab / Marine Science Center", ending "Nahant, MA, USA 01908"
  - "Visit the lab: Nahant Campus"

**Ondrechen group (line 234): accepted.**
- The page says the group "is based in the Department of Chemistry and Chemical Biology at Northeastern University in Boston, USA." It names no state anywhere.
- Massachusetts follows safely from "Northeastern University in Boston", and the dataset's own host record (northeastern-university, from IPEDS) already has Boston, Massachusetts, US. This is the same kind of derivation batch 55 accepted for London → England.
- The derivation is stated in the reason.

**Charlestown → Boston (21 lines, all accepted):**
- Lines: 143, 153, 161, 166, 168, 170, 173, 178, 180, 184, 189, 195, 196, 272, 283, 284, 286, 288, 295, 298, 307.
- boston.gov (fetched 04:23 EST) describes Charlestown as a neighbourhood "on the north side of the City" and lists the Charlestown Navy Yard among its landmarks. Charlestown is therefore a neighbourhood of the City of Boston, not a separate municipality, and the batch 55 convention gives Boston.
- The batch itself corroborates this. Six labs at the same Navy Yard campus write their address as "Boston, MA 02129" (line 147 writes "Boston, MA. 02129"): lines 145, 147, 171, 177, 290 and 301. Lines 177 and 276 say the lab is in "the Charlestown neighborhood of Boston".
- Line 161's page has ZIP 02029 (see "Before applying", item 3).

**Other points checked (all accepted):**
- Separate municipalities, each correctly not mapped to Boston:
  - Line 30: Brookline, MA 02446
  - Line 174: Somerville, MA 02145
  - Line 207: Lexington, MA 02421-6426
  - Line 233: Burlington, MA 01803 (Northeastern's Burlington campus)
  - Lines 251 and 252: Medford, MA 02155
- Line 205, J-WEL: the page says "J-WEL is now part of the Abdul Latif Jameel Poverty Action Lab (J-PAL) at MIT". The contact block is J-PAL's, in Cambridge either way.
- Line 203, MIT-IBM: the address block under the "MIT x IBM Research" logos is the lab's own (IBM Research, Cambridge, MA, 02141).
- Line 303, Rodig: the record's own `website_url` is the Center for Immuno-Oncology Tissue Biomarker Laboratory, a core lab the PI directs. Its only address is Dana-Farber, Boston, and the PI line says BWH, so the value is Boston either way. The record conflates the PI's lab with this core lab; that is worth a separate look.
- Line 227, Lazer: the page has a "LOCATE US" modal with obvious template filler: San Carlos, California, a dummy phone number and a dummy email address. The block headed "Lazer Lab" / "Northeastern University" gives Boston, MA 02115. Accepted. The lab may want to know about the filler.
- Line 142, Allan: the site is shared by two allied labs (Madsen and Allan). The address covers both.
- ZIP oddities that do not affect the city:
  - Line 36: 02121
  - Line 100: "0221"
  - Line 151: 02113
  - Line 256: the faculty assistant line reads 02128
  - Line 312: the lab footer gives a Tech Square address, not the Ragon address used in lines 310, 311 and 313; still Cambridge
- Lines 199, 203 and 207 (mit-csail, mit-ibm-lab, mit-lincoln-lab): these records changed after base 871f073; commit 8bf6275 added Wikidata external_ids. `headquarters_area` did not change.

## 5. Source registration

- **Every line's URL matches exactly one entry** across dataset/sources.json and new-sources.json:
  - 270 lines match a `lab-loc-*` entry in new-sources.json.
  - 43 lines match an existing entry in dataset/sources.json.
- **No new-sources entry duplicates a registered URL.** I checked exact matches and matches after normalizing scheme, `www.` and trailing slash. No new id collides with an existing id.
- **All 270 new-sources entries are used,** by one line each. They all have the same fields: title, url, source_type `official_organization_page`, checked_on 2026-12-18, and the reuse line "Lab location city and state only; no street address, room, phone or other page text."
  - 30 ids are cut off at 60 characters, so they do not equal `lab-loc-<record_id>` exactly. They are still unique and unambiguous.
- **Problem (fix before applying): reuse lines too narrow for 43 reused entries.**
  - Lines: 129, 132, 133, 135, 137, 138, 140, 142, 144, 145, 148, 149, 152, 153, 155, 157, 158, 160, 162, 164, 165, 166, 167, 168, 170, 171, 172, 175, 176, 177, 178, 179, 180, 181, 182, 184, 186, 188, 191, 192, 193, 194, 204.
  - The `lab-site-*` / `lab-page-*` entries were registered for the host-organization batches. Their reuse line reads "Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; no other page text [, contact details] or media."
  - `org-id-check-mit-jwafs` (line 204) reads "Official organization or campus name and website only."
  - None of these covers a city or state. Widen each one, as batch 55 did for Synthium, for example by appending "; lab location city and state (no street, room or phone)".
- **Line 219:** re-citing the Day Lab contact page needs a new entry, for example `lab-loc-northeastern-university-day-laboratory` repointed to https://daylab.northeastern.edu/contact/.

## 6. Conventions I suggest

1. **Neighbourhood takes its city's name; postal spelling does not matter.** Write "Charlestown, MA 02129", including the MGH and Spaulding Navy Yard campuses, as Boston, Massachusetts. Brookline, Somerville, Cambridge, Medford, Nahant, Lexington and Burlington are separate municipalities and keep their names. A postal place that is not a municipality (Chestnut Hill, Devens, North Grafton) still needs more evidence.
2. **Footer test.** An address in a footer or contact block on the lab's own site counts when it is visibly tied to the lab: the lab's name, email, copyright line or room. A host institution's boilerplate (school or university address with the main switchboard or TTY, repeated across the institution's sites) does not count on its own, even when it appears on the lab's site.
3. **The lab's own address beats the host's address.** headquarters_area is where the lab sits: the Broad, Wyss, Boston Children's, Ragon or Spaulding when the lab's own page says so, whatever `host_organization_id` says.
   - Exception: if the lab's own site places it at a different institution in another city and never mentions the recorded host (Kimmelman), mark it conflict until the host is fixed.
4. **Deriving the state is allowed** when the page names the city and an institution whose dataset record already gives that city and state (Ondrechen → northeastern-university). Say so in the evidence. This matches batch 55's London → England.
5. **When a page gives several addresses, prefer the one labelled as the lab** ("Lab Location", "Laboratory", "Lab Address") over mailing, shipping, giving or clinic addresses. ZIP typos do not matter because only the city is taken.

## Files

- review/batches/2026-12-18/58-lab-headquarters-area/verdicts.jsonl: 313 lines, same order as proposals.jsonl.
- review/batches/2026-12-18/58-lab-headquarters-area/review-notes.md: this file.
