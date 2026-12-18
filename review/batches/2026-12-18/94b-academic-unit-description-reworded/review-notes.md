# Review notes: batch 94b (reworded academic-unit descriptions)

Independent second reviewer, 2026-12-18. I did not read the batch 94 review notes or the earlier reviewer's or proposer's scratch folders. I read only this batch's folder, the two records, `dataset/sources.json` and the live pages.

**Result: 1 accepted (bc-computer-science), 1 rejected (harvard-seas-applied-math).** The Harvard line breaks the "aims stay aims" rule. An exact replacement is given below.

## Method

- Fetched both cited URLs with curl and a generic browser User-Agent (no contact details in any header) at 2026-12-18 18:09:14 UTC. Both returned HTTP 200 with no redirect and no bot check.
  - The BC HTML sha256 (f23363d1dc245ae0…) matches the proposal.
  - The Harvard HTML sha256 is b138d5e880c12ee1…, not the proposal's 7a9b87e0…. The cited heading and paragraph are as the locator describes, so the difference is elsewhere in the page (it is a Drupal page with rotating story blocks).
- Turned the HTML into a list of headings and paragraphs, and read the raw HTML around each cited paragraph to check the locator.
- Worked out the longest run of consecutive words each value shares with its paragraph. I lowercased both texts and ignored punctuation, and took the paragraph text from the fetched HTML, not from the proposal. For Harvard I also checked against the first paragraph under the same heading.
- Checked both records at HEAD ebacda78 (the base commit). Both have `description` null and `value_status.description` `not_researched`.
- Checked `dataset/sources.json` at HEAD after normalising scheme, `www` and trailing slashes. Neither URL is there, and neither new source id is either. The only nearby entry is `org-page-bc-computer-science-location`, which is a different page (the BC contact page). Both titles follow the "Display name (Parent): …" pattern of the existing unit pages and match each page's own heading. Both reuse lines say exactly what is reused.

## Findings

### bc-computer-science: accepted

- **Page:** the department's own landing page on bc.edu. It is the record's `website_url`.
- **Locator:** exact. The paragraph is the first `<p>` in `main#pagecontent` (`div.bc-text`). There is no h1–h3 heading before it; the first h3, in the news block, is empty.
- **Parent and designation:** the paragraph names "Computer Science Department at Boston College", so naming Boston College is allowed. "Computer science department" is the unit's own designation.
- **Accuracy:**
  - "Faculty do research in areas such as …" restates "Faculty members maintain active programs of research … in a variety of specialties, including …". All five areas are in that list. "Computing ethics" stands for "ethical issues in computing". Since the list follows "such as", naming a subset is fine. The notes.md grammar change ("do research in") is right: these are research specialties.
  - "Educates students" restates education "for our students". It leaves out the promotional "challenging and exciting" and the aim "advancing the state of the art". I don't count it as an aim turned into an achievement: the paragraph takes the department's own students as given, and only the quality of their education is the commitment.
- **Form:** one grammatical sentence starting "A". No promotion, people's names, years or counts.
- **Longest shared run:** 3 words: "computer science department" and "natural language processing" (a subject term).
- **Optional, if a stricter reading is wanted:** "A Boston College computer science department committed to educating its students, whose faculty do research in areas such as natural language processing, programming languages, data visualization, data mining and computing ethics." This is not needed for acceptance.

### harvard-seas-applied-math: rejected (wording)

- **Page:** the unit's own page on the SEAS site. It is the record's `website_url`.
- **Locator:** exact. The paragraph is the second `<p>` under h2 "What is Applied Mathematics?", directly after h1 "Applied Mathematics".
- **What passes:**
  - Dropping "Harvard SEAS" is right, because the cited paragraph names only "the University".
  - "Unit" is defensible. No visible page text gives a kind noun: there is no "department" or "area" in the body, and "teaching-area" appears only in CSS class names and link parameters.
  - "Studying how models relate to observations" restates "the study of relations between models and observations".
  - No promotion, names, years or counts. The longest shared run is 3 words ("faculty and students", "and control phenomena").
- **Why rejected (aims stay aims):** the paragraph says faculty and students "seek to quantitatively describe, predict, design and control phenomena". The proposal's "use mathematics to model, predict and control phenomena" states that aim as something they do. In particular, it says they control phenomena. The 91b review set the precedent of keeping "seeks to" as "aims to".

## Replacement text

For `harvard-seas-applied-math`, with the same source, locator and new-source entry:

> An applied mathematics unit whose faculty and students aim to describe, predict and control phenomena quantitatively, studying how models relate to observations.

I checked this against the same paragraph. The longest shared run is 3 words ("faculty and students", "and control phenomena"). Against the first paragraph under the heading, the longest run is 1 word. It is one sentence starting "An", and it names no parent.

The `org-page-harvard-seas-applied-math-home` source entry is accurate as written and can be registered when the replacement line is accepted.
