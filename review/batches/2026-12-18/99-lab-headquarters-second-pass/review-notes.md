# Batch 99: lab headquarters_area, second pass (independent review)

**Summary: all 11 proposals are accepted** (Boston 8, Cambridge 3; region "Massachusetts", country "US"). There are no rejections, no needs_more_evidence lines and no conflicts.

The three lines the proposer flagged each have an adequate tie to the lab: Ruvkun, Conformable Decoders and UbiWell. The reasons are below.

Two other results:
- **Reuse line to widen:** one reused source needs its reuse line widened (UbiWell home page, section 3 below).
- **Held lines:** I spot-checked 10 of the 52 held lines, and every hold is right.

Base `8b9b1aba3ef9ed963147ef97769ce37dddd2df6c` (the repository HEAD while I worked). No git state was changed. I wrote only this file and `verdicts.jsonl`.

## Method

- I reread both briefs: the reviewer brief and the proposer's acceptance and fetching rules. I also reread the batch 58 conventions (section 6 of `58-lab-headquarters-area/review-notes.md`) and its flagged cases (section 4).
- I did not read the proposer's scratch folder or any other reviewer's folder.
- **Fetching:**
  - Each request was `curl -sS -L` GET with a generic desktop Chrome User-Agent plus Accept and Accept-Language headers. No contact detail was in any header.
  - Requests went one at a time, at least 1.5 s apart (`tools/fetch.py` enforced the gap).
  - I used no browser and did not fetch sec.gov.
  - I followed only links found on the pages.
  - At most 4 page requests per lab.
- **Scratch folder:** `<scratch>/reviewer-99/`. It holds:
  - `pages/`: bodies and `.hdr` response headers.
  - `fetchlog.tsv`
  - `geo/`, with `geolog.tsv`
  - `tools/`: the fetcher, a stdlib HTML text extractor, and a quote checker.
- **Quote check:** `tools/checkquotes.py` matched every double-quoted phrase in all 11 locators against the text of my own fetches (whitespace-normalised, case-insensitive). All were found.
- **Base records:** for all 11 lines, `headquarters_area.value` is `{"city": null, "region": null, "country_code": null}`, evidence is `[]`, and `value_status.headquarters_area` is `not_researched`. `current_value` is copied exactly.
- **Coverage:** the 63 targets are exactly the 11 proposals plus the 52 holds, with no overlap.
- **Checker:** `scripts/check_proposals.py` passes (11 lines).
- **Sources:** the 10 new source URLs (scheme, `www.` and trailing slash normalised) are not in `dataset/sources.json`.
  - None of their ids or titles is used there.
  - None collides with the other 2026-12-18 batches' new-sources files.
  - Every title is plain and accurate.
  - Every reuse line covers the city and state.
- **Dates:** `accessed_on` is 2026-12-19 (US Eastern) while the fetch times are 2026-12-20 UTC. That is expected.

### Fetch log (48 page requests, 2026-12-20T03:23:07Z to 03:28:18Z)

- 46 returned HTTP 200.
- 1 returned HTTP 521 from mol.bio (faculty/343). It was retried once 14 s later and returned 200.
- 1 failed with a TLS handshake error: https for the Lee lab, which was expected (see the held checks).
- Refusals: none (no 403, 429, challenge, CAPTCHA or login wall).

