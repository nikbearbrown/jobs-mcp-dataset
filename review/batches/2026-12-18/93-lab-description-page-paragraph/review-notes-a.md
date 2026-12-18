# Batch 93 review A: lab `description` from a page paragraph (proposal lines 1–47)

Independent review, 2026-12-18. I covered proposal lines 1 to 47 in file order. Another reviewer takes lines 48 to 93.

**Verdict: 44 accepted, 3 rejected, 0 needs_more_evidence, 0 conflict.**

- **Rejected, each with an exact replacement below:**
  - Mancias (36): thin value, and the stated reason is wrong.
  - ViBE (39): an aim is stated as fact, and a word is added.
  - Bo Xia (43): a purpose is turned into a capability.
- **Required before applying:**
  - Mantzoros (9) needs a locator override, a corrected reuse line and corrected ambiguity text.
  - Two accepted lines (NEIDL, 24; Allan, 42) have ambiguity text that misstates the record's host. The values are unaffected.
- **Reused sources in range: 9.** I confirm 8 widened reuse lines as written. Mantzoros needs the corrected text below.

Model agreement is not validation. I reopened every page myself and did not read the proposer's scratch folder or the other reviewer's files.

## Method

- **State.**
  - Branch `dataset/2026-12-18-reviewed-batches-2`, HEAD `a459deb`. This is the proposals' `base_commit`.
  - All 47 records have `description.value` null and `value_status.description` = `not_researched` at HEAD.
  - Every proposal has `field_path` `description`, `current_value` null and the same base commit.
- **Fetching.**
  - I fetched each cited URL once with curl, using a generic desktop-browser User-Agent and no contact header. The fetches ran on 2026-12-18 between 18:00:07 and 18:00:57 UTC, at about one request a second.
  - I also fetched two record website_urls whose URL differs from the cited one (Kahne and Li tDR /research/), at 18:05 UTC.
  - All 49 fetches returned HTTP 200. Redirects:
    - Wilson: `/wilsonlab` → `/wilsonlab/`, one hop on the same host.
    - Kahne: the record URL → cited URL, one hop (HTTP 301).
  - I used no browser and did not fetch sec.gov.
- **Bot checks.** There were none. The string "captcha" occurs only as form or reCAPTCHA loaders on pages whose full text was served:
  - the 8 sites.bu.edu / bu.edu pages;
  - Kahne (Squarespace);
  - Hanna (WordPress).

  No challenge page appeared.
- **Reading.** I parsed each page with BeautifulSoup (`html.parser`, `python3 -I`, in my own scratch folder). I listed every p, h1–h6, li, blockquote and figcaption in document order, then checked each locator:
  - the nearest h1–h3 heading;
  - the paragraph's position;
  - the anchor words, and that the anchor is unique;
  - the paragraphs before and after it.
- **Copying.** For every value I computed the longest run shared with the whole page text plus all meta tags. Text was lower-cased; hyphens, slashes and dashes were split; "&" was read as "and"; apostrophes inside words were joined.
  - **No value shares a run of more than 4 words.**
  - Every 4-word run is a subject term (such as "the ubiquitin proteasome system" or "alpha 1 antitrypsin deficiency") or a short frame (such as "between the brain and" or "the protein machines that").
  - The runs for each line are in the `reason` field of verdicts-a.jsonl.
- **Content.**
  - No value names a person, year, count, ranking or host.
  - Every value is one sentence starting "A" or "An".
- **Sources.**
  - The 38 new sources in range have unregistered ids.
  - Their URLs are unregistered after normalising scheme, www and the trailing slash.
  - Every cited URL in range is cited once across all 93 lines.
  - The 9 reused ids are registered at the exact cited URL.
  - Kahne's homepage and Li tDR's homepage are not registered. Only `kahnelab.chemistry.harvard.edu/contact` and `tdrlab.mgh.harvard.edu/research/` are.

## Locator overrides (one JSON object)

```json
{
  "beth-israel-deaconess-medical-center-mantzoros-lab": "Homepage, first paragraph of body text below the banner heading (an <h1> element) \"The Mantzoros Laboratory at Harvard Medical School\", beginning \"For more than\""
}
```

**Why.** The markup is `<h1 class="callout-banner__headline"><p>The Mantzoros Laboratory at Harvard Medical School</p></h1>`.

- **How the proposer's parser read it.** lxml drops the `<p>` out of the h1 and leaves the h1 empty. That parser therefore fell back to the header-region h2 "Follow us on social media", 135 source lines higher.
- **What a browser shows.** Browsers, like `html.parser`, keep the text inside the h1. So the heading a reader sees directly above the paragraph is the banner h1.
- **The anchor.** "For more than" is unique on the page.

