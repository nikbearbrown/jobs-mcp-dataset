# Batch 100 review notes: lab headquarters_area, second pass

Reviewer: independent reviewer, 2026-12-19 (US Eastern). I refetched every cited page and reran the geocoder query myself. I did not open any `prop-*` folder or another reviewer's folder.

## Summary

**8 accepted, 1 rejected, 0 needs_more_evidence, 0 conflict** (9 proposal lines). All 8 accepted values are Boston, Massachusetts, US.

- **Rejected: dana-farber-cancer-institute-eric-smith-lab.** The "situated in Boston" clause is a core-values boast. Its "Boston" is the metro area: the same clause lists membership in the Broad (Cambridge) and Mass General Brigham. It cannot tell Boston from Cambridge, and batch 58 held it for the same reason. The lab's Home, Join/Collaborate and People pages give no lab address.
- **Source fixes:**
  - The reuse lines of three reused sources need widening: Khurana, Li tDR and Nehs (exact old and new text below).
  - Drop `org-page-dana-farber-cancer-institute-eric-smith-lab-home` from reused-sources.json, since its only line is rejected.
  - The five new sources are fine as written.
- **Held spot-checks (10): every hold I checked is right**, including the orchestrator's Hwang duplicate hold.
- **HEAD moved during review.** HEAD is now 88916492 (batches 101 and 102 merged), and the working tree has uncommitted dataset changes that are not mine. Between base 8b9b1ab and HEAD, none of the 9 target records changed, and neither did the reuse lines of the 5 reused sources. No new-source URL or id here collides with dataset/sources.json at HEAD or in the working tree.

## 1. Method and fetch log

**Client.**
- `curl -L` GET with a generic desktop Chrome User-Agent and Accept/Accept-Language headers. No contact details in any header.
- One request at a time, 1.5 s between requests. No browser; no sec.gov or other refused hosts.
- Text extracted with `python3 -I` and a stdlib HTMLParser.
- A script, ignoring whitespace, confirmed that every quoted phrase in the 9 locators is on the page it names. "Blacklow lab website" is on the website_url profile page, as that locator says.

**Volume.**
- 35 page requests, 2026-12-20T03:25:14Z to 03:29:49Z UTC, all HTTP 200.
- One redirect: the Thompson lab URL → /about/people/thompson-lab/. That is a held line, not a cited page.
- No 403, 429, challenge page, CAPTCHA or login wall; a scan of every saved page for challenge markers found none.

**Saved files.**
- Pages: <scratch>/reviewer-100/pages/
- Fetch log: <scratch>/reviewer-100/fetchlog.tsv
- Geocoder responses: <scratch>/reviewer-100/geo/ (log: <scratch>/reviewer-100/geo/geolog.tsv)

**Dates.** Fetch times are UTC on 2026-12-20, which is the evening of 2026-12-19 in US Eastern time. So `accessed_on` and `checked_on` of 2026-12-19 are correct.

**Hashes.** For five pages my html sha256 prefix differs from the proposer's: Balk, Khurana, Li tDR, Nehs, and the Banks home. These are OpenScholar and WordPress pages with per-request tokens or live feeds. Every quoted phrase is still present on each.

Pages cited by proposals:

| UTC | status | sha256 prefix | URL |
|---|---|---|---|
| 03:25:14Z | 200 | 5e26959cf401 | https://research.bidmc.org/steven-balk |
| 03:25:17Z | 200 | 0e0709aa45c5 | https://research.bidmc.org/alexander-banks (nav check) |
| 03:25:19Z | 200 | e392bf7a3c80 | https://research.bidmc.org/alexander-banks/contact-0 |
| 03:25:21Z | 200 | 8145dd241f02 | https://research.bidmc.org/winston-hide (nav check) |
| 03:25:23Z | 200 | 9ce10d5f18d1 | https://research.bidmc.org/winston-hide/join-us |
| 03:25:45Z | 200 | e790f648a2d8 | https://labs.dana-farber.org/ericsmithlab/ |
| 03:25:47Z | 200 | eeeedd436ac1 | https://labs.dana-farber.org/bacalab/ (nav check) |
| 03:25:49Z | 200 | ef96412b56ad | https://labs.dana-farber.org/bacalab/contact |
| 03:26:11Z | 200 | a310807b242b | https://labs.dana-farber.org/ericsmithlab/join-and-collaborate |
| 03:26:12Z | 200 | 3e9cffdefd64 | https://labs.dana-farber.org/ericsmithlab/people |
| 03:26:47Z | 200 | b8d60ce45ccb | https://bcmp.hms.harvard.edu/faculty-staff/stephen-charles-blacklow |
| 03:26:50Z | 200 | 718e08d46ab5 | https://blacklow.hms.harvard.edu/ |
| 03:26:52Z | 200 | 07d806454124 | https://blacklow.hms.harvard.edu/contact |
| 03:27:02Z | 200 | c5b6242ec102 | https://khuranalab.bwh.harvard.edu/ |
| 03:27:06Z | 200 | 5a4f51b2e6d2 | https://tdrlab.mgh.harvard.edu/research/ |
| 03:27:11Z | 200 | 5f0f04c26d8c | https://tdrlab.mgh.harvard.edu/ |
| 03:27:13Z | 200 | f9aa0f8f048b | https://nehslab.mgh.harvard.edu/index/ |
| 03:27:16Z | 200 | 603b08650780 | https://nehslab.mgh.harvard.edu/contact-us/ |

