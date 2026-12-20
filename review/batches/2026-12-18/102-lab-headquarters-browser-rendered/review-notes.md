# Review notes: batch 102, lab headquarters_area from browser-rendered pages

Independent reviewer, 2026-12-19 US Eastern (2026-12-20 UTC). Brief: `<scratch>/work/lab-hq-pass2-review-brief.md`, with the batch's difference that these pages were reopened in the desktop app's built-in browser. Base `8b9b1aba3ef9ed963147ef97769ce37dddd2df6c` (repository HEAD at review time). Scratch: `<scratch>/reviewer-102/`.

**Result: 2 accepted, 0 rejected, 0 needs_more_evidence, 0 conflict. The one hold is right.**

## Method

- Read the batch files, the proposer brief's acceptance and fetching rules, and each record at the base commit (`git show`, no state change).
- Fetched each named URL once with `curl -L` and a generic desktop browser User-Agent (no contact details in headers), 2 s apart, to see what the served HTML holds.
- Reopened the pages in the built-in browser (my own tab, tab-1), in this order: the Civic Data Design Lab Menu page, its Contact page, the Data + Feminism Lab home page, and the Responsive Environments site (home, then its in-page #People and #Courses sections). Rendered text was read with `get_page_text`, `find` and `javascript_tool` (reading `document.body.innerText` and `textContent` only). No other page was opened. No login wall, CAPTCHA, rate limit or access denial was met.
- Ran one confirmatory Census geocoder query for the Civic Data Design Lab street line (not required; the city agrees with the ZIP).
- Checked `dataset/sources.json` at the base for URL and id collisions (scheme, `www.` and trailing slash normalised) and title uniqueness.
- `python3 scripts/check_proposals.py` on proposals.jsonl: "2 candidate lines pass format checks."

## Fetch log

curl (served HTML):

| UTC | URL | status | final URL | sha256 prefix | bytes | served text |
|---|---|---|---|---|---|---|
| 2026-12-20T03:25:34Z | https://civicdatadesignlab.mit.edu/contact | 200 | same | 39b33aa3d544 | 218972 | the full Contact block is present |
| 2026-12-20T03:25:36Z | https://dataplusfeminism.mit.edu/ | 200 | same | 19a2e1630a83 | 2788 | script shell: "You need to enable JavaScript to run this app." |
| 2026-12-20T03:25:38Z | https://resenv.media.mit.edu/ | 200 | same | 642fd761621c | 5738 | nav, one-line description, "MIT Media Lab © 2020"; no location |

Built-in browser (rendered; no hash kept, the rendered text of each block is saved in `reviewer-102/rendered-blocks.txt`):

| UTC opened | URL | section read |
|---|---|---|
| 2026-12-20T03:26:03Z | https://civicdatadesignlab.mit.edu/Menu | the menu list: ALL PROJECTS, PUBLICATIONS, NEWS, ABOUT THE LAB, TEAM, HIRING, CONTACT (href `contact`), ACCESSIBILITY |
| 2026-12-20T03:26:09Z | https://civicdatadesignlab.mit.edu/contact | the block under the H1 "Contact" (rendered upper-case) that begins with bold "Civic Data Design Lab" |
| 2026-12-20T03:26:15Z | https://dataplusfeminism.mit.edu/ | the last block of the page (a div in `#root`, after the "Research Groups Who Inspire Us" list) that begins "Data + Feminism Lab"; also the header block and the "About the lab" section |
| 2026-12-20T03:26:29Z, then #People and #Courses within the next minute | https://resenv.media.mit.edu/ | whole rendered page, then the People and Courses sections |

Geocoder (confirmation only, not an extra-evidence line):

| UTC | query | status | sha256 prefix | matches | matched address | Incorporated Places | County Subdivisions | Counties | States |
|---|---|---|---|---|---|---|---|---|---|
| 2026-12-20T03:27:03Z | 77 Massachusetts Avenue, Cambridge, MA 02142 (Public_AR_Current, Current_Current) | 200 | a4baad4658cf | 1 | 77 MASSACHUSETTS AVE, CAMBRIDGE, MA, 02139 | Cambridge city | Cambridge city | Middlesex County | Massachusetts |

## Per-line findings

### mit-dusp-civic-data-design: accepted (Cambridge, Massachusetts, US)

- The Menu page links "CONTACT" to `contact`, as the locator says.
- The Contact page block reads, in order: "Civic Data Design Lab", a room line, "MIT Department of Urban Studies and Planning", "77 Massachusetts Avenue", "Cambridge, MA 02142 USA", then a Director block (a person's name and email) and social links. The block is tied to the lab by its name at the top, on the lab's own Contact page. It is not a host footer, mailing, shipping or clinic address.
- City: Cambridge is a municipality; 02142 is a Cambridge ZIP (Kendall Square), so city and ZIP agree. The geocoder, run only as a check, matched the street to Cambridge city (it normalises the ZIP to 02139). No extra-evidence line needed.
- Only the Menu and Contact pages were opened (scope of this batch); neither names a second city. Host `mit` is Cambridge, Massachusetts at the base: no mismatch.
- Base: `headquarters_area` all null, `not_researched`; `current_value` copied exactly.
- Locator: findable; quotes only institutional street and city lines; no room, phone, email or person's name. Kept as is.
- Note for the orchestrator, optional: unlike the home and Menu pages, this Contact page's served HTML already holds the block (curl above), so `release_or_version` could also cite "Live page fetched 2026-12-20T03:25:34Z (HTTP 200, no redirect); html sha256 prefix 39b33aa3d544". The proposer's wording ("the home page served to curl is a template") is accurate about the home page; it is not an error.

### mit-dusp-data-feminism: accepted (Cambridge, Massachusetts, US)

- Served HTML is an empty script shell, so the browser was needed.
- The last block of the rendered page reads: "Data + Feminism Lab", "Department of Urban Studies and Planning", "Massachusetts Institute of Technology", a room line, "77 Massachusetts Avenue", "Cambridge, MA 02139 USA", "For more information," and the lab's own email; an "Accessibility" link follows. The lab's name and its own email tie the block to the lab, so it passes the footer test. It is not a semantic `<footer>` element, but it is the closing block of the page and the locator's "at the end of the page" plus the quoted street line make it unambiguous (the header block at the top also starts "Data + Feminism Lab" but has no street or city).
- The "About the lab" section says the lab is based in the Department of Urban Studies and Planning at MIT. Boston, New Orleans and Cambridge appear elsewhere only in project descriptions, an image caption and publication citations. No second city; no relocation statement.
- City: Cambridge, a municipality, agrees with ZIP 02139. Host `mit` (Cambridge): no mismatch.
- Base: all null, `not_researched`; `current_value` exact.
- Locator: findable; no room, phone, email or person's name. Kept as is.

## Sources

- New `lab-page-mit-dusp-civic-data-design-contact`: id unused at the base; URL `https://civicdatadesignlab.mit.edu/contact` not in `dataset/sources.json` (no civicdatadesignlab URL is registered at all); title "Civic Data Design Lab: Contact page" is accurate, plain and unique; `source_type`, `checked_on` and the standard reuse line are fine. No correction.
- Reused `org-home-mit-dusp-data-feminism` (URL matches exactly): title "Data + Feminism Lab: lab website homepage" is accurate. Its reuse line covers only the meta description, so it must be widened to cover the footer's city and state; replacement below (the notes.md suggestion, with "named in the locator" added).

## Held line check

Only one line is held in this batch, so the brief's "at least 6" spot-checks cannot be met; the one hold was checked in full.

- `mit-media-lab-responsive-environments`: **hold is right.** The rendered https://resenv.media.mit.edu/ shows the group name, a nav (Projects, Publications, People, Courses as in-page sections), links to Vimeo, GitHub and the Media Lab group overview page, and the line "1998 - 2026 The Responsive Environments Group of the MIT Media Lab." The #People section lists roles and names only; #Courses lists course numbers and titles only. Neither rendered text nor `textContent` has an address, street, city or location sentence. A copyright line naming the MIT Media Lab gives no city, so nothing qualifies. I did not reopen the Media Lab group overview page (outside this batch's named URLs); the hold relies on batch 99 for "no group-level location" there, which matches the proposer brief's rule that the group template has no address and the Media Lab's own contact page is the host's.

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
{
  "org-home-mit-dusp-data-feminism": {
    "old": "Name, link and a short paraphrased self-description (page meta description) only; no other page text.",
    "new": "Name, link, a short paraphrased self-description (page meta description), and the lab's city and state from the footer address block named in the locator (street address kept only as location evidence); no other page text."
  }
}
```

## Extra-evidence corrections

```json
{}
```
