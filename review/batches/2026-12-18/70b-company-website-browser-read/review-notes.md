# Company websites read in a browser review notes (batch 70b), 2026-12-18

## Summary

I accepted all 9 lines.

- **8 lines are accepted as proposed.** The naming text is on each page.
- **Rockwell is accepted only with a locator override.** Its footer did not render in my reads, so I could not confirm the quoted footer line. Its schema.org data gives `"legalName": "Rockwell Automation, Inc."`, and that text is in `checked_locator`.
- **No page showed a CAPTCHA or "verify you are human" check.**
- **Reading these plain-refusal pages in the browser is acceptable,** within the limits under "Browser reading" below.

I am a separate reviewer. I wrote only `verdicts.jsonl` and this note, and changed no records, sources, receipts, scripts or git state. I did not fetch sec.gov. I used one new tab of my own, did not touch the existing `seed` tab, and closed my tab at the end. HEAD is `6b5cb57`, which is the base.

| Lines | Accepted | Accepted with override | Needs more evidence | Conflict | Rejected | Duplicate |
|---|---|---|---|---|---|---|
| 9 | 8 | 1 | 0 | 0 | 0 | 0 |

| # | Record | Landed on | Naming text found | Verdict |
|---|---|---|---|---|
| 1 | `sec-50863` Intel | https://www.intel.com/content/www/us/en/homepage.html | footer "© Intel Corporation" | accepted |
| 2 | `sec-796343` Adobe | https://www.adobe.com/ | footer "© 2026 Adobe Inc. Adobe. All rights reserved." | accepted |
| 3 | `sec-813672` Cadence | https://www.cadence.com/en_US/home.html | footer "© 2026 Cadence Design Systems, Inc." | accepted |
| 4 | `sec-1318605` Tesla | https://www.tesla.com/ | footer "Tesla © 2026" | accepted |
| 5 | `sec-1341439` Oracle | https://www.oracle.com/ | footer "© 2026 Oracle" | accepted |
| 6 | `sec-1652044` Alphabet | https://abc.xyz/ | title "Alphabet Investor Relations - Home" | accepted |
| 7 | `sec-1024478` Rockwell | https://www.rockwellautomation.com/en-us.html | footer not rendered; schema.org legalName "Rockwell Automation, Inc." | accepted with override |
| 8 | `sec-1373715` ServiceNow | https://www.servicenow.com/ | footer "© 2026 ServiceNow. All rights reserved." | accepted |
| 9 | `sec-1326801` Meta | https://www.meta.com/ | footer "©2026 Meta." | accepted |

## How I read the pages

- **Timing.** I read each page between 09:35 and 09:39 UTC.
- **Interaction.** I made no clicks, logins or form entries, and did not answer any cookie banner. I only scrolled to the bottom so that lazy footers would load.
- **What I extracted.** With a script in the page I read:
  - the final URL and the title;
  - the copyright lines inside each `<footer>` element;
  - any challenge text in the visible page ("captcha", "verify you are human", "access denied", and similar) or challenge markers in the HTML.
- **Marker hits were all harmless:**
  - **Cadence** carries Cloudflare's passive precursor script, with no Turnstile or challenge.
  - **abc.xyz** names reCAPTCHA only in its security-policy text.
  - **meta.com** lists "arkose_captcha" only in a script config list.
  - In all three the full page loaded with its footer or title, and nothing asked to verify a human.
- **Rockwell.** I loaded it twice because the footer did not render. Its footer is an `<ra-footer>` web component that stayed empty both times, so I read the page's schema.org Corporation data instead.

## Checks

1. **The naming text is on each page.** For 8 lines it matches the locator exactly.
   - **Alphabet:** the footer has only Google links (Privacy, Terms, About Google, Google Products) and no copyright line, so the title is the naming text. That is the same standard as Broadcom's title in batch 70.
   - **Rockwell:** see above. The override locator cites the schema.org data, which also gives url https://www.rockwellautomation.com/, and og:site_name "Rockwell Automation" agrees.
2. **The value is right for all 9.** Each is the https root of the final host with a trailing slash. Locale landing paths are dropped. Rockwell's Wikidata URL is http; batch 70's curl showed it redirects to the https host.
   - **Meta:** meta.com is Meta's product store, and corporate pages sit on about.meta.com. Still, it is the company's primary domain and Wikidata's only P856. It is the same kind of value as www.microsoft.com for Microsoft.
3. **The Wikidata join is sound for all 9.**
   - Batch 70's saved `wikidata-result.json` hashes to `0c04b2dd…`, the same as my batch 70 re-run.
   - My batch 70 wider query found one item per CIK at every rank. Each item lists the locator's URL:
     - Intel, Adobe and Tesla use the preferred-rank value; their other values are intel.cn, locale paths, business.adobe.com or deprecated.
     - The other six have a single P856.
   - Batch 72 already put each QID on its record.
4. **Field state is right.** All 9 `website_url` fields are null with empty evidence and `not_researched` at HEAD `6b5cb57`. The records are unchanged in the working tree.
5. **Registry is clear.** None of the 9 URLs or `org-site-sec-*` IDs is in `sources.json`. That includes the working tree, where an uncommitted `sources.json` change sits that is not mine. The new reuse line, "footer, title or structured data", covers Alphabet's title and Rockwell's schema.org data.

## Browser reading: acceptable here, with limits

These sites refused curl with plain errors: 403 from Intel, Adobe, Cadence, Tesla, Oracle, Alphabet and Rockwell; 400 from Meta; an HTTP/2 stream error from ServiceNow. My own curls in batch 70 got the same refusals.

A plain refusal like this filters on what the client looks like. It is not a test of whether a human is present. Reading the public homepage once in a real browser, as any visitor would, does not defeat a challenge. Batch 57 did the same for broad and nber.

The limits I would keep:
- only for plain refusals; never for a page that shows a CAPTCHA, Turnstile, "verify you are human" or a bot-vendor block page;
- one read in the reviewer's or proposer's own tab, with no clicks, logins, forms or banner answers;
- the locator says "read in a browser", and `release_or_version` records the landed URL and time. These proposals do both.

**One cost:** a browser read cannot be hashed the way a curl download can, and pages built by scripts can render differently. Rockwell's footer did not render for me. For browser-read lines it helps to quote text that is also in the page's static data (schema.org, title), where there is any.

**Not in scope, for the record:**
- **Intuitive** (batch 70) returned an Incapsula block page, which is a bot check, so it must stay held.
- **Arista**'s empty 406 is a plain refusal like these and could be read the same way.
- **The Amazon hold is right.** Its 202 is a bot-check response, and the site is out of the browser's reach by policy.

## For the applier

- Apply all 9 lines with `new-sources.json`.
- Use `--locator-override` for `sec-1024478` (Rockwell) with its `checked_locator`.
