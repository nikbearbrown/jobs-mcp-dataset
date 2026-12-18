# Company headquarters for SEC registrants: review notes (batch 79), 2026-12-18

## Summary

I accepted 14 lines and held 2 as needs_more_evidence: AMD and Tesla.

- **AMD (sec-2488).** An unlabelled schema.org address is not enough on its own. No AMD page I read says headquarters. AMD's own IR FAQ uses the word only for the 1969 Sunnyvale site.
- **Tesla (sec-1318605).** The Giga Texas page is a fair headquarters statement. But "Austin" there looks like a postal place, not the municipality: leads put the site in unincorporated Travis County. This is the same convention question as Devens in batch 55.
- **The other 14.** Each quoted headquarters wording is on the cited page, either in my own curl copy or in my own browser read. Each value follows that wording.
- **No overrides.** Every accepted locator is accurate as written. No edits are needed before applying.

I am a separate reviewer. I wrote only `verdicts.jsonl` and this note. I changed no records, sources, receipts, scripts or git state, and did not fetch sec.gov.

| Lines | Accepted | Rejected | Conflict | Needs more evidence | Duplicate |
|---|---|---|---|---|---|
| 16 | 14 | 0 | 0 | 2 | 0 |

## Local checks (HEAD 2fd008a)

- **Targets.** All 16 `headquarters_area` values are `{city: null, region: null, country_code: null}`, with no evidence, review_status null, and `value_status.headquarters_area` `not_researched`.
  - The base is 05df058. Between 05df058 and 2fd008a only the six university records changed, so these 16 records are unchanged.
- **Sources.**
  - None of the 16 source ids or URLs is in `dataset/sources.json`.
  - None of the URLs appears in any other batch folder or anywhere under `dataset/`.
  - Each URL is cited once.
- **Format.** `scripts/check_proposals.py` passes: 16 lines.
- **Hosts.** Every page is on the record's `website_url` host. ir.uipath.com and ir.amd.com are subdomains of it, like news.microsoft.com in batch 55.
- **Values.**
  - Regions are full state names: California, Florida, New York, Massachusetts, Texas.
  - Every accepted city is an incorporated municipality: San Rafael, San Francisco, Aventura, Santa Clara, Pleasanton, New York, San Jose and North Reading (a town).
- **No copied details.** No street, suite or phone appears in the proposal, new-sources or verdict text.

## How I checked

- **curl.**
  - One GET per cited URL, 10:04:36 to 10:05:21 UTC, with a generic browser User-Agent and no contact details.
  - Saved to my own empty scratch folder and parsed with `python3 -I`.
  - Two more AMD IR pages at 10:06:00 and 10:06:01 UTC.
- **Hashes.**
  - 7 hashes match the proposer's: Palantir, Veeva, Fastly, Datadog, Zscaler, UiPath and Teradyne.
  - 6 differ: BioMarin, Salesforce, Palo Alto Networks, MongoDB, Teladoc and AMD. Their pages have changing parts (news lists, tokens), but the quoted wording is unchanged.
- **Wikidata.** One SPARQL query for P159 of the 16 QIDs (10:06:48 UTC), and one for the Gigafactory Texas item (10:07:38 UTC). I used both as leads only.
- **Wikipedia.** One fetch of the English "Gigafactory Texas" article (10:07:40 UTC), as a lead only.
- **Browser.** I used it only for the three plain refusals:
  - Arista: HTTP 406 with an empty body.
  - Adobe: HTTP 403, Akamai "Access Denied".
  - Tesla: HTTP 403, Akamai "Access Denied".

  I read each page once in my own new tab (tab-7): read only, with no clicks, forms or banner answers. A script read the text, title and final URL and looked for challenge text.

  None of the three pages showed a CAPTCHA, "Just a moment" or any other challenge.

  I closed tab-7 afterwards. I did not touch the `seed` tab or `tab-6`, which belong to other agents.

## The flagged points

1. **Palantir: Aventura, Florida. Accepted.**
   - "Aventura (Headquarters)" appears twice in the raw HTML, inside the page's own `__NEXT_DATA__` JSON. It is a Contentful card with headingText "Florida", created and updated 2026-08-11.
   - The Colorado card (plain "Denver") was updated in the same edit.
   - None of the other 25 office cards carries a headquarters label.
   - This is the page's own content, served in the response, so it is fair evidence. The locator already says that it is drawn by script and not in the static text.
   - Wikidata's Miami (preferred from 2026-01-01) is the wider area. Aventura is its own incorporated city, and it is the municipality the page names.
2. **AMD: schema.org address only. Not enough. needs_more_evidence.**
   - schema.org `address` is an organization's postal address, not a headquarters claim.
   - This same batch held IBM ("Corporate address"), NVIDIA ("NVIDIA Corporate") and Manhattan Associates (unlabelled address) for lack of headquarters wording. AMD's evidence is weaker than any of those.
   - In batch 55b, schema.org only added a state to an office the site itself labelled.
   - AMD's IR FAQ says AMD "set up headquarters in Sunnyvale, CA" at its 1969 founding. The IR contacts page labels its Santa Clara address "AMD Investor Relations".
   - Santa Clara is very likely right. To accept it, either cite a current AMD page that says headquarters, or have the maintainer rule that a schema.org Organization address counts as headquarters. That rule would also reopen IBM, NVIDIA and Manhattan Associates.