Spot-check pages (held lines): 17 requests, 03:28:14Z to 03:29:49Z, all 200. Full list in fetchlog.tsv.

Geocoder:

| UTC | query | status | response sha256 prefix | result |
|---|---|---|---|---|
| 03:26:28Z | 375 Longwood Avenue, Brookline, MA 02215 | 200 | 0eda6418890a8625 | one match '375 LONGWOOD AVE, BOSTON, MA, 02215'; County Subdivisions 'Boston city' (2502507000); Incorporated Places 'Boston city' (2507000); Suffolk County (25025); Massachusetts (25) |
| 03:26:43Z | 375 Longwood Avenue, Brookline, MA (no ZIP; cross-check only) | 200 | 932fd362703b3330 | no match |

The first query is the one in extra-evidence.json. It returns the same response hash and the same geographies as the proposer's locator.

## 2. Per-line findings

1. **beth-israel-deaconess-medical-center-balk-lab: accepted.**
   - The website_url home page says "The Steven Balk Lab in Boston, located at Beth Israel Deaconess Medical Center (BIDMC)", under "Leadership". That is a lab sentence naming the institution and the city.
   - The hero title's "Dana-Farber Harvard Cancer Center" is a consortium, not a site.
   - State from the BIDMC record (Boston, Massachusetts). BIDMC is also the recorded host.
   - The quoted lab name contains a person's name, but it is the lab's own name, which the brief allows.

2. **beth-israel-deaconess-medical-center-banks-lab: accepted.**
   - The lab nav's "Contact" page ("Contact | Banks Lab") has one block: BIDMC, Center for Life Sciences, "330 Brookline Ave", "Boston, MA 02115".
   - The footer reads "Metabolic Research Laboratory at Beth Israel Deaconess Medical Center, Harvard Medical School."
   - The block is headed by the lab head's name, but it is on the lab's own Contact page, not in a CV. This is the Adamopoulos pattern.

3. **beth-israel-deaconess-medical-center-hide-lab: accepted.**
   - The lab's Join Us page says "Located in the longwood area in Boston, the Hide Lab provides access to ... at BIDMC."
   - The same page says the lab "is based in Beth Israel Deaconess Medical Center/Harvard Medical School"; no other city.
   - State from the BIDMC record.

4. **dana-farber-cancer-institute-eric-smith-lab: rejected** (evidence does not qualify).
   - The clause reads "as a member of Dana-Farber Cancer Institute, Harvard Medical School, the Broad Institute of Harvard and MIT, Mass General Brigham, the i3 ... Center at the Wyss Institute and situated in Boston, the greatest city in the world for academic and biotech innovation".
   - It is a statement about the lab's community, in which "Boston" covers Cambridge institutions. The lab's Join/Collaborate page says "the Boston area".
   - A Dana-Farber lab with Broad membership can sit at the Broad in Cambridge (batch 58, Sellers lab), so the clause cannot separate Boston from Cambridge.
   - Home, Join/Collaborate and People pages have no lab address.
   - The value is plausible but unsupported, so the record should stay not_researched.

5. **dana-farber-cancer-institute-sylvan-baca-lab: accepted** (geocoder).
   - "Contact the Baca Lab": "The Baca Lab is in the Longwood Medical Area at:", "375 Longwood Avenue", "Brookline, MA 02215".
   - The written city disagrees with the ZIP, so the geocoder applies. One match, County Subdivision Boston city.
   - My cross-check without the ZIP found no 375 Longwood Avenue in Brookline.
   - The extra-evidence locator is accurate; I would not change it.

