# Notes: batch 83c, research institute `description` (form-CAPTCHA pages and Whitehead)

Proposer's fetch log, 2026-12-18. Base commit `34be71d61fddcbb7c74fb5469b3c135a0f22c801`. This batch follows up batch 83. It proposes the six records the batch 83 reviewer cleared:
- **Five form-CAPTCHA pages:** a CAPTCHA inside a contact or newsletter form does not gate the page.
- **Whitehead:** twitter:description is allowed.

This batch changed no records, sources, scripts or git state.

## Result

- **Proposed:** 6 of 6. Each value is one plain sentence, starts with "A" or "An", and is 10 to 22 words long.
- **Field state.** At the base commit, all six records have `description.value` null, empty evidence and `value_status.description` `not_researched`.
- **Shape.** `scripts/check_proposals.py` passes: "6 candidate lines pass format checks".
- **Sources.**
  - Four proposals reuse a registered source with the same URL (`reused-sources.json`): `org-home-whitehead`, `org-page-northeastern-roux-location`, `org-page-mit-stone-center-location` and `org-page-tufts-wpf-location`.
  - Two cite new entries (`new-sources.json`): `org-home-northeastern-nanosi` and `org-home-burning-glass-institute`. Both name the tag used, "(page meta description)".
  - No URL is cited for two records.
- **Reuse lines need widening.** The four reused sources have narrower reuse lines that do not cover a description:
  - The three `org-page-*-location` lines say "Main location city and state only; …".
  - The `org-home-whitehead` line covers name, organization type, link, and city and state.
  - The applier needs to widen each line. Whitehead's line should name "(page twitter:description tag)", and the other three "(page meta description)".

## Method

The method is the same as batch 83:
- **Fetch.** One `curl` request per site root: a generic desktop Chrome User-Agent, `Accept` and `Accept-Language: en-US` headers, `--compressed`, following redirects. No header carried contact details, and the browser was not used.
- **Reading.** A standard-library parser read the description meta tags. No meta text is copied into this folder.
- **Copying check.** The longest run of words each value shares with its tag (lowercased, punctuation removed, "&" read as "and") is at most 4 words, and the 4-word runs are a type term or proper names:
  - "a nonprofit data lab"
  - "income and wealth inequality"
  - "the Fletcher School that"
- **Challenge check.** No page was a challenge page:
  - Every page returned HTTP 200 at its own URL, with a normal title and full content (84 KB to 327 KB).
  - None contains a "Just a moment" challenge.
  - The CAPTCHA elements found are form widgets only: a reCAPTCHA widget on nanosi and roux, and a Turnstile element on burning-glass, stone-center and tufts-wpf. nanosi also loads Cloudflare's passive `challenge-platform/scripts/jsd` script.
  - Reading the meta tag with curl never meets any of them.

## Line notes

- **northeastern-nanosi.** "Global hub" and "pioneering" are dropped.
- **northeastern-roux.** The tag says "Northeastern's", and the value writes "Northeastern University". The list order is changed to avoid copying.
- **burning-glass-institute.** "Novel" becomes "new" and "real-world" is dropped.
- **mit-stone-center.** The tag's second sentence, about finding ways toward a more equitable economy, is left out for length.
- **tufts-wpf.** "Innovative" is dropped. The host (Tufts University's Fletcher School) is in the tag.
- **whitehead.** There is no `name="description"` or `og:description`. The locator names `twitter:description` (`name="twitter:description"`). "World-renowned" is dropped.

## Fetch log

All times are UTC on 2026-12-18. "name", "og" and "twitter" stand for `name="description"`, `og:description` and `twitter:description`. Every final URL was the same as the URL fetched.

| Record | URL fetched | Time | HTTP | html sha256 | Tags present | Tag used | Form CAPTCHA element |
|---|---|---|---|---|---|---|---|
| northeastern-nanosi | https://nanosi.northeastern.edu/ | 10:27:13 | 200 | `2834e7de13badc8f` | name, og (identical) | name | reCAPTCHA widget in a form |
| northeastern-roux | https://roux.northeastern.edu/ | 10:27:14 | 200 | `dc668d4587dffa3a` | name, og (identical) | name | reCAPTCHA v2 widget in a WPForms form |
| burning-glass-institute | https://www.burningglassinstitute.org/ | 10:27:13 | 200 | `0b1aa90f84735f10` | name, og, twitter (identical) | name | Turnstile key on a Webflow form |
| mit-stone-center | https://shapingwork.mit.edu/ | 10:27:14 | 200 | `e6abfb9dfe07be88` | name, og (identical) | name | Turnstile field in a Gravity Forms form |
| tufts-wpf | https://worldpeacefoundation.org/ | 10:27:14 | 200 | `3afaac87a33e9a23` | name, og (identical) | name | Turnstile field in a Gravity Forms form |
| whitehead | https://wi.mit.edu/ | 10:27:13 | 200 | `6b5b7d19eaa8b2b1` | twitter only | twitter | none |

Hashes may differ on a re-fetch where pages carry per-request markup; the tag content is what matters.