| UTC | URL | Status | sha256[:12] |
|---|---|---|---|
| 03:23:07 | https://wellman.massgeneral.org/guillermo_tearney | 200 | 2112a69a73ad |
| 03:23:09 | https://www.tearneylab.org/ | 200 | adb7a7d4cf5e |
| 03:23:15 | https://wellman.massgeneral.org/seemantini_nadkarni | 200 | 4b51b34839ad |
| 03:23:17 | https://nadkarnilab.mgh.harvard.edu/ | 200 | ff9b80991211 |
| 03:23:24 | https://wellman.massgeneral.org/tayyaba_hasan | 200 | 76033c969a20 |
| 03:23:27 | https://hasanlab.mgh.harvard.edu/contact-us-2/ | 200 | 9a918047e769 |
| 03:23:32 | https://mol.bio/faculty/2680 | 200 | 7daf4ba70fcb |
| 03:23:35 | https://www.oreficelab.org/ | 200 | 1e1dce6fdc6d |
| 03:23:37 | https://www.oreficelab.org/contact-us | 200 | 11cfa048ccb4 |
| 03:23:40 | https://mol.bio/faculty/3217 | 200 | 854db079eba8 |
| 03:23:43 | https://www.diazcuadroslab.org/contact | 200 | 3a871a6cff3e |
| 03:23:46 | https://mol.bio/faculty/268 | 200 | b8033ee1d84c |
| 03:23:48 | https://www.ruvkun.hms.harvard.edu/ | 200 | bdab16b427fa |
| 03:24:07 | https://www.ruvkun.hms.harvard.edu/joining-the-ruvkun-lab | 200 | eadf2a188f71 |
| 03:24:12 | https://khalillab.github.io/ | 200 | 1b98497a05b2 |
| 03:24:14 | https://khalillab.github.io/f_contact.html | 200 | 527543673a43 |
| 03:24:28 | https://khalillab.github.io/f_news.html | 200 | 5f749785300b |
| 03:24:30 | https://khalillab.github.io/f_links.html | 200 | 970e0cd8c90e |
| 03:24:34 | https://ubiwell.github.io/ → 301 → https://ubiwell.io/ | 200 | 02de3dee95e1 |
| 03:25:08 | https://mitsloan.mit.edu/centers-initiatives/behavioral-research-lab/about | 200 | 6b78fec41da2 |
| 03:25:11 | https://mitsloan.mit.edu/centers-initiatives/behavioral-research-lab/participants | 200 | 62968477d241 |
| 03:25:22 | https://www.media.mit.edu/groups/center-for-constructive-communication/overview/ | 200 | a057bed35833 |
| 03:25:30 | https://www.ccc.mit.edu/contact/ | 200 | 37c3f33c1c0e |
| 03:25:36 | https://www.media.mit.edu/groups/conformable-decoders/overview/ | 200 | 665decd67f42 |
| 03:25:41 | https://conformabledecoders.media.mit.edu/ | 200 | bf0ee9631786 |
| 03:25:43 | https://conformabledecoders.media.mit.edu/contact.html | 200 | 5079bb85b161 |
| 03:25:59 | https://conformabledecoders.media.mit.edu/labtour.html | 200 | fb111a563c16 |
| 03:26:38 | https://wellman.massgeneral.org/seok_hyun_yun | 200 | 0c5e600ad43c |
| 03:26:41 | http://www.intelon.org/ | 200 | d3a0284228b2 |
| 03:26:43 | http://www.intelon.org/index_files/Location.htm | 200 | 0ccd25214a1b |
| 03:26:48 | https://www.wrelab.science/ | 200 | 0278723d79d5 |
| 03:26:51 | https://www.wrelab.science/open-positions | 200 | 586f70c0cb88 |
| 03:26:59 | https://selfassemblylab.mit.edu/ | 200 | beab5b8112ed |
| 03:27:02 | https://selfassemblylab.mit.edu/about | 200 | 023240bc6b08 |
| 03:27:03 | https://selfassemblylab.mit.edu/contact | 200 | d8a072c9c11a |
| 03:27:07 | https://www.thejoneslaboratory.com → https://www.thejoneslaboratory.com/ | 200 | 09bad9162782 |
| 03:27:10 | https://www.thejoneslaboratory.com/contact | 200 | 6e096007c444 |
| 03:27:14 | https://kimlab.mit.edu/ | 200 | ce62ab651c1b |
| 03:27:22 | https://www.neurostat.mit.edu/ | 200 | 93f691e90313 |
| 03:27:29 | https://mol.bio/faculty/343 | 521 | (error page) |
| 03:27:43 | https://mol.bio/faculty/343 (retry after 14 s) | 200 | 867b8b82a346 |
| 03:27:46 | https://ccib.mgh.harvard.edu/xavier | 200 | 998f3b042fde |
| 03:27:55 | https://www.umb.edu/ssl/ | 200 | c4ce9af363a7 |
| 03:28:03 | https://mol.bio/faculty/176 | 200 | 9370a1c4ba52 |
| 03:28:06 | https://www.x-inactivation-lee-lab.org/ | TLS handshake failure (curl 35) | none |
| 03:28:08 | http://www.x-inactivation-lee-lab.org/ | 200 | d0bfd50940ee |
| 03:28:15 | https://tangible.media.mit.edu/ | 200 | 8e39d5c230e9 |
| 03:28:18 | https://tangible.media.mit.edu/contact-admission/ | 200 | 184897feabb3 |

**Hash comparison.** Eight cited pages hash the same as the proposer's: Tearney, Orefice, Diaz Cuadros, Ruvkun, Khalil, UbiWell, CCC and Conformable Decoders. Three differ: Nadkarni, Hasan and MIT Sloan BRL. Those are dynamic CMS pages (WordPress, Drupal), and every quoted phrase is present in my copy.

