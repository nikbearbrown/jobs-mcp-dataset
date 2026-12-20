# Batch 101: lab headquarters_area, second pass (independent review)

## Summary

- **5 proposal lines reviewed: 4 accepted, 1 needs_more_evidence, 0 rejected, 0 conflict.**
  - Accepted (all Boston, Massachusetts, US): boston-university-development-experience-and-motor-recovery-lab, northeastern-university-ionescu-laboratory, northeastern-university-reality-design-lab, dana-farber-cancer-institute-pamela-silver-lab.
  - Needs more evidence: mass-general-brigham-allegretti-lab. The geocoder result (Brookline) reproduces exactly, but the only address is an unlabelled contact block (a suite and a hospital phone, no lab name, email or lab-location label). The lab's own pages describe a hospital clinical-trials group, so the address may be the clinical centre's patient-facing address rather than where the lab sits.
- **Before applying:** widen the reuse line of `org-page-northeastern-university-reality-design-lab-home` (exact old and new text below). Do not register `lab-page-mass-general-brigham-allegretti-lab-contact` or apply its extra-evidence line until that record is settled. One optional title fix for the DEMR source.
- **Held lines:** I spot-checked 9 of the 57. All 9 holds are right.
- `scripts/check_proposals.py` passes on proposals.jsonl ("5 candidate lines pass format checks").

## 1. Method

- Read the reviewer brief and the proposer brief's "Acceptance rules" and "Fetching" sections. Also read the batch 58 conventions (section 6) and the batch 95 output format. I did not read any `prop-*` or other reviewer folder.
- **Base check.** Repository HEAD is `8b9b1aba3ef9ed963147ef97769ce37dddd2df6c`. I ran `git show` only; no git command that changes state. For each of the 5 records at that base:
  - `headquarters_area` is `{"city": null, "region": null, "country_code": null}` with empty evidence and `review_status` null;
  - `value_status.headquarters_area` is `not_researched`;
  - `current_value` matches exactly.
- **Host records at base.**
  - boston-university: Boston, Massachusetts, US.
  - northeastern-university: Boston, Massachusetts, US.
  - dana-farber-cancer-institute: Boston, Massachusetts, US.
  - Allegretti: `host_organization_id` is null.
- **Fetching.** Each request was `curl -L` GET with a generic desktop Chrome User-Agent plus Accept and Accept-Language headers, and no contact details in any header.
  - Requests ran one at a time, at least 1.5 s apart. No browser. Nothing fetched from sec.gov or the hosts the brief refuses.
  - 31 page requests and 1 geocoder request, 2026-12-20T03:22:52Z to 03:27:18Z (2026-12-19 US Eastern).
  - All returned HTTP 200 with no redirect. There were no refusals: no 403, 429, challenge page, CAPTCHA or login wall. Every page carried its content as server-rendered HTML.
  - At most 5 requests per lab.
- **Parsing.** Pages were read with a stdlib HTMLParser script under `python3 -I`, then the relevant blocks were read by eye.
- **Sources.** Checked against `dataset/sources.json` at base and against every other `review/batches/*/*/new-sources.json`. URLs were normalised for scheme, `www.` and trailing slash. No collisions.
- **Scratch files.**
  - Pages: <scratch>/reviewer-101/pages/
  - Fetch log: <scratch>/reviewer-101/fetchlog.tsv
  - Geocoder response: <scratch>/reviewer-101/geo/allegretti.json
  - Geocoder log: <scratch>/reviewer-101/geolog.tsv

### Fetch log (UTC, status, sha256 prefix of body)

