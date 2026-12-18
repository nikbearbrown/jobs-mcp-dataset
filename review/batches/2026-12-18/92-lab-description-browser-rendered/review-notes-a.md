# Batch 92 review A: proposal lines 1 to 37

Independent review, 2026-12-18. Model agreement is not validation: I reopened every page myself.

## Summary

- **Accepted: 33.** One of these (Kahle) needs a required locator override. Shin has a recommended override.
- **Rejected: 4.** Lindvall, Liu Research Group, Haobo Li and Rahimi. Exact replacement sentences are below.
- **Needs more evidence / conflict: 0.** Every line was reviewed in time.
- **Main finding: the "scripts required" note is wrong for all 37 lines.** Every value is supported by text that is already in the cited page's served HTML.
  - The release note on every line says "scripts required; curl showed no paragraph text", or for the nine linked-page lines, that the homepage needed scripts.
  - My curl fetch (generic desktop browser User-Agent) found every cited anchor in the served HTML, at the position the locator names, except Kahle.
  - The value can stand, but the provenance note should not. Exact replacement `release_or_version` text for all 37 lines is below. Apply it before merging, or the coordinator can rule on it.
- **Reuse lines.** All 8 reused sources in this range keep every existing exclusion. But "paragraph named in the locator" is ambiguous for them, because each source's existing citation names an address block or the page title. Exact tightened lines are below.

## Method

- **Fetching.** I curled all 37 cited URLs once, at about 2 a second, on 2026-12-18 between 18:16:39 and 18:17:25 UTC.
  - I used a generic desktop browser User-Agent and sent no contact details.
  - All 37 returned HTTP 200, with no redirect and no bot check.
  - I also curled the 9 homepages of the linked-page lines at 18:25 UTC. Each links to the cited page, and none has a lab-level paragraph in its served HTML. Shin's homepage has only news and the address.
- **Parsing.** I parsed each page with `python3 -I` in my scratch folder. I listed h1 to h6, <p>, <li> and <blockquote> in document order, checked each locator's position, anchor and heading, and read the cited text in full.
- **Copying.** For every line I computed the longest shared word run against the whole served text: body, title and meta description, lower-cased, punctuation dropped, with hyphens both split and joined.
- **Browser.** No line needed the browser to read the cited text. I used my own tab only to confirm rendered positions and copied runs on the script-built (Wix, Squarespace, WordPress, Weebly) pages and on the re-check list. Each check ran a small in-page script, so no page text left the page. The checks:
  - Kahle, at 18:23:35 UTC: positions and runs.
  - Rahimi, at 18:24:01: the 7-word run is confirmed.
  - Haobo Li Research, at 18:24:13.
  - Liu group, at 18:24:21.
  - Shin Research, at 18:24:29.
  - Bar-Peled Research, Mansour Research, Ott Our Science and Hill, at 18:25:03 to 18:25:06.
  - Rendered and served text gave the same longest runs on every page. I closed the tab afterwards.
- **Records.** HEAD is `5d6bff0`. `git diff ebacda7 HEAD` touches none of the 37 records. Each has `description.value` null and `value_status.description` "not_researched". Each cited page is the record's `website_url`, or for 9 lines a same-site page that the homepage links to.
- **Sources.**
  - The 29 new source ids and URLs are unregistered in `dataset/sources.json` (scheme, `www.` and trailing slash normalised), and each URL is cited once in the batch.
  - The 8 reused sources are registered at the exact cited URLs.
  - No other pending batch folder (93 to 96) cites any of these URLs.
- **Content rules.**
  - No value in this range names a host, a person, a year, a count or a ranking.
  - Aims stay aims: David Liu, Griffin, Barbie, Jennifer Brown, Fichorova, Whited and Mansour.
  - Chen's paragraph names the Broad Institute, but the record has no host, and the value names none.

## Tally

| Verdict | Count | Lines |
|---|---|---|
| accepted | 33 | all others |
| rejected | 4 | 4 Lindvall, 18 Liu Research Group, 24 Haobo Li, 34 Rahimi |
| needs_more_evidence | 0 | |
| conflict | 0 | |

## Rejected lines: exact replacement sentences

