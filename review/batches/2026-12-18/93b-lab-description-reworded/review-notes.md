# Review notes: batch 93b (reworded lab descriptions)

Independent third reviewer, 2026-12-18. Verdicts: 7 accepted, 0 rejected, 0 needs_more_evidence, 0 conflict.

## Method

- Branch `dataset/2026-12-18-reviewed-batches-2`, HEAD `6c40fa12`, the same as the base commit. `dataset/` has no uncommitted changes.
- I fetched each cited URL with curl on 2026-12-18 between 18:14:37 and 18:14:38 UTC. I used a generic desktop-browser User-Agent and sent no contact details. All seven returned HTTP 200 with no redirect and no bot check. I did not use a browser.
- I read every page from its raw HTML: the elements in order, which headings sit above the cited paragraph, and the paragraphs around it. This let me check each locator and confirm that each page belongs to the lab itself.
- For the longest run of words shared with the page, I put the value and the page text in lower case and split them into words. I counted twice, once splitting hyphenated words and once keeping them whole. I compared each value with the cited paragraph and with the whole page.
- I checked each record at HEAD: `description.value` is null and `value_status.description` is `not_researched` in all seven.
- For sources, I checked each new id and its URL against `dataset/sources.json`. Before comparing URLs I lower-cased them and removed the scheme, a leading `www.` and any trailing slash. I also checked that each source title and reuse line is accurate. For Mancias, I compared the widened reuse line with the one registered now.
- I did not read the notes from the other reviewers or the review-notes from batches 93, 94 and 94b.

## Findings

| Record | Verdict | Longest shared run | Note |
|---|---|---|---|
| dana-farber-cancer-institute-joseph-mancias-lab | accepted | 3 (`gene editing cell`) | The value now has the aim, kept as a purpose clause, and the techniques. |
| harvard-gsd-vibe | accepted | 4 (`quantitative and qualitative approaches`, `to create knowledge that`) | The value keeps "seeks to" as "seeking to". The page's only heading is an h4 that is a factual self-description, not a slogan. |
| mass-general-brigham-bo-xia-lab | accepted | 2 | The value keeps the purpose as an aim with "aimed at". It names no host. |
| massachusetts-general-hospital-castro-lab | accepted | 4 when hyphens are split (`early stage clinical studies`), 3 when kept | The scope is no longer narrowed: solid tumors, especially highly lethal kinds. |
| mit-media-lab-camera-culture | accepted | 2 | The value keeps the goal as an aim, adds no "social", and shares nothing with the h1 slogan. |
| mit-media-lab-signal-kinetics | accepted | 4 when hyphens are split (`human computer interaction and`), 3 when kept | The aim is kept and "ocean IoT" is no longer narrowed. |
| mit-sloan-cryptoeconomics | accepted | 4 (`to study the decentralized`, `cryptography with economic incentives`) | "makes possible" keeps the hedge of "can be built". |

No value names a person or includes a year, a count, a ranking or promotional wording. No value names a host. Every locator matches the page.

### Things checked that do not block acceptance

- **Fingerprint mismatches.** The page fingerprint (sha256 of the HTML) recorded in `release_or_version` differs from my fetch for Bo Xia, Castro and Camera Culture.
  - Bo Xia and Castro change on every request. I fetched each twice, and the only differences were Google Sites script nonces and a `csrf-token` meta tag.
  - Camera Culture gave the same fingerprint on both of my fetches, but it differs from the proposal's. I did not find the cause.
  - On all three pages, the cited paragraphs appear exactly as the locators describe them.
- **VIBE wording.** The page says "design and plan our urbanizing world", and the value says "design cities". I read that as a fair paraphrase, not a new fact. If a closer wording is wanted, this alternative also has a longest shared run of 4: "A lab combining quantitative and qualitative approaches, seeking to create knowledge that helps built environment professionals design and plan an urbanizing world around values suited to sustainable communities."
- **Signal Kinetics wording.** The page says "interconnect", and the value says "connecting to". I read that as a paraphrase that adds no fact. A closer alternative has the same longest runs, 4 when hyphens are split and 3 when kept: "A research group inventing wireless technologies for interconnecting, sensing and perceiving the physical world, aimed at problems in robotics, perception, human-computer interaction and the ocean internet of things."
- **Cryptoeconomics aim.** The page's first paragraph gives the lab's objective: "push the research frontier" in the field. The value leaves that objective out rather than stating it as achieved. "A lab researching cryptoeconomics" describes what the lab does, and both the objective and the page's own Research section support it.

### Sources

- **New sources.** None of the six new source ids is in `dataset/sources.json`, and neither is any of their URLs. The only partial URL matches are the Media Lab homepage (`org-home-mit-media-lab`) and the MIT Sloan homepage (`org-page-mit-sloan-home`). Both are different pages.
  - Each title follows the convention "record display name: page kind" and matches the page.
  - Each reuse line names the paragraph or text block that the value uses.
- **Mancias reused source.** `lab-loc-dana-farber-cancer-institute-joseph-mancias-lab` is registered with this URL.
  - The widened reuse line in notes.md keeps every exclusion from the current line: "no street address, room, phone or other page text".
  - It adds only the paraphrased self-description, taken from the homepage's first paragraph under the h3 heading "Welcome to the Mancias Lab". The heading is quoted correctly.
  - Widened line to use: `Lab location city and state, and a short paraphrased self-description (homepage first paragraph under the heading "Welcome to the Mancias Lab") only; no street address, room, phone or other page text.`

No replacement text is required.