### Geocoder (consistency check only; not cited, no extra-evidence line needed)

| UTC | Query | Status | sha256[:12] | Matches | County Subdivision |
|---|---|---|---|---|---|
| 03:25:03 | `216 Massachusetts Ave, Boston, MA` (Public_AR_Current / Current_Current) | 200 | 4550a2dd01ed | 1: 216 MASSACHUSETTS AVE, BOSTON, MA, 02115 | Boston city |

The batch has no `extra-evidence.json` lines (`{}`). No proposed city needed the geocoder: Allston is covered by owner rule 5, and every ZIP matches its city.

## Per-line findings (all accepted)

1. **massachusetts-general-hospital-tearney-lab → Boston.**
   - The Wellman lab page links the lab site under "Group Website".
   - The home-page block is headed "The Tearney Lab" / "Massachusetts General Hospital": "55 Fruit Street" (building and floor code omitted), "Boston, MA 02114".
2. **massachusetts-general-hospital-nadkarni-lab → Boston.**
   - Linked from the Wellman page.
   - The lab-named footer block "NADKARNI LAB" reads "40 Blossom St, Boston, MA 02114".
   - The 'about us' sentence places the lab at the Wellman Center at MGH.
3. **massachusetts-general-hospital-hasan-lab → Boston.**
   - The Contact Us page (in the site menu) has "Our office location", "40 Blossom Street, Boston, MA 02114".
   - The lab's shared mailbox and "© 2026 THE HASAN LABORATORY" tie it to the lab.
4. **mass-general-brigham-orefice-lab → Boston.** The contact block is headed "Orefice Lab". The site is linked from the mol.bio profile as "Website".
5. **mass-general-brigham-diaz-cuadros-lab → Boston.** The contact block is headed "Diaz Cuadros Laboratory". The site is linked from the mol.bio profile.
6. **mass-general-brigham-ruvkun-lab → Boston (flagged; accepted).**
   - The site is the lab's own: "RUVKUN LAB" header on every page.
   - The page-top block is a contact entry for the lab head on the lab's home page. It gives MGH Molecular Biology and "185 Cambridge Street, Boston, MA 02114". It is not a CV or biography. Batch 58 accepted lab-head contact blocks on a lab's own site.
   - The footer is the lab site's own, repeated on its subpages. It is not institution boilerplate: it has no switchboard or TTY, and it differs from the CCIB/MGH footer on the Xavier page, which has phone and fax.
   - The "Joining the Ruvkun Lab" page says the lab is adjacent to other MGH Molecular Biology labs. "Part of the Broad Institute" there is an affiliation, not a second location.
7. **harvard-university-khalil-lab → Boston.**
   - The home page's "CONTACT BOX" div loads `<iframe src="f_contact.html">`.
   - The contact entry: "Harvard University", "Harvard Science & Engineering Complex", "150 Western Ave", "Allston, MA 02134". Allston → Boston (rule 5).
   - The BU mentions in the news frame are 2019 items, and BU is in Boston too, so there is no second city.
   - The record's host is null, and the record id names Harvard, which matches the page.
8. **northeastern-university-ubiquitous-computing-for-health-and-well-being-lab → Boston (flagged; accepted).**
   - The footer reads "Hello from Boston." / "Come join us!" / "We are located on the 3rd floor of 216 Mass Ave.". This is one first-person location statement by the lab on its own site. The footer was customised from a CMU DIG Lab template, so it is not template or host boilerplate.
   - The greeting gives the city, and the next sentence gives the lab's floor and street.
   - The geocoder places 216 Massachusetts Ave uniquely in Boston (02115), consistent with the greeting.
   - The opening paragraph names Northeastern University. Its record gives Boston, Massachusetts, so the state is derived under rule 4.
9. **mit-sloan-behavioral-lab → Cambridge.**
   - The lab's "For Participants" page, Directions section: "The BRL is located at 400 Main Street (MIT Building E19), Suite 435, Cambridge, MA 02142."
   - The locator keeps the building code "E19" but omits the suite. A building code is not a room or floor, so I left the locator as is.
