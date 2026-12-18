# Review notes: batch 86g, company `description`, reworded pass 2

Independent review, 2026-12-18. Base and HEAD: `6a93ab7`.

## Summary

- **Both lines accepted: phagepro and palmr.** No overrides and no replacements.
- **palmr has only one matching source at HEAD.** There is no `startup-route-palmr-1` anywhere in the repo, so the URL matches `startup-site-palmr` alone and the applier should not stop on it.

Model agreement is not validation. I reopened both pages myself; I did not take the 86e reviewer's word for them.

## Method

- **Fetches.** I fetched each page once with curl at 11:47:28–29 UTC, with a generic browser User-Agent and no browser. Both returned HTTP 200 at the cited URL, with no redirect and no challenge page.
- **Parsing.** I parsed both pages with `python3 -I` in my own scratch folder: `<scratch>/reviewer-86g`.
- **Copied runs.** I checked every shared word run against the whole page. Neither value has a run of 5 or more words.
- **Field state.** At HEAD both records have `description.value` null, no evidence, and `value_status.description` set to `not_researched`.
- **Format.** `scripts/check_proposals.py` reports "2 candidate lines pass format checks".

## phagepro

- **Page.** `https://www.phageproinc.com/who-we-are` is on the same site as `website_url`.
- **Locator.** The first full paragraph comes after the repeated navigation labels, with no heading above it, as the locator says.
- **Aim.** The page says the company develops phage-based solutions "to reduce the burden of" antimicrobial resistance, with products designed for low- and middle-income countries. The value keeps that as an aim ("aimed at lessening the burden"). The earlier widening to reducing resistance itself is gone.
- **Left out.** The location, "innovative" and the CEO's name are not used.
- **Longest copied run.** "and middle-income countries", 4 words.
- **New source.** `org-page-phagepro-about` is unregistered, by both ID and URL. Its reuse text names the page and the paragraph.

## palmr

- **Locator.** The h1 is "Physical AI for everyone". The opening paragraph under it says the company makes a robot that helps businesses do more without hiring, and adds a price comparison.
- **Aim.** The value keeps the effect as intent ("meant to help") and drops the price comparison. The "Palmr, after hours" story feature is no longer used.
- **Longest copied run.** "done without hiring", 3 words.
- **Source.** `startup-site-palmr` (`https://palmr.ai/`) is the right source: it is the record's own `website_url` source.
- **Reuse text.** The proposed text is right as written: "Company operating name, public homepage URL, and a short paraphrased self-description (homepage main heading and opening paragraph) only; no other source prose."

## Not changed

I changed no records, sources, receipts, scripts or git state. In this folder I wrote only `verdicts.jsonl` and `review-notes.md`.