Each keeps the same source and locator, and each was re-checked for copied runs against the served page (Liu, Haobo Li and Rahimi also against the rendered page).

- **4 `dana-farber-cancer-institute-charlotta-lindvall-lab`.** The page says "interactions"; the value narrowed it to "conversations". Longest copied run: 4 ("scalable quality improvement programs").
  > A computational palliative care lab using natural language processing and deep learning to extract information from interactions between clinicians and patients, toward scalable quality-improvement programs.
- **18 `harvard-university-liu-research-group`.** The tagline says the lab works to "enable" new therapeutics; the value said it develops them. The reordering also removes a 5-word run across two area names. Longest copied run: 4 ("chemistry and evolution to").
  > A lab that combines chemistry and evolution to probe biology and enable new therapies, working on genome editing, DNA-templated synthesis, and protein evolution and delivery.
- **24 `mass-general-brigham-haobo-li-lab`.** The page's topic is organ crosstalk in age-related and metabolic-related disease, not aging itself. Longest copied run: 4 ("organ crosstalk in age").
  > A lab studying RNA in heart failure and cardiac hypertrophy, how exercise benefits the heart and brain, and organ crosstalk in age-related and metabolic disease.
- **34 `mass-general-brigham-rahimi-lab`.** The value shares the 7-word run "CD4+ T cell fate and type 2" with the page's own sentence frame. This line is on the proposer's re-check list. Longest copied run in the replacement: 3 ("type 2 immune").
  > A lab studying how allergens shape type 2 immune responses and CD4+ T cell fates in vivo, using microscopy, mouse genetics, multi-omics and cellular immunology.

## Locator overrides (one JSON object)

- **Kahle: required.** The locator says "second and third" paragraphs under the H1. Served and rendered, they are the first and second.
- **Shin: recommended.** The anchor "The Shin Lab" also begins the address line (p2) just above the cited paragraph. The position already disambiguates, but the longer anchor stops the locator pointing at an address.
- **Already in `checked_locator`.** Both overrides are written there in verdicts-a.jsonl. Every other line's `checked_locator` is the proposer's locator, confirmed as written.

```json
{
  "mass-general-brigham-kahle-lab": "Rendered in a browser 2026-12-18 17:50 UTC: Home page, the first and second paragraphs under the H1 heading \"About Our Research\", beginning \"The Kahle Lab conducts\" and \"We are interested in\"",
  "mass-general-brigham-shin-lab": "Rendered in a browser 2026-12-18 17:54 UTC: Research page (linked from the homepage, whose rendered body has only news), the paragraph directly under the H2 heading \"Shin Laboratory\" (the third non-empty <p> in document order), beginning \"The Shin Lab uses a multi-disciplinary approach\""
}
```

The proposer counts <p> positions in document order, as their notes say. So "third non-empty paragraph under the H1" (Morton) and "second and third ... under the H1" (Fichorova) mean document positions 3, and 2 and 3. Both are correct by that convention, and both anchors are unique, so I give no override for them.

## Release notes: exact replacement `release_or_version` (one JSON object, all 37 lines)

The current text says scripts were required and that curl showed no paragraph text. For every cited page in this range, the cited text is in the served HTML. The replacements keep the proposer's browser read time and add mine. For the nine linked-page lines, the homepages indeed have no lab-level paragraph, but that is true of their served and rendered text alike, so "scripts required" is not supported there either.