10. **mit-media-lab-constructive-communication → Cambridge.** The CCC Contact page has a "Location:" block naming "MIT Media Lab, CCC", the street, and "Cambridge, MA 02139-4307 USA". The footer reads "©2026 Center for Constructive Communication".
11. **mit-media-lab-conformable-decoders → Cambridge (flagged; accepted).**
    - contact.html is the Contact page in the group site's own menu, under the site brand "Conformable Decoders".
    - The "Inquiries" block is the group's own administrative contact. It is not the Media Lab's general contact page, which the proposer brief excludes.
    - The block's room (E15-443g, kept out of the locator) is inside the group's suite. The group's Lab Tour page says: "The Conformable Decoders Group at the MIT Media Lab has a state-of-the-art cleanroom, called YellowBox, located in E15-443 at MIT in Cambridge, MA." It adds that YellowBox has a dedicated administrative assistant.
    - That is a room tie under the batch 58 footer test, and the Lab Tour sentence independently says Cambridge.
    - **Option for the orchestrator:** if you would rather cite a sentence that names the group, use https://conformabledecoders.media.mit.edu/labtour.html (fetched 2026-12-20T03:25:59Z, HTTP 200, sha256 fb111a563c16), with this locator: Lab Tour page of the group's own website, opening paragraph under the "YellowBox" overview, sentence beginning "The Conformable Decoders Group at the MIT Media Lab has a state-of-the-art cleanroom, called YellowBox," and ending "at MIT in Cambridge, MA." (room code omitted). The value is the same either way. I did not make this an override, because it changes the URL.

## Held spot-checks (10 of 52; all holds are right)

1. **massachusetts-general-hospital-yun-lab (two cities): right.**
   - intelon.org Location page says "The Bio-Optics Lab has two locations": an "MGH Lab" block in Boston and a "Cambridge Lab" block in Cambridge.
   - Neither is called the main site. The page says the head's office is at the Cambridge site.
   - Rule 7.
2. **northeastern-university-water-resources-ecohydrology-lab: right.**
   - The home page says the WRElab "is located at Northeastern University" (no city).
   - Open Positions says a postdoc "will be based in the Nahant Campus of Northeastern". Nahant is a separate municipality, so there is no single stated city.
3. **mit-arch-self-assembly-lab: right.**
   - The About page says the lab "is located in MIT's Morningside Academy for Design (MAD)" (no city).
   - The Contact page is a form only.
   - Rule 4.
4. **mit-jones-lab-at-mit: right.**
   - The Contact page says "We are located in the Koch Institute for Integrative Cancer Research at MIT".
   - The block lists the Koch Institute, IMES and MIT, with no city or street.
   - Rule 4.
5. **mass-general-brigham-kim-lab: right.**
   - kimlab.mit.edu shows its contact details as an image (alt "contact"). It has no readable location text.
   - The site is "The Kim Lab @ MIT" and links MIT Biology, while the record id says Mass General Brigham.
   - The record's host is null, so this is not a conflict under rule 9. The host link should be looked at separately.
6. **mass-general-brigham-neuroscience-statistics-research-lab: right.**
   - The home page ("Welcome to NSRL @ MIT") has no address or location sentence. MGH appears only in a historical sentence about ether anesthesia.
   - The host is null. There is the same MIT-site versus MGB-id question as with Kim.
7. **mass-general-brigham-xavier-lab: right.**
   - The CCIB lab page says "The Xavier Laboratory at the Massachusetts General Hospital and Broad Institute": two institutions, in two cities, with no city stated.
   - The only address is the CCIB/MGH site footer, with phone and fax, repeated on CCIB pages and not naming the lab.
8. **umass-boston-ssl: right under rule 4.**
   - The lab's "Contact Us" block gives "Sustainable Solutions Lab", a Healey Library room, "UMass Boston" and the lab email, with no city line.
   - The city line "Boston, MA 02125" belongs to the university-wide footer (with the switchboard) that follows it.
   - Owner choice: the owner could choose to treat an institution name that contains its city ("UMass Boston") as naming the city. Under the current rules the hold is right.
9. **mass-general-brigham-lee-lab: right (owner decision).**
   - https still fails with a TLS handshake error (03:28:06Z).
   - The http home page (linked as http from the mol.bio profile) has the block "Laboratory of" the lab head, MGH Department of Molecular Biology, "185 Cambridge Street, Boston, MA 02114 USA", and "Copyright 2018 | Lee Lab".
   - If the owner accepts http sources, this would qualify as Boston.
10. **mit-media-lab-tangible-media: right.** The group site's "about & contact" page gives email contacts only, and the home page has no address or city.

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
  "org-page-northeastern-university-ubiquitous-computing-for-health-and-well-being-lab-home": {
    "old": "Name, link and a short paraphrased self-description (homepage opening paragraph) only; no other page text.",
    "new": "Name, link, a short paraphrased self-description (homepage opening paragraph), and the lab's city and state from the footer location statement named in the locator (street address kept only as location evidence); no other page text."
  }
}
```

## Extra-evidence corrections

```json
{}
```
