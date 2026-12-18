# Batch 93 review B: proposal lines 48–93

This is an independent review of the second half of the batch (46 lines, Mahmood to Shared Waters, in file order). Reviewer A has lines 1–47. I did not read the proposer's scratch folder or reviewer A's files. I reopened every page myself. Model agreement is not validation.

**Verdict: 42 accepted and 4 rejected.** Each rejected line has an exact replacement below. None is needs_more_evidence or conflict.

Before applying:
- 6 Media Lab lines need locator overrides, and 6 new sources need new reuse wording to match them (JSON and table below).
- All 7 reused sources in this range keep every exclusion in their widened reuse lines; they are confirmed as written.
- The proposer's notes get some hosts wrong (see "Host claims"). No value names a host, so no value changes because of this.

## Method

- **Fetching.**
  - I fetched each cited URL once with curl, with a generic desktop-browser User-Agent and no contact details in any header, from 2026-12-18 18:00:02 to 18:00:58 UTC, about one request a second.
  - All 46 returned HTTP 200 with no redirect. `https://manetschlab.com` ended at the same URL with a slash.
  - I used no browser and fetched nothing from sec.gov.
  - Bot checks: none. "captcha" appears only in the Squarespace site settings (`captchaSettings`, `recaptchaEnterpriseContext`) on INTERACT, Wong and Shared Waters, and each of those pages served its full text.
- **Parsing.**
  - I parsed each page with `python3 -I` in my own scratch folder, with scripts, styles and noscript removed and headers kept.
  - For every locator I checked the heading, the ordinal of the paragraph among non-empty `<p>` elements after the nearest h1–h3, and the first words, and I read the blocks before and after.
- **Copying.**
  - I compared each value with the whole page text plus all meta tag contents. The text was lower-cased, "&" was read as "and", and apostrophes inside words were joined. I ran the check twice: once with hyphens split and once with hyphens joined.
  - The longest run is 4 words in every line, with one exception. In Conformable Decoders, the joined-hyphen check finds the 5-word subject term "micro- and nanoscale electromechanical systems", which the rules allow.
  - Every rewording below has a longest run of 4 words or fewer, checked the same way.
- **Record state.**
  - HEAD moved during the review from a459deb to `161d6a1`, which merges batches 91, 95 and 91b.
  - `git diff --name-only a459deb HEAD` touches none of the 46 records.
  - Each record still has `description.value` null, `evidence` empty, and `value_status.description` `not_researched`.
  - Each cited URL equals the record's `website_url`.
- **Sources.**
  - The 39 new sources in this range have unregistered ids and URLs. I normalised the trailing slash, www and http/https before comparing.
  - The 7 reused sources are registered at the exact cited URLs.
  - Each URL is cited once in the whole batch.
- **Earlier holds.** I read batch 87's held.json for the flagged taglines, so that wording held there as a slogan isn't brought back in another element.

## Tally

| Verdict | Count | Lines |
|---|---|---|
| accepted | 42 | all others |
| rejected | 4 | 56 Castro, 73 Camera Culture, 82 Signal Kinetics, 85 Cryptoeconomics |

## Flagged cases in this range

- **Head-framed text: all accepted.** Each paragraph describes the lab's research, not the head's career.
  - Carlson ("my research program"), Higgins ("I study … The research combines …"), Xavier ("My lab focuses on") and Bouma (p2 "My focus in this area", p4 "Our work") are first person but about the research.
  - Hasan's paragraph is third person ("her lab"). The biography paragraphs before it are not used.
- **Taglines and headings: all accepted.** Each is a factual statement of what the lab studies.
  - **Tokuda:** the one-line paragraph names image guidance plus robotic assistance. Batch 87 held only the meta tag "Tokuda Lab's Website."
  - **Design Intelligence:** the h1 is word for word the meta tag that batch 87 held as "a tagline or slogan". In my judgement it is not a slogan: it says what the lab does (embodying AI and physical interaction with it). It is the only describing text on the page.
  - **Nano-Cybernetic Biotrek:** the h2 statement is used. Batch 87's held meta tag is the different h1 slogan.
  - **Allen Center (h5) and Shared Waters (h4):** both are plain statements.
- **Camera Culture: rejected.** The value restates the h1 slogan, which batch 87 held as the meta tag.
- **mol.bio faculty profiles (Sadreyev and Xavier): both accepted.** The research paragraph is about the group ("we", "my lab"), and only that paragraph is used. This follows the treatment of Blacklow in 87l.
- **Partial-paragraph locators.**
  - Opera of the Future: right as written.
  - Space Enabled: right as written. "UN" comes from its second sentence, which is part of the goals' official name.
  - Conformable Decoders: too narrow. The value also uses the fourth sentence and the first sentence's list of patterns, so it needs the override below.
