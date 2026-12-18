# Batch 86e: company `description` from each startup's own About page or homepage (pass 2)

**Summary.** 8 proposals and 17 holds, covering the 25 ids in 86e-targets.json. The base is `c98c84d` (current HEAD), and all 25 records are `not_researched` there. Each value is one plain sentence starting "A" or "An". No value shares a run of more than 4 words with its page; that was checked against the full page text plus a regex pass, with hyphens both joined and split. check_proposals.py passes. No git, record or sources.json changes were made.

**Needs action before applying: widen 5 reuse lines.** Five proposals reuse registered exact-URL sources. None of their reuse lines covers a paraphrased self-description as registered, so all five need widening:
- startup-site-palmr, startup-site-spacerake, startup-site-riibotics and startup-site-kinetic-blocks say "Company operating name and public homepage URL only; no source prose."
- org-page-rise-robotics-hq says "Headquarters city and state only".

For spacerake and kinetic-blocks, a `startup-route-*` source has the same URL. The `startup-site-*` source was chosen.

The other 3 proposals (phagepro, sora-fuel, window-therapeutics) have new `org-page-<id>-about` sources, whose reuse lines name the page and paragraph. Each URL is cited once.

## Method (89e method, with the 86/86c company rules)
- **Fetching:** I fetched the 25 homepages with curl and a generic User-Agent at 11:41:34–35 UTC, then the 17 same-site About, Company or "Who we are" pages at 11:41:43–44 UTC. All returned HTTP 200. No browser was used.
- **CAPTCHA matches:** eight homepages matched "captcha" only through reCAPTCHA or hCaptcha form scripts on full pages with real content (macrocycle, nanopath, ori, rise-robotics, robigo, tatum-robotics, woho, zulusolar). None is a challenge page. No page carried cf-chl, "just a moment", sgcaptcha or "verify you are human".
- **Locators** name the page, the paragraph's position and its heading. Where the paragraph is not the first, the locator says what comes before it (phagepro, riibotics).
- **Rules:**
  - No promotion, names, years, funding or customer counts.
  - No "first" or "leading": the kinetic-blocks heading's "first" claim is not used.
  - Claimed effects are dropped: RISE's "cleaner, more efficient" and riibotics' "overcoming the limitations". This follows the 86 rejections of emvolon, sublime and able.
  - Aims stay aims: phagepro "aimed at reducing", sora-fuel "working toward", RISE "whose mission is", window "focused on discovering and developing" (from the page's "committed to").
  - No regulatory status is stated.

## Holds (17)
| Reason | Records |
|---|---|
| Promotional or ambition opening | hypervend, kano, nanopath, woho, revolute-robotics ("world's leading" heading plus a team paragraph) |
| Background, belief or founding-idea opening, not what the company makes | predicta, robigo, scalable-robotics, zulusolar (problem statement, then a claimed effect) |
| Team or culture page | nabla-bio |
| Page not about the company | tatum-robotics (the matched page is about DeafBlind culture) |
| No paragraph text in the HTML (likely script-rendered) | macrocycle, mantel, thinking-robots |
| First full paragraph found is a cookie notice; not read further in the time box | ori, sereact |
| Later pass (opens with founding year and founders' names) | rstream |

The per-record reason for each hold is in held.json.

## Files
- **Scratch folder:** <scratch>/co-about86e/
  - home/ and about/ hold the fetched pages.
  - *_meta.tsv hold the fetch metadata.
  - links.json and paras.json hold the extracted links and paragraphs.
  - tools/values.py and tools/gen86e.py are the scripts.
- No page text is stored in this batch folder.