```json
{
  "beth-israel-deaconess-medical-center-heng-lab": "Live page read in a browser 2026-12-18 17:41 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "beth-israel-deaconess-medical-center-kahn-lab": "Live page read in a browser 2026-12-18 17:42 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "beth-israel-deaconess-medical-center-snyder-lab": "Live page read in a browser 2026-12-18 17:42 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "dana-farber-cancer-institute-charlotta-lindvall-lab": "Live page read in a browser 2026-12-18 17:42 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "dana-farber-cancer-institute-david-barbie-lab": "Live page read in a browser 2026-12-18 17:43 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "dana-farber-cancer-institute-david-liu-lab": "Live page read in a browser 2026-12-18 17:43 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "dana-farber-cancer-institute-gabriel-griffin-lab": "Live page read in a browser 2026-12-18 17:43 UTC, after the record's homepage showed no lab-level paragraph; the cited text is also in this page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "dana-farber-cancer-institute-haribabu-arthanari-lab": "Live page read in a browser 2026-12-18 17:44 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "dana-farber-cancer-institute-jennifer-brown-lab": "Live page read in a browser 2026-12-18 17:44 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "dana-farber-cancer-institute-kai-wucherpfennig-lab": "Live page read in a browser 2026-12-18 17:44 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "dana-farber-cancer-institute-margaret-a-shipp-lab": "Live page read in a browser 2026-12-18 17:44 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "dana-farber-cancer-institute-myles-brown-lab": "Live page read in a browser 2026-12-18 17:45 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "dana-farber-cancer-institute-r-coleman-lindsley-lab": "Live page read in a browser 2026-12-18 17:45 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "dana-farber-cancer-institute-ravindra-uppaluri-lab": "Live page read in a browser 2026-12-18 17:45 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "dana-farber-cancer-institute-rizwan-romee-lab": "Live page read in a browser 2026-12-18 17:46 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "dana-farber-cancer-institute-sarah-hill-lab": "Live page read in a browser 2026-12-18 17:46 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "harvard-chen-lab": "Live page read in a browser 2026-12-18 17:46 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "harvard-university-liu-research-group": "Live page read in a browser 2026-12-18 17:47 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "harvard-whited-lab": "Live page read in a browser 2026-12-18 17:47 UTC, after the record's homepage showed no lab-level paragraph; the cited text is also in this page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "mass-general-brigham-bar-peled-lab": "Live page read in a browser 2026-12-18 17:48 UTC, after the record's homepage showed no lab-level paragraph; the cited text is also in this page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "mass-general-brigham-borges-lab": "Live page read in a browser 2026-12-18 17:48 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "mass-general-brigham-cynthia-morton-lab": "Live page read in a browser 2026-12-18 17:48 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "mass-general-brigham-genital-tract-biology-research-lab": "Live page read in a browser 2026-12-18 17:49 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "mass-general-brigham-haobo-li-lab": "Live page read in a browser 2026-12-18 17:49 UTC, after the record's homepage showed no lab-level paragraph; the cited text is also in this page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "mass-general-brigham-hwang-lab": "Live page read in a browser 2026-12-18 17:49 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "mass-general-brigham-jan-lab": "Live page read in a browser 2026-12-18 17:50 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "mass-general-brigham-kahle-lab": "Live page read in a browser 2026-12-18 17:50 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "mass-general-brigham-laboratory-for-bio-micro-devices": "Live page read in a browser 2026-12-18 17:51 UTC, after the record's homepage showed no lab-level paragraph; the cited text is also in this page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "mass-general-brigham-lai-lab": "Live page read in a browser 2026-12-18 17:51 UTC, after the record's homepage showed no lab-level paragraph; the cited text is also in this page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "mass-general-brigham-mansour-lab": "Live page read in a browser 2026-12-18 17:51 UTC, after the record's homepage showed no lab-level paragraph; the cited text is also in this page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "mass-general-brigham-neuroscience-statistics-research-lab": "Live page read in a browser 2026-12-18 17:52 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "mass-general-brigham-ogino-lab": "Live page read in a browser 2026-12-18 17:52 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "mass-general-brigham-ott-lab": "Live page read in a browser 2026-12-18 17:52 UTC, after the record's homepage showed no lab-level paragraph; the cited text is also in this page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "mass-general-brigham-rahimi-lab": "Live page read in a browser 2026-12-18 17:53 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "mass-general-brigham-rezende-lab": "Live page read in a browser 2026-12-18 17:53 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "mass-general-brigham-sen-lab": "Live page read in a browser 2026-12-18 17:53 UTC; the cited text is also in the page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)",
  "mass-general-brigham-shin-lab": "Live page read in a browser 2026-12-18 17:54 UTC, after the record's homepage showed no lab-level paragraph; the cited text is also in this page's served HTML (curl re-check 2026-12-18 18:16 to 18:17 UTC)"
}
```

## Reused sources in this range: reuse-line verdicts and exact text