Every other locator in lines 1–47 is correct as written. That includes the partial-paragraph locators (Marcantonio, SBL, Agudo) and the text-block locators (Alkalay h5, Banks h4, Collier h6, ViBE h4, Allan h2, Khurana list items, Sellers list). The value is unchanged.

## Reused sources in range: reuse-line verdicts

Each current line in notes.md matches `dataset/sources.json` exactly. Each widened line keeps every existing permission and exclusion.

| Line | Source ID | Verdict |
|---|---|---|
| 2 | lab-loc-beth-israel-deaconess-medical-center-alkalay-lab | Confirmed as written |
| 4 | lab-loc-beth-israel-deaconess-medical-center-bernard-lee-lab | Confirmed as written |
| 8 | lab-loc-beth-israel-deaconess-medical-center-liang-lab | Confirmed as written |
| 9 | lab-loc-beth-israel-deaconess-medical-center-mantzoros-lab | **Change**: the proposer's text names the wrong heading |
| 10 | lab-loc-beth-israel-deaconess-medical-center-marcantonio-lab | Confirmed as written |
| 14 | lab-loc-beth-israel-deaconess-medical-center-simon-lab | Confirmed as written |
| 36 | lab-loc-dana-farber-cancer-institute-joseph-mancias-lab | Confirmed as written. It also covers the replacement value, which uses the same paragraph. |
| 42 | lab-site-mass-general-brigham-allan-lab | Confirmed as written |
| 46 | lab-site-mass-general-brigham-lee-lab | Confirmed as written |

**Exact reuse line for `lab-loc-beth-israel-deaconess-medical-center-mantzoros-lab`:**

> Lab location city and state, and a short paraphrased self-description (homepage first paragraph of body text below the banner heading "The Mantzoros Laboratory at Harvard Medical School") only; no street address, room, phone or other page text.

**Optional title fix.** The registered title of `lab-site-mass-general-brigham-lee-lab` says "Lee Lab official website". The URL is the department's faculty profile page (mol.bio/faculty/176). If you want the title to match, use `Lee Lab: department faculty profile page`. The widened reuse line already says "faculty profile page".

I checked the new-source reuse lines in range against their locators, and each names the paragraph or block actually used. One exception: Mancias uses a reused source, so no new line applies. Its reuse line names the right paragraph.

## Rejected lines: exact replacements

Each replacement keeps the same source, URL and locator.

1. **dana-farber-cancer-institute-joseph-mancias-lab** (line 36)
   - **Problem.** The value ("A lab that studies pancreatic cancer.") is true but thin. The proposer's reason, "the rest of the paragraph is disease background", is wrong. The paragraph also says the lab "studies critical aspects of the biology of pancreatic cancer in order to develop novel therapeutic approaches" and lists its techniques.
   - **Replacement** (22 words; longest copied run 3, "pancreatic cancer biology" and "gene editing cell"):
     > A lab studying pancreatic cancer biology to develop new treatments, combining biochemistry, mass spectrometry proteomics, gene editing, cell biology and mouse models.
   - **Replacement ambiguity text:** `Only the lab's own statements in the paragraph (its focus, aim and techniques) are used; the location, disease statistics and background are left out.`

2. **harvard-gsd-vibe** (line 39)
   - **Problem 1.** The h4 says the lab "seeks to create knowledge that enables practitioners …". The value says "producing knowledge … that helps", which states the aim as fact.
   - **Problem 2.** "clearly defined values" adds "clearly". The block ties the values to "meaningful and sustainable … communities". It does not describe communities "grounded in" values.
   - **The block itself is fine.** It is a full mission paragraph, not a slogan, so it supports a value.
   - **Replacement** (24 words; longest copied run 4, "quantitative and qualitative approaches" and "to create knowledge that"):
     > A lab combining quantitative and qualitative approaches, seeking to create knowledge that helps built environment professionals design cities around values suited to sustainable communities.

3. **mass-general-brigham-bo-xia-lab** (line 43)
   - **Problem.** The page says "building biologically informed ML/AI models to decode genome regulation & engineer cell fates", which is a purpose. The value says "models that decode … and help engineer", which is a capability.
   - **The source is acceptable.** Using one clause from a news and recruiting line is fine here. That clause is the lab's only statement of what it builds as a whole, and the body has no other paragraph. The same text is also the page's og:description, but the citation is to the body paragraph.
   - **Replacement** (21 words; longest copied run 2):
     > A lab developing biologically informed AI and machine learning models aimed at decoding how genomes are regulated and engineering cell fates.
   - **Replacement ambiguity text:** `The paragraph is a news and recruiting line; only its clause on what the lab builds is used, with its purpose kept as an aim.`