- **List-item locators.** LMP's three-goal list and Weissleder's first list item are both right.
  - In Weissleder, p1 is the lead-in "The lab's overall goal is to:", so "second paragraph" is correct.
  - LMP's goals are given as ongoing work ("developing …, applying …, educating …") with no claimed results. That is the standard used before ("focused on developing" accepted; "develops" stated as fact rejected).

## Locator overrides

Media Lab overview pages put image-credit and caption `<p>` elements, sometimes repeated, above the overview text.
- On my parse, Affective Computing, Conformable Decoders, Constructive Communication, Responsive Environments and Signal Kinetics are the fifth non-empty `<p>` under the h1, not the fourth.
- Each anchor is unique, but an ordinal-free locator is safer.
- Camera Culture's override goes with its rewording.

Opera of the Future and Space Enabled count fourth on my parse too, so they need no change.

```json
{
  "mit-media-lab-affective-computing": "Overview page, first paragraph of the group's overview text (after the \"In this Group:\" and \"Group Contact:\" labels; the image-credit and caption paragraphs above it are not counted), beginning \"The Affective Computing\" (under the h1 heading \"Advancing human wellbeing by developing new ways to communicate, understand, and respond to emotion\")",
  "mit-media-lab-camera-culture": "Overview page, first and second paragraphs of the group's overview text (after the \"In this Group:\" and \"Group Contact:\" labels; the image-credit and caption paragraphs above them are not counted), beginning \"The Camera Culture\" (its second sentence) and \"The group conducts\" (its first sentence) (under the h1 heading \"Making the invisible visible–inside our bodies, around us, and beyond–for health, work, and connection\")",
  "mit-media-lab-conformable-decoders": "Overview page, first paragraph of the group's overview text (after the \"In this Group:\" and \"Group Contact:\" labels; the image-credit and caption paragraphs above it are not counted), beginning \"We live in\" (its third and fourth sentences, with the kinds of pattern listed in its first sentence) (under the h1 heading \"Converting the patterns of nature and the human body into beneficial signals and energy\")",
  "mit-media-lab-constructive-communication": "Overview page, first paragraph of the group's overview text (after the \"In this Group:\" and \"Group Contact:\" labels; the image-credit and caption paragraphs above it are not counted), beginning \"Informed by years\" (under the h1 heading \"Prototyping a better future for communication through human-led, AI-assisted systems for collective listening, understanding, and action\")",
  "mit-media-lab-responsive-environments": "Overview page, first paragraph of the group's overview text (after the \"In this Group:\" and \"Group Contact:\" labels; the image-credit and caption paragraphs above it are not counted), beginning \"We explore how\" (under the h1 heading \"Augmenting and mediating human experience, interaction, and perception with sensor networks\")",
  "mit-media-lab-signal-kinetics": "Overview page, first paragraph of the group's overview text (after the \"In this Group:\" and \"Group Contact:\" labels; the image-credit and caption paragraphs above it are not counted), beginning \"The Signal Kinetics\" (under the h1 heading \"Inventing, building, and deploying wireless sensor technologies to address complex problems in society, industry, and ecology\")"
}
```

### New-source reuse lines to change with these overrides

