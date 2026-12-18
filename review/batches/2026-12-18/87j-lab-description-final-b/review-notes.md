# Review notes: batch 87j, lab `description` (final b)

Independent reviewer, 2026-12-18.

## Result

- **15 accepted.**
- **1 rejected, with an exact replacement:** mit-media-lab-viral-communications.
- **Locators:** none needs an override.
- **Reuse lines:** three reused lines need widening (exact text below). The 13 new entries are fine as written.

## State checked

- **Branch and HEAD.** The branch is `overnight/2026-12-18-dataset-batches`. The base and HEAD are both `1105c35`.
- **Field state.** At HEAD all 16 records have `description.value` null, empty evidence and `value_status.description` `not_researched`.
- **`scripts/check_proposals.py`:** "16 candidate lines pass format checks".
- **Schema.** All 16 records validate against `dataset/record.schema.json` in memory, with the value and evidence written in.
- **Sources.**
  - Each cited URL matches exactly one entry: 13 match `new-sources.json` and 3 match the reused entries.
  - No new ID is taken, and no new URL is registered exactly or as a www or trailing-slash variant.

## Fetches

- **Method.** I fetched each cited URL once with curl, at 11:29:23–25 UTC:
  - a generic desktop Chrome User-Agent with no contact details;
  - a new, empty scratch folder;
  - no browser, no sec.gov.
- **Result.** All 16 returned HTTP 200 with no redirect. None was a challenge page: no `sgcaptcha`, "Just a moment", `cf-chl` or "verify you are human".
- **Reading.** I parsed the `<p>` and heading elements with a standard-library parser, skipping the navigation, header, footer and scripts. On the six Squarespace pages, my parse finds the same paragraphs that the proposer's regex found.

## Paragraphs that are not the first on the page

Each of these locators names exactly the paragraph used:
- **hata:** the second paragraph, after the one-sentence mission statement ("The mission of the Hata laboratory …").
- **barecka:** the paragraph under the "Mission" label on the "Who we are" page, after the Core Values section.
- **vision-laboratory:** the first full paragraph, after the one-line quotation at the top.
- **miyamoto:** the first full paragraph under the "welcome" heading. The affiliation line and the "In Pursuit of Precision Medicine" heading come before it.
- **The three Media Lab groups:** the first text paragraph under each quoted heading. The image credit and licence lines that come before it are not quoted; some of them carry a person's name.
- **henske:** the first full paragraph describing the lab. It comes after the news links and the lab head's name-and-title line.
- **nehs:** the paragraph after the "Research Focus:" label.

## Headings with a name

- **nehs:** the heading above the paragraph gives the lab head's name and title. The locator describes that heading without quoting it.
- **barrett:** the quoted heading, "RESPIRATORY IMMUNOLOGY LAB Linking discovery to respiratory health", is the lab's own tagline and holds no person's name. The name-and-title line below it is described, not quoted.
- **henske:** the name-and-title line is described, not quoted.

No value carries a person's name.

## The rejection

**mit-media-lab-viral-communications.** The page says its systems are "intended to inspire and encourage to help people create new perspectives and ideas". The value's "which help people form new ideas and perspectives" turns that intent into a fact. The locator is right, and the page's own name for the systems is rightly left out.

Replacement, using the same locator:

**"A lab that builds AI interfaces and systems for exploration, learning and speculation, meant to help people form new ideas and perspectives, with a growing focus on giving people control over how they interact with platforms and algorithms."**

Its longest shared run is "giving people control over" (4 words).

## Other lines

- **Promotion is dropped.** Examples: "greatest" (hks), "pioneering" (molecular-machines), "cutting edge" (medoff), "novel" (miyamoto), the "will guarantee a positive future" claim (dmas) and the "real-world impact" sentence (barecka).
- **Aims stay aims:** hata, barecka, dmas, knowledge-discovery, barrett, elia and miyamoto.
- **barrett, "health" for "homeostasis".** This is the same rendering accepted for the mills lab in 87d.
- **Hosts.**
  - vision-laboratory names Northeastern University, which is the record's host.
  - No other value names a host.
- **Host leads** for separate lines:
  - Elia: the paragraph itself says the lab is part of Massachusetts General Hospital, but the record's host is null.
  - Miyamoto: the page's affiliation line names Massachusetts General Hospital, but the record's host is null.
- **Copied runs.** I measured them in lowercase, with punctuation removed and hyphenated words split. Every run is 4 words or fewer. The 4-word runs are subject terms or plain phrases:
  - "protein and drug design"
  - "giving people control over"
  - "to a circular economy"
  - "diseases such as asthma"
  - "the DNA damage response"
  - "chronic obstructive pulmonary disease"
  - "asthma, idiopathic pulmonary fibrosis"
  - "influenza … using animal models", which crosses a sentence break on the page
  - "prostate and bladder cancer"

## Reuse lines

### Three reused sources: widen before applying

These follow the 87g lab-site wording and the existing `lab-loc` wording (for example `lab-loc-beth-israel-deaconess-medical-center-benitez-lab`).

- **`lab-site-mass-general-brigham-barrett-lab`**
  - Now: "Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; no other page text or media."
  - New: **"Host affiliation restated as an organization ID, and a short paraphrased self-description (homepage first full paragraph); a short identifying phrase quoted in the locator; no other page text or media."**
- **`lab-site-mass-general-brigham-medoff-lung-immunology-lab`**
  - Now: "Host affiliation restated as an organization ID, and the lab's location city and state; a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media."
  - New: **"Host affiliation restated as an organization ID, the lab's location city and state, and a short paraphrased self-description (homepage opening paragraph); a short identifying phrase quoted in the locator; no street address, room, other page text, contact details or media."**
- **`lab-loc-mass-general-brigham-miyamoto-lab`**
  - Now: "Lab location city and state only; no street address, room, phone or other page text."
  - New: **"Lab location city and state, and a short paraphrased self-description (homepage first full paragraph) only; no street address, room, phone or other page text."**

### 13 new entries: fine as written

- Each reuse line names the paragraph actually used. For example:
  - "(Research page second paragraph)" for hata;
  - "(homepage research-focus paragraph)" for nehs;
  - "(homepage first text paragraph)" for the Media Lab groups;
  - "('Who we are' page Mission paragraph)" for barecka.
- All 13 have `source_type` `official_organization_page` and `checked_on` 2026-12-18.
- `org-page-mit-media-lab-viral-communications-home` stays valid for the replacement value.