## Ambiguity text to correct on accepted lines

The values are unaffected. The proposer's ambiguity notes, and the matching rows of notes.md, misstate the page or the record.

- **beth-israel-deaconess-medical-center-mantzoros-lab (9)**
  - **Problem.** "The nearest heading above the paragraph is a social-media heading" is a parser artifact; see the override above.
  - **Replace with:** `The paragraph sits directly below the page's banner heading (h1) "The Mantzoros Laboratory at Harvard Medical School"; the year count and 'forefront' wording are left out.`
- **bu-neidl (24)**
  - **Problem.** "the record has no host organization" is wrong. At HEAD, `subtype_details.host_organization_id` is `boston-university`.
  - **Replace with:** `The paragraph names Boston University, which matches the record's host; the value names no host.`
- **mass-general-brigham-allan-lab (42)**
  - **Problem.** "the record's host is different" is wrong. The host is `massachusetts-general-hospital`, which is the MGH the h2 names.
  - **Replace with:** `The statement is an h2 element, not a paragraph; it names an MGH center, and MGH matches the record's host; the value names no host.`
- **General claim in notes.md.** "where a paragraph names one (BIDMC, MGH, Boston University …), the record's host is either null or a different id" is not true in my range.
  - The 16 BIDMC labs have host `beth-israel-deaconess-medical-center`.
  - The BU labs have host `boston-university`.
  - Allan, Jeannie Lee and Li tDR have host `massachusetts-general-hospital`.

  No value names a host, so nothing needs to change in the data.

## Flagged cases in range

- **Head-framed text.** All four are accepted, each because the text used describes the lab's work, not the head's career:
  - **Marcantonio (10).** Only sentence 2 ("Specifically, our studies focus on …") is used.
  - **Azizoddin (27).** The opening names the head leading "a … research team focused on …". Sentence 2 is "Our research focuses on …". The name is left out.
  - **Li tDR (47).** "My research program is dedicated to unraveling …" states the program's subject. The page continues with "What we work on".
  - **Jeannie Lee (46).** The text is written as "we".
- **Taglines and headings.** All are accepted. Each block used is a full factual sentence about the lab, not a slogan:
  - Alkalay (h5 mission);
  - Banks (h4);
  - Collier (h6);
  - Allan (h2; the tagline p above it is not used);
  - ViBE (h4; rejected for wording, not for the block).

  The slogan-type lines on these pages are not used: Rosen's "Fat happens.", Meissner's "Enabling Cell Therapy …", Liang's banner, Kahne's tagline, LISH's h1 and Allan's "Transforming …".
- **mol.bio faculty profile (Jeannie Lee, 46).** This is the record's own website_url. Only the research paragraph is used. The profile's email and address block are not used, as with Blacklow in 87l. Sadreyev and Xavier are outside my range.
- **Thin values.**
  - **Tenen (15): accepted.** The subject phrase is the only non-promotional content, and it is a whole-lab statement.
  - **Mancias (36): rejected**, with the replacement above.
  - **Bo Xia (43): rejected** for the aim wording, not for thinness.
- **Cited URL differs.**
  - **Kahne (41).** The record URL answers 301 in one hop to the cited homepage.
  - **Li tDR (47).** The record's /research/ page has only headings, a keyword line and a link to the homepage on the same host, which the line cites.

  Both are accepted.
- **Adamopoulos (1): accepted.** The "including how cytokines and growth factors control … osteoclasts" clause comes from the paragraph's own explanation of the osteoimmunology field the lab says it studies. The lab's stated cytokine and bone-homeostasis work sits within it.

## Optional wording (not grounds to reject)

- **Hantel (25).** The accepted value compresses "patient access to and participation in clinical research" to "access to research". If you want it tighter (26 words; longest copied run 4):
  > A lab applying health services methods to ethical problems in cancer research and care, such as patient access to clinical research, climate change and clinical AI.
- **Banks (3).** "related" in "obesity and related metabolic disorders" is a mild qualifier. Removing it creates a 5-word copied run, "of obesity and metabolic disorders", so keep it as is.

## Not done

- I did not review lines 48–93, `held.json` or the other reviewer's verdicts.
- Read only: I changed no records, sources, receipts, scripts or git state. In this folder I wrote only `verdicts-a.jsonl` and `review-notes-a.md`.
- Scratch folder: `<scratch>/reviewer-93a/`. It holds:
  - `pages/` (the 47 fetched pages) and `meta.tsv` (fetch log);
  - `extra/` (the Kahne and Li tDR record-URL fetches);
  - `blocks/` (parsed text blocks for each page);
  - `runs.txt` (copied runs for each value);
  - `scripts/`.
