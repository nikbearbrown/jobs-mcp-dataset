# Company descriptions from the company's own site, pass 2: review notes (batch 86b), 2026-12-18

## Summary

I accepted all 37 lines.

- **The values are faithful.** Each value states only what its tag says, in one plain sentence. Every superlative, "first" claim, effect claim, figure and slogan is gone. No value copies more than 4 words in a row from its tag.
- **No value needs rewording.** I found nothing to reject and no exact replacement is needed.
- **Thin tags are enough.** humanoid, magnendo, inndura-therapeutics and innotech-precision-medicine are thin, but each names a product type and a field. They are descriptions, not slogans.
- **Optional overrides.** Three lines (pison-technology, nexterity, revimo) have optional overrides that say which part of a long or run-on tag is used.
- **Reuse lines must be widened before applying.** All 37 cited sources still say "no source prose". The planned text is right for 34 of them. dephy and pison-technology need "(page og:description tag)". startup-site-synthium needs its own text, because its line already carries a headquarters clause from batch 55b. Exact texts are below.

I am a separate reviewer. I wrote only `verdicts.jsonl` and this note. I changed no records, sources, receipts, scripts or git state. I used no browser and did not fetch sec.gov.

| Lines | Accepted | Rejected | Conflict | Needs more evidence | Duplicate |
|---|---|---|---|---|---|
| 37 | 37 | 0 | 0 | 0 | 0 |

## How I checked

- **Fetching.**
  - One curl GET per cited URL, 10:41:51–10:42:20 UTC, about two a second.
  - A generic desktop Chrome User-Agent, with no contact details in any header.
  - Pages were saved to my own empty folder, `<scratch>/reviewer-86b/`.
- **Results.** All 37 returned HTTP 200 at the cited URL, with no redirects. None returned a SiteGround 202, "Just a moment", `cf-chl` or `sgcaptcha` page.
  - The "captcha" and "turnstile" strings on 16 pages are form widgets (a reCAPTCHA script, Turnstile site keys on form elements) or site-builder settings.
  - On cambridge-terahertz the match is an image alt text about building turnstiles.
  - Every page carries the company's own description tags, so none is a gate page.
- **Reading the tags.** My own stdlib parser read `name="description"`, `og:description` and `twitter:description` with `python3 -I`.
- **Copied runs.** I measured each value's longest shared run with its tag: lowercased, punctuation and hyphens removed, "&" read as "and".
  - Every value is at 4 words or fewer.
  - The 4-word runs are subject terms or plain connectors, for example "engineered polytypic cell therapies", "ceiling or hoyer lifts", "px4 flight control systems", "launches from its dock" and "for golf sports turf".
- **Promotional words.** I scanned every value for best, first, only, leading, advanced, seamless, revolutionizing, breakthrough, faster, better, improve, enhance, empower and similar words. None remains. The only hit was "help" in foray-bioscience's "with the help of", which is a plain connector.
- **Field state.** At HEAD 265d664, which is the base, all 37 records have `description.value` null, no evidence and `value_status.description` `not_researched`.
- **Sources.** Each cited URL equals the record's `website_url` and the URL of its registered `startup-site-<id>` source, as `reused-sources.json` lists.
- **Format.** `scripts/check_proposals.py` passes: 37 lines.

## Your points

1. **Thin tags: all accepted.**
   - **humanoid:** humanoid robots for daily life. "Advanced", "seamlessly" and "enhancing human potential" are dropped.
   - **magnendo:** robotic technologies for neurovascular care. "Cutting-edge" is dropped.
   - **inndura-therapeutics:** engineered polytypic cell therapies. "Next-generation" and "that change lives" are dropped.
   - **innotech-precision-medicine:** a medical diagnostics platform that needs minimal equipment.

   Each names what the company makes and its field. That is the same standard as the thin hks-bloomberg-cities line accepted in batch 83. None is a bare slogan like tufts-feinstein.
2. **Truncated or run-on tags.**
   - **revimo is not truncated in my fetch.** The tag is 476 characters and ends with a full stop ("…freedom, dignity, and independence."). The value uses only the first sentence, which is right, because the rest is benefit wording. Optional override: "first sentence".
   - **nexterity is a run-on.** Its name, og and twitter tags all run on after the first sentence ("…routine tasks. facility. Maintenance, capital projects…"). The value uses only the first sentence's main clause and drops the founder clause. Optional override: "first sentence".
   - **pison-technology is a run-on.** og:description is the only tag. It runs on into page text ("Join today See the science Backed by DoD…"). The value uses the opening text, up to "trains your cognition.". Optional override:

     `og:description (property="og:description"; the page has no name="description"), opening text up to "trains your cognition."`
3. **Renderings: all fair.**
   - **volta-labs, "for sequencing":** restates "from short reads to long reads". The page title is "Any sample. Any sequencer."
   - **mente, "operating rooms" for "OR":** right. The title is "Data-Driven Surgical Instrument Tray Optimization".
   - **logicboots, "railway and metro transport":** a faithful rendering of "transport (railways & metro)".
4. **Marketing copy: nothing to reject.**
   - No value keeps a superlative or a "first" or "only" claim. dephy's og tag avoids the name tag's "world's first", and the og choice is right.
   - Benefit and effect claims are restated as function or aim, never as results:
     - prosperous-robotics: "for recovery at home", not "help people recover";
     - kytopen: "to solve manufacturing problems";
     - brecourt-solutions: "sends live video before personnel arrive", which is the drone's function.
   - **One borderline line, activ-surgical "has FDA clearance".** It restates the tag's "FDA-cleared". That is a regulatory-status statement, not promotion or an effect, so I accepted it. If you prefer no regulatory claims without an FDA source, this replacement keeps every rule, with a longest copied run of 3 words:

     `A company making real-time perfusion imaging for surgical platforms that works without dye.`

## Reuse lines (must be applied with this batch)

All 37 lines cite a registered `startup-site-<id>` source. Today 36 of those sources read "Company operating name and public homepage URL only; no source prose.", which does not cover a paraphrased description.

| Sources | New reuse line |
|---|---|
| 34 sources: every `startup-site-<id>` in this batch except the three below | `Company operating name, public homepage URL, and a short paraphrased self-description (page meta description) only; no other source prose.` |
| startup-site-dephy, startup-site-pison-technology | `Company operating name, public homepage URL, and a short paraphrased self-description (page og:description tag) only; no other source prose.` |
| startup-site-synthium. Its current line is "Company operating name, public homepage URL, and headquarters city, state and country (footer and schema.org address); no source prose." | `Company operating name, public homepage URL, headquarters city, state and country (footer and schema.org address), and a short paraphrased self-description (page og:description tag) only; no other source prose.` |

- **Synthium.** The planned text would drop synthium's headquarters clause, which supports its applied headquarters_area. Keep the clause, as in the third row.
- **How to apply.** These are direct edits to `dataset/sources.json`, in the same commit as the values. The applier does not change registered entries.

## Applying

- **Lines.** Apply all 37 with `--mode set`. There are no new sources.
- **Overrides.** These are optional, for pison-technology, nexterity and revimo; each line's `checked_locator` holds the text. The other 34 keep the proposer's locator.

## Not reviewed

I did not review the 9 lines in `held.json`. From their reasons, the holds look consistent with the slogan rule (algorized, rstream, phagepro, cor-platform, dawn-industries, robigo, cerulion, palmr, kinetic-blocks).