| Source | Exact `reuse` |
|---|---|
| `org-page-mit-media-lab-affective-computing-overview` | Name, link and a short paraphrased self-description (overview page, first paragraph of the group's overview text after the "Group Contact:" label) only; no other page text. |
| `org-page-mit-media-lab-camera-culture-overview` | Name, link and a short paraphrased self-description (overview page, first and second paragraphs of the group's overview text after the "Group Contact:" label) only; no other page text. |
| `org-page-mit-media-lab-conformable-decoders-overview` | Name, link and a short paraphrased self-description (overview page, first paragraph of the group's overview text after the "Group Contact:" label) only; no other page text. |
| `org-page-mit-media-lab-constructive-communication-overview` | Name, link and a short paraphrased self-description (overview page, first paragraph of the group's overview text after the "Group Contact:" label) only; no other page text. |
| `org-page-mit-media-lab-responsive-environments-overview` | Name, link and a short paraphrased self-description (overview page, first paragraph of the group's overview text after the "Group Contact:" label) only; no other page text. |
| `org-page-mit-media-lab-signal-kinetics-overview` | Name, link and a short paraphrased self-description (overview page, first paragraph of the group's overview text after the "Group Contact:" label) only; no other page text. |

The other 33 new sources in this range are fine as written. Each one names the paragraph its value uses.

## Reused sources in this range

All 7 widened lines in notes.md keep every permission and exclusion of the current line, add only a paraphrased self-description from the named text, and allow no meta tag. **Confirmed as written:**

| Source | Verdict |
|---|---|
| `lab-loc-mass-general-brigham-mahmood-lab` | confirmed. The page's Contacts block has a street address, and the line keeps "no street address, room, phone". |
| `lab-site-mass-general-brigham-sadreyev-lab` | confirmed |
| `lab-loc-mass-general-brigham-wesemann-lab` | confirmed |
| `lab-loc-massachusetts-general-hospital-evans-lab` | confirmed. The paragraph itself names a building, and the line keeps "no street address, room". |
| `lab-loc-ragon-institute-of-mass-general-brigham-mit-and-h-4` | confirmed. The footer has a street address, which stays excluded. |
| `lab-loc-tufts-allen-center` | confirmed. An optional simplification without the nested brackets: `Lab location city and state, and a short paraphrased self-description (homepage h5 text block below the h4 heading "Reading and Writing the Morphogenetic Code") only; no street address, room, phone or other page text.` |
| `lab-loc-tufts-university-shared-waters-lab` | confirmed |

## Rejected lines: exact replacements

1. **56 `massachusetts-general-hospital-castro-lab`**
   - **Locator:** same as proposed.
   - **Problem:** the page says "We focus on solid tumors with an emphasis on highly lethal subtypes such as ovarian cancers". The value narrows the focus to "lethal solid tumors".
   - **Replacement** (longest run 4): `A translational oncology lab running early-stage clinical studies drawing on systems biology, nanotechnology and biomarker-guided therapy, focused on solid tumors, especially highly lethal kinds such as ovarian cancer.`
2. **73 `mit-media-lab-camera-culture`**
   - **Locator:** the override above.
   - **Problem:**
     - The value is built on the h1 slogan, which batch 87 held as the description meta tag.
     - It states the goal ("The goal is to create …") as current work with platforms "that reveal hidden things".
     - It adds "social" to "connection".
   - **Replacement** (longest run 2): `A research group that aims to create new computational and sensing platforms, working across physical, digital and global domains such as sensors, health technology, automated machine learning, mapping and autonomous mobility.`
3. **82 `mit-media-lab-signal-kinetics`**
   - **Locator:** the override above.
   - **Problem:**
     - "ocean IoT" became "ocean monitoring", a narrower term the page does not use.
     - "aim to address complex problems in" became "for uses in".
   - **Replacement** (longest run 4): `A research group inventing wireless technologies for connecting to, sensing and perceiving the physical world, aimed at problems in robotics, perception, human-computer interaction and the ocean internet of things.`
4. **85 `mit-sloan-cryptoeconomics`**
   - **Locator:** same as proposed.
   - **Problem:** the page says "applications that can be built by combining cryptography with economic incentives". The value drops "can be", the same kind of hedge loss rejected for Burns in 87l.
   - **Replacement** (longest run 4): `A lab researching cryptoeconomics, which draws on computer science and economics to study the decentralized markets and applications that pairing cryptography with economic incentives makes possible.`

## Optional wording on accepted lines (not grounds to reject)

- **49 Pourquié:** "embryonic" is not in the paragraph, though it is definitional for the segmentation clock, and the page uses "embryonic" elsewhere. Tighter text (longest run 4): `A lab studying how the musculoskeletal axis of vertebrates takes shape, from the segmentation clock through to the muscles and vertebrae.`
- **51 Tokuda:** "medical" is implied by "clinical" but is not in the line. Tighter text (longest run 2): `A lab working to improve clinical outcomes by combining image guidance with robotic assistance.`
- **76 Cyborg Psychology:** the value covers the first of the page's three strands (invent, investigate, inspire). It does not claim to cover them all, so it is acceptable.
  - A fuller sentence would use the first and second paragraphs under "Our Research Approach:" (longest run 3): `A research group that invents personalized AI systems grounded in psychology and behavioral science to support learning, critical thinking and decision-making, and studies how AI changes the way people think, feel and behave.`
  - Using it needs the locator to add the second paragraph, beginning "We investigate emerging".

## Host claims in the proposer's notes (no value change)

notes.md line 19 says that where a paragraph names MIT or Tufts, "the record's host is either null or a different id". The per-line ambiguity texts repeat this. At HEAD that is wrong for four records:

| Line | Record | Ambiguity text says | Actual host at HEAD |
|---|---|---|---|
| 70 | `mit-arch-design-intelligence` | different or unset | `mit` |
| 71 | `mit-lmp` | no host organization | `mit` |
| 92 | `tufts-allen-center` | no host organization | `tufts-university` |
| 93 | `tufts-university-shared-waters-lab` | no host organization | `tufts-university` |

- None of the 46 values names a host, so all four values are fine as written. Leaving a matching host out is allowed.
- Correct or drop those ambiguity texts and the notes.md sentence if they go into receipts.
- In lines 1–47, the BU and BIDMC cases (e.g. bu-neidl) are reviewer A's to check.

## Scratch

All files are under `<scratch>/reviewer-93b/`:
- **`pages/`:** the 46 fetched pages, plus `meta.tsv` with the time, status, final URL, redirects and sha256 prefix of each fetch.
- **`compare.txt`:** each line's paragraph context and longest runs.
- **`scripts/`:** the parser, the run checker and the verdict writer.
- **`rewords.json`:** the replacement and optional sentences, with their run checks.