6. **dana-farber-cancer-institute-stephen-blacklow-lab: accepted.**
   - The BCMP profile (the website_url) links "Blacklow lab website". That site's Contact page has two blocks, both under the lab head's name and titles:
     - HMS BCMP, "45 Shattuck St.", "Boston, MA 02115"
     - Dana Farber Cancer Institute, Department of Cancer Biology, "360 Longwood Ave.", "Boston, MA 02215"
   - Two sites in one city; the Dana-Farber block matches the host. It is the lab site's Contact page, not a CV.

7. **mass-general-brigham-khurana-lab: accepted.**
   - The footer block is headed "Khurana Lab" and sits above "Copyright Khurana Lab 2026": Brigham and Women's Hospital, Building for Transformative Medicine, "60 Fenwood Road", "Boston, 02115".
   - This is the lab's own footer, not a host boilerplate.
   - No state is written, and the record has no host_organization_id. The state is derived from the brigham-and-womens-hospital record, which the block names (Boston, Massachusetts at base). This is rule 4, and the evidence_summary states it.

8. **mass-general-brigham-li-tdr-lab-guoping-li-phd: accepted.**
   - The website_url /research/ footer links "Guoping Li Lab at MGH & HMS" to the home page.
   - The home page has an item "Location": "Massachusetts General Hospital & Harvard Medical School, Boston".
   - Its "Contact the lab" line contains "60 Blossom St" and ends "Boston, MA 02114".

9. **mass-general-brigham-nehs-neurometabolism-lab: accepted.**
   - The Contact Us page's only block: Massachusetts General Hospital, "149 13th Street", "Charlestown, MA 02129", and a phone line labelled "Lab:".
   - Charlestown → Boston, as in batch 58.
   - This is a lab Contact page, not a CV.

**Cross-checks on all 9 lines:**
- **Base record.** Each target at base 8b9b1ab has `headquarters_area.value` {city, region, country_code} all null, evidence [], `value_status.headquarters_area` "not_researched". `current_value` is copied exactly.
- **Hosts.** The recorded hosts are BIDMC, DFCI and MGH; Khurana has none. Each gives Boston, Massachusetts at base.
- **Other cities.** No lab places itself in another city on the pages read.
- **Locator contents.** No locator quotes a room, floor, phone, email or person's name, apart from a lab's own name.

## 3. Held lines: spot-checks (10 lines, all holds right)

| record | pages I read | finding |
|---|---|---|
| harvard-university-thompson-lab | lab page (redirect), About the Lab, Opportunities | **Hold right.** The lab says it "nests within the Harvard Forest community" and mentions "our remote location" and "rural setting", but names no city. "Petersham, MA 01366" is only in the Harvard Forest site-wide footer, which does not name the lab (rule 2). If evidence turns up, the value would be Petersham, not the host's Cambridge. |
| mass-general-brigham-napadow-lab | home, Get Involved (patient-resources) | **Hold right.** The home page puts the lab "within ... at Spaulding Rehabilitation Hospital (SRH)" with no city. The Charlestown and Boston 02129 addresses are under "Directions to Spaulding ... & the ... Martinos Center" for study visits: participant-visit addresses (rule 3). Every candidate is Boston anyway. |
| mass-general-brigham-butovsky-lab | home, Contact Us | **Hold right.** The Contact Us page names the Ann Romney Center and Department of Neurology, with no address text. The only street and city ("60 Fenwood Rd, Boston, MA 02115") are inside a Google Maps iframe URL (map dated 2019), not page text. |
| northeastern-university-marine-evolutionary-genomics-lab | home | **Hold right.** The only place is in the land acknowledgement: "Northeastern University's Marine Science Center", with no city. Note: the Marine Science Center is Northeastern's Nahant campus, so a future value would likely be Nahant, not the host's Boston. |
| harvard-hbs-lish | home | **Hold right.** The footer "Directions" line is the HBS AI Institute's (a SEAS building, street number and floor "in HBS AI Institute") with no city. It is an institute footer, not a lab block. That building is in Allston (Boston), not Cambridge, if this is ever resolved. |
| mit-lewis-lab | home, Positions, People | **Hold right.** MIT appears only through programs and emails. The Martinos Center at MGH appears only in the lab head's biography. There is no city or lab-location sentence, and two possible sites (Cambridge and Charlestown). |
| ragon-institute-of-mass-general-brigham-mit-and-harvard-dang-lab | home | **Hold right.** "The lab moves to the Ragon Institute of MGB/MIT/Harvard!" is a past-tense news item naming an institution without a city (rules 4 and 8). |
| dana-farber-cancer-institute-rinath-jeselsohn-lab | home, Contact | **Hold right.** "Contact the Jeselsohn Lab" gives the lab head's Dana-Farber street line and room but no city or ZIP line. An address without a city is held, and with no postal locality there is nothing to send to the geocoder. |
| massachusetts-general-hospital-hwang-lab (orchestrator hold) | CSB page https://csb.mgh.harvard.edu/hwang; dataset records at base | **Hold right.** The CSB page links "Visit Hwang Lab homepage - https://whwanglab.mgh.harvard.edu". Record mass-general-brigham-hwang-lab ("Hwang Lab", website https://whwanglab.mgh.harvard.edu/) already has Boston, Massachusetts, US from source `lab-loc-mass-general-brigham-hwang-lab` (https://whwanglab.mgh.harvard.edu/contact-2/). Both records describe the same lab; an identity decision for the owner comes first. |
| CSB group (carlson, castro, garris, higgins, hulsmans, im, lee, miller, nahrendorf, weissleder) | CSB Contact Us page, plus the Hwang CSB page as a template sample | **Holds right.** The Contact Us page gives the center's own block (Center for Systems Biology, MGH, Simches Research Center, "Boston, MA 02114") with directions and parking. The labs appear only in the site-wide "Laboratories" navigation menu, not in a directory entry tying a lab to an address. Under rule 2 this is the host's general contact page. All ten are probably Boston. |

