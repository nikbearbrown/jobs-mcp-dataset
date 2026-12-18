# Review notes: batch 86e, company `description` (About page or homepage, pass 2)

Independent reviewer, 2026-12-18.

The proposals' base is `c98c84d`; HEAD is now `af3dcda`. The commits in between are:
- `a9caee8`: institute descriptions;
- `af3dcda`: lab hosts.

Neither touches these 8 records or their sources.

## Executive summary

- **Verdicts:** 6 accepted and 2 rejected, phagepro and palmr. Each rejection has an exact replacement.
- **Sora Fuel:** the page belongs to the record's company.
- **Reuse lines:** five need widening. The exact text is below.
- **Source map:** spacerake and kinetic-blocks need `--source-map`.

## Rejected (exact replacements)

### phagepro: aim widened

- **Problem.** The page develops phage-based solutions to "reduce the burden of" antimicrobial resistance. The value's "aimed at reducing antimicrobial resistance and its burden" adds reducing resistance itself.
- **Replacement.** It keeps the same source and locator: **"A preclinical biotechnology startup developing bacteriophage-based products aimed at lessening the burden that antimicrobial resistance places on low-income and middle-income countries."**
- **Copied runs.** The longest is "and middle income countries" (4).

### palmr: wrong scope

- **What the homepage says.** It opens under the main heading "Physical AI for everyone" with "A robot that helps businesses get more done without hiring", and it also invites visitors to see the robot at CES.
- **What the value used.** A side feature: the "New · Palmr Story" block under "Palmr, after hours". That makes the company read as a cartoon-maker.
- **Replacement:** **"A physical AI company developing a robot meant to help businesses get work done without hiring more people."**
  - The claimed effect is kept as intent, and the price comparison is dropped.
  - The longest copied run is "done without hiring" (3).
- **New locator:** `Homepage, opening paragraph under the main heading ("Physical AI for everyone")`

## Accepted

- **spacerake.** It uses the "What we do" paragraph and drops "pioneering the next generation".
- **sora-fuel.** The page's goal is kept as a goal ("working toward").
- **rise-robotics.** It drops "outdated" and the claimed effect "cleaner, more efficient". The mission stays a mission.
- **window-therapeutics.** "Committed to" becomes "focused on". "Transformational" and "critical" are dropped.
- **riibotics.** It drops "seamless" and "overcoming the limitations of traditional automation".
- **kinetic-blocks.** The heading's "first" claim is not used.

`checked_locator` is the proposal's locator on all 8 lines.

## Sora Fuel identity

- **Same company.** The page title is "About — Sora Fuel", on sorafuel.com. That domain is the record's `website_url`.
- **Identity list.** The Dec. 17 identity question is about the legal entity's name (Corp or Corporation). The value names no entity, so it is not affected.

## Reuse lines to widen in sources.json (exact text)

| Source | New `reuse` |
|---|---|
| startup-site-palmr (with the replacement) | Company operating name, public homepage URL, and a short paraphrased self-description (homepage main heading and opening paragraph) only; no other source prose. |
| startup-site-spacerake | Company operating name, public homepage URL, and a short paraphrased self-description (homepage "What we do" paragraph) only; no other source prose. |
| startup-site-riibotics | Company operating name, public homepage URL, and a short paraphrased self-description (homepage first full paragraph) only; no other source prose. |
| startup-site-kinetic-blocks | Company operating name, public homepage URL, and a short paraphrased self-description (homepage opening paragraph) only; no other source prose. |
| org-page-rise-robotics-hq | Headquarters city and state, and a short paraphrased self-description (Company page mission paragraph under "About RISE Robotics.") only; no street address, phone or other page text. |

- **The three new sources** (phagepro, sora-fuel and window-therapeutics) are right as written, and none is registered yet.
- **`--source-map`.** These two URLs also match a `startup-route-*` source, so the apply needs a map:
  - spacerake → `startup-site-spacerake`;
  - kinetic-blocks → `startup-site-kinetic-blocks`.

## Checks

- **Fetch.**
  - I fetched the 8 proposal URLs, plus the Sora Fuel homepage for identity, with curl at 11:44:35–38 UTC.
  - I used a generic User-Agent and a new, empty scratch folder.
  - All returned HTTP 200 with no redirect, and no page was a challenge page.
  - RISE's only "captcha" match is a reCAPTCHA form widget, which does not gate the page.
- **Field state.**
  - At HEAD, all 8 records have `description` null, empty evidence and `not_researched`.
  - Each record validates against the schema in memory with the value inserted.
  - `check_proposals.py` passes.
- **Copied runs.** I checked against all parsed page text. No value or replacement shares a run of more than 4 words.
- **Other rules.** No value or replacement has names, years, funding, regulatory status, "first" or "pioneering".

Scratch folder: `<scratch>/reviewer-86e/`. It holds:
- `dl/`: the fetched pages;
- `paras.json`: the parsed paragraphs;
- `runs.json`: the runs for the proposals;
- `r2/runs.json`: the runs for the replacements;
- `fix.json`: the replacements.