3. **Tesla: Giga Texas. Fair statement, wrong place type. needs_more_evidence.**
   - The page's top reads "Gigafactory" / "Austin, Texas" / "Join Us at Our Global Headquarters". It is Tesla's own page, and its heading calls the site the global headquarters. I accept it as a headquarters statement even though it is a recruiting page.
   - The municipality is the problem. Wikidata Q96379480 has P131 Travis County. English Wikipedia places the site "in unincorporated Travis County, Texas, just outside of Austin". Both are leads only.
   - So this is the Devens / Chestnut Hill question again. If the maintainer chooses the postal city, the line can be accepted as is. Under the municipality rule there is no city; city null with region Texas might fit, if partial values are allowed.
4. **Pages that disagree with Wikidata. All three accepted on the company's own page.**
   - **BioMarin.** The page labels San Rafael "Global Headquarters" and "North America Headquarters". It labels the Novato address only "Manufacturing and U.S. Mailing Address", which explains Wikidata's Novato.
   - **Teladoc.** The page has "New York Headquarters" and a footer "Headquarters" label, both with New York, NY. Wikidata's Purchase and Lewisville entries have no dates.
   - **Zscaler.** The page has "Santa Clara, CA (Worldwide HQ)" and a schema.org legalName "Zscaler, Inc." block with a Santa Clara, CA, US address. Wikidata says San Jose.
   - Each page has only these headquarters labels.
5. **IR subdomains.**
   - **UiPath: accepted.** ir.uipath.com labels a New York, NY address "Headquarters" under "UiPath, Inc.", and its schema.org Corporation block agrees. A labelled IR page on a subdomain is fine, as with news.microsoft.com in batch 55.
   - **AMD.** The subdomain is not the issue; the missing wording is (point 2).
6. **Browser reads.** I repeated all three, and each showed what the locator says:
   - **Arista:** "Corporate Headquarters" with Santa Clara, CA; the Santa Clara office entry is also followed by "R&D and Headquarters"; footer "© 2026 Arista Networks, Inc.".
   - **Adobe:** "Corporate headquarters:" / "Adobe" / San Jose, CA; footer "Copyright © 2026 Adobe.".
   - **Tesla:** as in point 3.

## Per line

| Record | Company | Value | Wording checked | Verdict |
|---|---|---|---|---|
| sec-1048477 | BioMarin | San Rafael, California, US | "Global Headquarters"; "North America Headquarters" | accepted |
| sec-1108524 | Salesforce | San Francisco, California, US | "Worldwide Corporate Headquarters" | accepted |
| sec-1321655 | Palantir | Aventura, Florida, US | "Aventura (Headquarters)" under "Florida", in the embedded content | accepted |
| sec-1327567 | Palo Alto Networks | Santa Clara, California, US | "CORPORATE HEADQUARTERS"; "Address 1(HQ)" | accepted |
| sec-1393052 | Veeva | Pleasanton, California, US | "Global HQ"; footer "Global Headquarters" | accepted |
| sec-1441816 | MongoDB | New York, New York, US | "MongoDB Headquarters"; "US headquarters in New York City" | accepted |
| sec-1477449 | Teladoc | New York, New York, US | "New York Headquarters"; footer "Headquarters" | accepted |
| sec-1517413 | Fastly | San Francisco, California, US | "Headquarters:"; schema.org San Francisco, CA | accepted |
| sec-1561550 | Datadog | New York, New York, US | "headquartered in New York City"; "Global Headquarters" | accepted |
| sec-1596532 | Arista | Santa Clara, California, US | "Corporate Headquarters" (browser) | accepted |
| sec-1713683 | Zscaler | Santa Clara, California, US | "Santa Clara, CA (Worldwide HQ)" | accepted |
| sec-1734722 | UiPath | New York, New York, US | "Headquarters" under IR Contacts | accepted |
| sec-2488 | AMD | Santa Clara, California, US | schema.org address only; no headquarters wording | needs_more_evidence |
| sec-796343 | Adobe | San Jose, California, US | "Corporate headquarters:" (browser) | accepted |
| sec-97210 | Teradyne | North Reading, Massachusetts, US | "Corporate Headquarters" | accepted |
| sec-1318605 | Tesla | Austin, Texas, US | "Join Us at Our Global Headquarters" (browser); municipality not established | needs_more_evidence |

## Applying

- **What to apply.** Apply the 14 accepted lines with no locator overrides.
- **New sources.** Only the 14 accepted lines' new sources should be registered. `org-page-sec-2488-ir` and `org-page-sec-1318605-giga-texas` stay out until their lines pass.
- **HEAD.** HEAD is 2fd008a, not the proposals' base 05df058. The 16 target records did not change in between.

## Not reviewed

I did not check the 14 held lines in `held.json`. Two points from the proposer's notes are for the maintainer, and I did not verify either:

- **Cloudflare.** A challenge came up on a different page after `/about-overview/` had been read.
- **HubSpot.** Its own pages give Cambridge on one and Boston on another.
