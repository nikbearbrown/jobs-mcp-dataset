# Batch 87: lab `description` from the lab's own homepage tags (proposer notes)

The batch covers all 510 lab records whose `description` is `not_researched`: **66 are proposed and 444 held.** Base commit is `265d664`, the HEAD at write time.

## How the pages were fetched

- **Tool:** `curl -L --compressed`, with a generic desktop Chrome User-Agent plus `Accept` and `Accept-Language` headers. No contact details went in any header. There were 8 workers with a short pause per request, all in 2026-12-18 10:35–10:36 UTC. No browser was used, and sec.gov was not fetched.
- **Results:** 503 pages returned HTTP 200. Seven did not: 3 returned 403, 3 returned 521 and 1 failed to connect. Those 7 are held and were not retried. No 200 page showed a bot challenge ("cf-chl", "Just a moment", sgcaptcha, "verify you are human").
- **Reading the tags:** a stdlib parser read `name="description"`, `og:description` and `twitter:description`. A tag was a candidate only when:
  - its text appears on no other lab page in the run, which removes hospital, university and theme defaults;
  - it is at least 70 characters long.

  125 tags passed. I read each one and kept 66.

## How the values were written

- Each value is one plain sentence starting "A" or "An", with facts only: what the lab studies or does, plus a host when the tag names one.
- Promotional words were dropped, such as "cutting-edge", "national leader", "pioneer" and "unprecedented".
- I measured the longest word run each value shares with its tag, after lowercasing and stripping punctuation.
  - Where a run is longer than 4 words, it is a proper name plus at most a linking word. Examples: "at Beth Israel Deaconess Medical Center and Harvard Medical School", "the Center for Drug Discovery and Translational Research", "the Middle East and North Africa".
  - Every other run is at most 4 words.
- No tag text is stored in these files.

## Sources

- 33 URLs match an existing entry exactly and are listed in `reused-sources.json`:
  - 22 are `lab-loc-*` entries from batch 58;
  - 10 are `lab-site-*` entries from the host-organization batches;
  - 1 is `org-id-check-mit-jwafs`.

  Their reuse lines cover location or host only, so the applier needs to widen them.
- The other 33 have a new `org-home-<id>` entry, with a reuse line that names the tag used.
- Each URL is cited once. Proposals cite the record's own `website_url`.
- Three records redirect:
  - hks-growth-lab → growthlab.hks.harvard.edu
  - harvard-segel-lab → segel.group
  - mass-general-brigham-riella-lab → leoriella.com

  The locator names each landing page.

## Points for the reviewer

- **Host wording:**
  - **Cui lab:** the tag says Harvard, but the record host is BWH. The value names no host.
  - **Allegretti lab:** the tag names BWH, and the record host is unset.
- **Truncated tags** (the value uses the complete part only):
  - riella
  - civic-a-i-lab
  - williams single-molecule
  - anthony
- **Thin but factual:**
  - mit-media-lab
  - dana-farber david-williams-lab
  - harvard-government-performance-lab
  - mentzer
- **Several differing tags on one page:** boyce, brain-modulation, inspire, cui, langenau and self-assembly. The ambiguity field says which tag was used.
- **Benitez:** the tag's "AD or PD" is spelled out as Alzheimer's and Parkinson's disease.
- **Host conflicts, held:**
  - **Kimmelman:** the lab's site places it at NYU Langone, as batch 58 found.
  - **Kim lab:** the tag describes a lab in MIT's Biology department.
  - **Sampson lab:** the tag places it at Boston Children's Hospital.
- **Not attempted:** six usable-looking tags were left for later to keep the batch size down:
  - harvard-gsd-maps
  - shair
  - abudayyeh
  - choudhary
  - Goldstein CNL-SD
  - Ragon liu-lab

Scratch: <scratch>/lab-desc87/ (pages/, meta.tsv, tags.json, cands.json, tools/values.py, tools/gen87.py).