| time | URL | status | sha256 |
|---|---|---|---|
| 03:22:52 | https://sites.bu.edu/demrlab/we-are-recruiting-2/ | 200 | 232f2265bf43 |
| 03:22:54 | https://sites.bu.edu/demrlab/ | 200 | 576e72aa7fa0 |
| 03:23:08 | https://ionesculab.sites.northeastern.edu/join-us/ | 200 | 8031ff21a126 |
| 03:23:10 | https://ionesculab.sites.northeastern.edu/ | 200 | 9619a6f9db35 |
| 03:23:20 | https://realitydesign.sites.northeastern.edu/ | 200 | c75fdfa2cc9c |
| 03:23:30 | https://realitydesign.sites.northeastern.edu/contact-us/ | 200 | 117b7b5dbc0c |
| 03:23:39 | https://www.silverlabhms.org/join-us | 200 | 9cbf3129dc9a |
| 03:23:41 | https://www.silverlabhms.org/ | 200 | eec4efb9c2f9 |
| 03:23:52 | https://www.silverlabhms.org/thelab | 200 | b6f880abd08e |
| 03:24:02 | https://www.allegrettilab.com/contact-us | 200 | 26fb28fbdb7e |
| 03:24:04 | https://www.allegrettilab.com/ | 200 | 58dd574751dc |
| 03:24:27 | https://www.allegrettilab.com/meet-the-team-1 | 200 | fe7161ef0e94 |
| 03:24:29 | https://www.allegrettilab.com/fecal-microbiota-transplant-1 | 200 | 43180119a1ad |
| 03:24:44 | https://www.allegrettilab.com/meet-dr-allegretti-1 | 200 | 2e2578c12eff |
| 03:25:47 | https://neurai.sites.northeastern.edu/ | 200 | ace157a1b918 |
| 03:25:54 | https://miglab.sites.northeastern.edu/ | 200 | 34df69b145aa |
| 03:25:59 | https://miglab.sites.northeastern.edu/contact-us/ | 200 | 0e7810161656 |
| 03:26:04 | https://genairesearch.sites.northeastern.edu/ | 200 | 83560c152b0a |
| 03:26:10 | https://genairesearch.sites.northeastern.edu/contact-us/ | 200 | d11ff4d99d61 |
| 03:26:15 | https://kimbro.lab.cos.northeastern.edu/ | 200 | 5173e2e522ba |
| 03:26:23 | https://kimbro.lab.cos.northeastern.edu/contact-us/ | 200 | 6cc4439111e2 |
| 03:26:28 | https://swastik.sites.northeastern.edu/ | 200 | b36bca9e15f2 |
| 03:26:34 | https://pabblab.sites.northeastern.edu/ | 200 | b143b6ae4c01 |
| 03:26:42 | https://www.christophriedl.net/ | 200 | 5828a1030fb9 |
| 03:26:46 | https://www.christophriedl.net/contact.html | 200 | 958008d565ad |
| 03:26:53 | https://www.bu.edu/neidl/ | 200 | 61d4d077ce85 |
| 03:26:57 | https://www.bu.edu/neidl/about-neidl/about-the-building/ | 200 | 8ab44e253632 |
| 03:27:01 | https://www.bu.edu/neidl/about-neidl/ | 200 | a9f708e1746d |
| 03:27:08 | https://corelab.sites.northeastern.edu/ | 200 | ed43ddcc7b21 |
| 03:27:12 | https://corelab.sites.northeastern.edu/contact/ | 200 | f3a6c05ce37e |
| 03:27:18 | https://corelab.sites.northeastern.edu/contact-2/ | 200 | 9424ced0e08e |

All 5 cited pages returned the same bytes the proposer recorded (232f2265bf43, 8031ff21a126, c75fdfa2cc9c, 9cbf3129dc9a, 26fb28fbdb7e).

### Geocoder log

| query | time (UTC) | sha256 prefix | result |
|---|---|---|---|
| 850 Boylston Street, Chestnut Hill, MA 02467 (benchmark Public_AR_Current, vintage Current_Current) | 2026-12-20T03:25:02Z | 8147872e95a212d6 | identical to the proposer's response. One match, '850 BOYLSTON ST, CHESTNUT HILL, MA, 02467'. Incorporated Places: none. Census Designated Places: 'Brookline CDP' (2509210). County Subdivisions: 'Brookline town' (2502109175). Counties: 'Norfolk County' (25021). States: 'Massachusetts' (25). |

## 2. Per-line findings

1. **boston-university-development-experience-and-motor-recovery-lab → Boston: accepted.**
   - **Where.** The cited page is in the site navigation as "We are recruiting!" (page heading "Join Our Research"). In its "Get involved" section, a block labelled "Location" sits directly under the lab's own phone and email. It reads "635 Commonwealth Ave, Boston" / "5 min from Blandford St or BU East T-stop", and the embedded map is the same street in Boston, MA.
   - **Tie to the lab.** The "Location" label and the lab's email tie the block to the lab. The page also names the study site "Visit 2 – DEMR Lab, BU". This is where the lab receives research participants; it is not a clinic, mailing or shipping address.
   - **Page type.** I agree with reading a participant recruiting page headed "Join Our Research" as a Join page. In any case, the evidence test is rule 2, which the block meets.
   - **Value.** State derived from boston-university (batch 58 convention 4). The home page repeats the street with no other city. The other study site ("Cognitive Neuroimaging Center, BU") is also BU in Boston.