## 4. Points the proposer flagged

1. **Eric Smith "situated in Boston":** rejected (section 2, line 4).
2. **Contact pages headed by the lab head's name** (Banks, Nehs, Blacklow): accepted.
   - Each is the Contact page of the lab's own site, linked from the lab's navigation. The Banks and Blacklow pages carry "Banks Lab" and "Blacklow Lab" in their titles; the Nehs page is titled "Contact Us – Nehs Laboratory" and carries the "Lab:" phone line.
   - None is a CV or biography, so they fit batch 58's accepted Adamopoulos line.
   - Blacklow's two blocks are both Boston.
3. **"Brookline, MA 02215" (Baca):** accepted on the geocoder (one match, Boston city). My no-ZIP query confirms there is no Brookline address to compete.
4. **State derived from the host's or named institution's dataset record:**
   - Balk and Hide: from BIDMC. Correct.
   - Khurana: from Brigham and Women's Hospital, which the footer names. Correct under rule 4 even though the record has no host_organization_id.
   - Eric Smith also derived its state, but that line is rejected for its city evidence.

## Locator overrides

```json
{}
```

## Source corrections

```json
{}
```

## Reused-source reuse replacements

These three reused entries carry accepted lines. Each current reuse line, checked in dataset/sources.json at base and unchanged at HEAD 88916492, does not cover a city and state.

The fourth flagged entry, `org-page-dana-farber-cancer-institute-eric-smith-lab-home`, needs no change: its only line is rejected. Remove it from reused-sources.json. The `census-geocoder-2026-12-18` reuse line already covers the Baca geocoder use.

```json
{
  "org-page-mass-general-brigham-khurana-lab-home": {
    "old": "Name, link and a short paraphrased self-description (homepage two list items in the text block under the heading \"Khurana Laboratory\") only; no other page text.",
    "new": "Name, link, a short paraphrased self-description (homepage two list items in the text block under the heading \"Khurana Laboratory\"), and the lab's city and state from the address block named in the locator (street address kept only as location evidence) only; no other page text."
  },
  "org-page-mass-general-brigham-li-tdr-lab-guoping-li-phd-home": {
    "old": "Name, link and a short paraphrased self-description (homepage first paragraph under the heading \"Transfer RNA-derived small RNAs in health and disease\") only; no other page text.",
    "new": "Name, link, a short paraphrased self-description (homepage first paragraph under the heading \"Transfer RNA-derived small RNAs in health and disease\"), and the lab's city and state from the address block or location line named in the locator (street address kept only as location evidence) only; no other page text."
  },
  "lab-page-mass-general-brigham-nehs-neurometabolism-lab": {
    "old": "Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; no other page text, contact details or media.",
    "new": "Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; the lab's city and state from the address block named in the locator (street address kept only as location evidence); no other page text, contact details or media."
  }
}
```

## Extra-evidence corrections

```json
{}
```
