# Review notes: batch 91b (reworded lab descriptions)

Independent second reviewer, 2026-12-18. I did not read the batch 91 review notes or the earlier reviewer's or proposer's scratch folders.

## Method

- Fetched both cited URLs with curl and a generic browser User-Agent (no contact details in any header) at 2026-12-18 18:01:59 UTC. Both returned HTTP 200 with no redirect and no bot check. The HTML sha256 values match the proposals (MIT 48303693a3982f36…, UMass Boston 5359421f7c91c158…).
- Turned the HTML into text and read the raw HTML around each cited paragraph to check the locator.
- Worked out the longest run of consecutive words each value shares with its paragraph (and, for umass-boston-ssl, with the heading too). I lowercased both texts and ignored punctuation.
- Checked both records at HEAD 891cbfd (the merge of PR #3; its tree is identical to base 1a278d2). Both have `description` null and `value_status.description` `not_researched`.
- Checked `dataset/sources.json` at HEAD. Neither URL is there, and neither new source id is either. The titles and reuse lines follow the file's existing conventions: 73 entries already use "paragraph named in the locator", and the Fanning Lab entry is a precedent for "first paragraph … and the heading above it".

## Findings

### mit-media-lab-sculpting-evolution: accepted

- **Page:** the group's own overview page on the Media Lab site.
- **Locator:** exact. The paragraph is the second `<p>` in `div.main-copy`. Only a Publications button and a video embed sit between it and the h2 "Sculpting Evolution in the news".
- **Accuracy:** "aims to" keeps the page's "seeks to", so aims stay aims. "Explain why systems evolve as they do" is a fair paraphrase of "understand why systems evolve in the ways that they do". "Understand" would have made a 5-word copied run. "Build tools for precise intervention in how ecosystems evolve, guided by interested local communities" matches the second aim. The third aim (wisdom on whether, when and how to proceed) is left out. That removes nothing that changes the meaning and adds nothing.
- **Longest shared run:** 3 words.

### umass-boston-ssl: accepted

- **Page:** the lab's own homepage on the UMass Boston site.
- **Locator:** the h2 "Pursuing Climate Justice" sits directly above the first body paragraph.
- **Accuracy:** "Climate justice lab" comes from that heading. The locator, the evidence and the source reuse line now all name the heading. Each clause restates the paragraph, and the promotional "transforms the climate research and action space" is left out.
- **Longest shared run:** 2 words.

## Replacement text

None needed.