I checked each proposer's widened line against the current line in `dataset/sources.json`. All 8 keep every existing permission and exclusion. The problem is the parenthetical "(Home page paragraph named in the locator ...)", which is ambiguous here: each source is already cited by another field whose locator names a different part of the page.
- **Heng, Kahn, Liu, Kahle and Rahimi:** an address block or footer.
- **Borges:** the MGH affiliation line.
- **Fichorova and Rezende:** the page title.

So my verdict on each widened line is **accept with tightening**: apply the exact lines below, which name the anchor in the style of 87m.

| Source | Exact `reuse` |
|---|---|
| `lab-loc-beth-israel-deaconess-medical-center-heng-lab` | Lab location city and state, and a short paraphrased self-description (homepage paragraph beginning "Our research programs") only; no street address, room, phone or other page text. |
| `lab-loc-beth-israel-deaconess-medical-center-kahn-lab` | Lab location city and state, and a short paraphrased self-description (homepage heading sentence beginning "At The Kahn Lab" and the list under "Our research interests include:") only; no street address, room, phone or other page text. |
| `lab-loc-harvard-university-liu-research-group` | Lab location city and state, and a short paraphrased self-description (homepage tagline under "THE LIU LAB" and the three research-area headings under "We conduct research in three major areas:") only; no street address, room, phone or other page text. |
| `lab-site-mass-general-brigham-borges-lab` | Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; a short paraphrased self-description (homepage heading beginning "Our lab investigates" and the paragraph beginning "We develop innovative"); no other page text or media. |
| `lab-site-mass-general-brigham-genital-tract-biology-research-lab` | Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; a short paraphrased self-description (homepage first two items under "OUR MISSION"); no other page text or media. |
| `lab-site-mass-general-brigham-kahle-lab` | Host affiliation restated as an organization ID, and the lab's location city and state; a short identifying phrase quoted in the locator; a short paraphrased self-description (homepage paragraphs beginning "The Kahle Lab conducts" and "We are interested in", under "About Our Research"); no street address, room, other page text, contact details or media. |
| `lab-loc-mass-general-brigham-rahimi-lab` | Lab location city and state, and a short paraphrased self-description (homepage paragraph beginning "Type 2 immunity") only; no street address, room, phone or other page text. |
| `lab-site-mass-general-brigham-rezende-lab` | Host affiliation restated as an organization ID; a short identifying phrase quoted in the locator; a short paraphrased self-description (homepage paragraphs beginning "THE GUT-BRAIN CONNECTION" and "A shift in"); no other page text or media. |

The Liu and Rahimi lines also cover the replacement sentences above, which use the same text.

- **New sources in this range (29).** Their reuse lines are fine as written. Each is cited once, so "named in the locator" is unambiguous. Where a value uses a heading or a list, the line already names it: Chen (H4), Jennifer Brown (mission list and H1), Haobo Li (topics list), Jan (H4 text block), Lai (H4 and project headings) and Mansour (H1 and paragraph).
- **Lindvall.** Its new source also stands for the replacement sentence.

## Other notes

- **Snyder (3).** The page is the head's OpenScholar site. The cited paragraph sits under the H3 naming the research group and describes the group's work, not the head's career, so it counts.
- **Jennifer Brown (9).** The site title is "Jennifer Brown Lab at Dana-Farber Cancer Institute", so the H1 "CLL Center Biorepository and Translational Laboratory" is this lab. CLL is never spelled out, so keeping the abbreviation is right.
- **Kahle (27).** The value says "behind", where the page says "relevant for". I accept it, because the same paragraphs say the lab studies the pathogenic mechanisms of patients' mutations.
- **Bar-Peled Research page (20).** The page shows a public login line for a lab resource. Nothing from it is used or recorded.
- **Out of scope.** I did not review held.json, or lines 38 to 74.
- **Read only.** I changed nothing in the repository except adding verdicts-a.jsonl and this file.
- **Scratch.** `<scratch>/reviewer-92a/`:
  - `pages/` and `home/`: the fetched HTML.
  - `text/`: the extracted text.
  - `meta.tsv`: fetch times and status codes.
  - `struct*.txt`: the position lists.