2. **northeastern-university-ionescu-laboratory → Boston: accepted.**
   - The Join Us "Lab Information" section has the label "Visit the Lab:", then rooms, the building, "360 Huntington Ave" and "Boston, MA 02115". That is an explicit lab-location label.
   - The ZIP agrees with the city. The home page names no other lab city.
3. **northeastern-university-reality-design-lab → Boston: accepted (proposer's point 1).**
   - The home page opening sentence reads "… at Northeastern University, Boston campus."
   - Northeastern names its campuses by city, and "Boston campus" names the municipality. The held phrasings name none: "Silicon Valley" (NEURAI), "Marine Science Center" (Kimbro), "ISEC building … 805 Columbus Ave." (PABB). So rule 4 is met, and the state is derived from northeastern-university.
   - The Join page (/contact-us/) gives no address or other city.
   - **Condition:** widen the reused source's reuse line first (section 5 below).
4. **dana-farber-cancer-institute-pamela-silver-lab → Boston: accepted (proposer's point 3).**
   - **The block.** On the Join Us page body, the lab's contact block gives two lab emails (the lab head's and a lab member's), then "Harvard Medical School", "Department of Systems Biology", "200 Longwood Ave.", a building line, and "Boston, MA 02115".
   - **Tie to the lab.** It is unlabelled, but the lab's own emails in the same block tie it to the lab, in the body of the lab's own site (batch 58 convention 2). It is a research building, not a clinic, and it is not labelled mailing or shipping.
   - **Host mismatch, same city, so not a conflict.** The site places the lab at HMS Systems Biology. Its THE LAB page says the lab "was located for many years" at Dana-Farber and HMS Biological Chemistry and Molecular Pharmacology, in the past tense. Dana-Farber, HMS and the Wyss Institute (the second email's domain) are all in Boston. The recorded `host_organization_id` (dana-farber-cancer-institute) may be out of date and is worth a separate look.
5. **mass-general-brigham-allegretti-lab → Brookline: needs_more_evidence (proposer's point 2).**
   - **The block.** The Contact Us body is only "Contact us.", a phone number, "850 Boylston Street, Suite 201" and "Chestnut Hill, MA 02467". There is no lab name, lab email, copyright line or lab-location label in the block. The footer has only social links.
   - **What the lab's own pages say:**
     - The home page calls it "a clinical and translational research lab", led by a gastroenterologist at Brigham and Women's Hospital in Boston, Massachusetts.
     - The lab head's page says the lab head is Medical Director of the hospital's Crohn's and Colitis Center and built and leads its Clinical Trials Program.
     - The team page lists almost only clinical research coordinators.
     - Trial enquiries go to hospital email addresses.
   - **Why not accepted.** The single address may therefore be the clinical centre's patient-facing address, which the rules exclude as a clinic address, rather than the research team's workspace. No page I fetched says which.
   - **The geocoder is fine.** It reproduces exactly (Brookline town). If the block is later shown to be the lab's location, Brookline is the right value.
   - **What would settle it.** A lab page that labels 850 Boylston St as the lab's or research team's location, or a Brigham and Women's or Mass General Brigham page that names the Allegretti Lab with that address.
   - **Why not rejected.** The value may be right; only the evidence is short.

**Locators.** All five locators let a third person find the block, and quote only institutional street and city lines. None carries a room, floor, phone, email or person's name. The DEMR locator's "demrlab email (both omitted)" names the lab's own email without the address, which I accept. No locator overrides.

## 3. Held lines: spot-check (9 of 57, all holds right)

I chose lines whose reasons suggest a non-Boston campus or cite a place without a city, and read the pages each reason names.

| record_id | read | finding | hold right? |
|---|---|---|---|
| northeastern-university-neurai-lab | home (sha ace157a1b918) | "Welcome to the NEURAI Lab at Northeastern University, Silicon Valley!" Silicon Valley is a region, not a municipality. San Jose appears only in a news excerpt. | Yes. Do not default to Boston. |
| northeastern-university-mig-lab | home (34df69b145aa), Contact (0e7810161656) | "Welcome to the MIG Lab @SJ"; Contact gives two member names and emails only. No address or city. | Yes |
| northeastern-university-generative-ai-research-group | home (83560c152b0a), Contact (d11ff4d99d61) | The home page's news list mentions "our Seattle Campus" and links a Northeastern News story titled "Faculty at Northeastern in Seattle develop AI detection tools". These are news items (rule 3). Contact is a form. | Yes. The lab very likely sits in Seattle, not Boston. |
| northeastern-university-kimbro-lab | home (5173e2e522ba), Contact (6cc4439111e2) | "We are located at Northeastern University's Marine Science Center …" names no city. Contact is prospective-student text and a form. | Yes (rule 4). Batch 58 placed other Marine Science Center labs in Nahant, so the host city Boston should not be assumed. |
| northeastern-university-kar-lab | home (b36bca9e15f2) | "Currently located at the Boston Campus … will be relocated to the Innovation Campus of Northeastern at Burlington, MA, by Fall, 2024." The date has passed and the sentence is stale. EQUAL, which the lab head directs, is at Burlington. | Yes (rule 8) |
| northeastern-university-physical-activity-brain-behavior-lab | home (b143b6ae4c01) | The home page FAQ reads "Our lab is located in the ISEC building on Northeastern's campus at 805 Columbus Ave." It names no city. | Yes (rule 4). A clear lab sentence missing only the city. |
| northeastern-university-collaborative-social-systems-lab | home (5828a1030fb9), Contact (958008d565ad) | Contact has only the lab director's line and a map iframe whose embed URL names a Huntington Ave street in Boston, MA 02115. There is no address text or location sentence. | Yes (rule 2 needs text) |
| bu-neidl | home (61d4d077ce85), About (a9f708e1746d), About the Building (8ab44e253632) | About reads "located within BioSquare, a biomedical research and business park adjacent to the Boston University Medical Campus": a park and a campus, no city. About the Building has no address. | Yes (rule 4) |
| northeastern-university-conceptual-organization-reasoning-and-education-laboratory-core-lab | home (ed43ddcc7b21), Join (f3a6c05ce37e), Contact (9424ced0e08e) | Contact: "We are located at:" a floor of Nightingale Hall, with no city. The only street and city are under "Mailing Address:" (Boston, MA 02115). | Yes (no headquarters from a mailing address) |

## 4. Other checks

- **Every target is accounted for.** The 62 targets split into 5 proposals and 57 holds, with no overlap.
- **Sources.**
  - The 4 new-source ids are unused in dataset/sources.json and in every other batch's new-sources.json. Their URLs are not registered (normalised comparison), and no title duplicates an existing one.
  - Reuse lines follow the brief's text. For DEMR, only the city is taken from the page and the state is derived; this stays within the line.
  - The cited URLs for Ionescu, Silver and Allegretti are new pages; their home pages are registered separately and are not cited.
- **`reuse_basis`.** The Reality Design line's `reuse_basis` mentions "its reuse line needs widening, see notes.md". This field is not written into records or read by any script at base, so it is harmless.
- **Allegretti source.** `lab-page-mass-general-brigham-allegretti-lab-contact` serves a line that is not accepted. Do not register it now, and do not apply the Allegretti extra-evidence line.

## Locator overrides

```json
{}
```

## Source corrections

The DEMR title is changed for plainness: it uses the page heading instead of the exclamation-marked navigation label. The locator still names the navigation item. This fix is optional.

```json
{
  "lab-page-boston-university-development-experience-and-motor-recovery-lab-recruiting": {
    "title": "Development, Experience, and Motor Recovery Lab: Join Our Research page"
  }
}
```

## Reused-source reuse replacements

`census-geocoder-2026-12-18` already covers the returned place names and stays unchanged. `org-page-northeastern-university-reality-design-lab-home` must be widened before the accepted Reality Design line is applied:

```json
{
  "org-page-northeastern-university-reality-design-lab-home": {
    "old": "Name, link and a short paraphrased self-description (Home page paragraph and research-focus list named in the locator, read in a browser) only; no other page text.",
    "new": "Name, link, a short paraphrased self-description (Home page paragraph and research-focus list named in the locator, read in a browser), and the lab's location city from the location sentence named in the locator (state taken from the named institution's dataset record; no street, room or phone) only; no other page text."
  }
}
```

## Extra-evidence corrections

The Allegretti geocoder locator is accurate as written: it matches the query, response sha256 prefix and all returned geographies. It is not applied now because its line is needs_more_evidence.

```json
{}
```

## Files

- review/batches/2026-12-18/101-lab-headquarters-second-pass/verdicts.jsonl: 5 lines, same order as proposals.jsonl.
- review/batches/2026-12-18/101-lab-headquarters-second-pass/review-notes.md: this file.
