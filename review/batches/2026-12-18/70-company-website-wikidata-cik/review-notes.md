# Company website from Wikidata CIK join review notes (batch 70), 2026-12-18

## Summary

I accepted 23 of the 25 lines and marked 2 as `needs_evidence`.

- **20 lines are accepted as proposed.**
- **Palantir, CrowdStrike and Broadcom are accepted only with a locator override.** Their homepages do name the company, but the proposal locators say only that the page loads. The override text is each line's `checked_locator`.
- **Intuitive (line 7) is `needs_evidence`.** Its "HTTP 200" is an Incapsula block page, not the homepage.
- **Arista (line 22) is `needs_evidence`.** /en/ answers HTTP 406 with an empty body to curl.
- **Holds.** All 19 are right. DigitalOcean's hold reason needs a small rewording.
- **Evidence shape.** I recommend registering Wikidata and citing it as a second evidence item, because the CIK join carries the identity.

I am a separate reviewer. I wrote only `verdicts.jsonl` and this note, and changed no records, sources, receipts, scripts or git state. I did not fetch sec.gov in any way. I did not try to get past any block page. Checks ran 09:24-09:29 UTC. HEAD moved to `6bc2bdc` during the review (batches 69, 64/64b, the ability notes and 310 lab headquarters). None of the 25 records, and no source on these hosts, changed since base `5da8f13`.

| Lines | Accepted | Accepted with override | Needs evidence | Conflict | Rejected | Duplicate |
|---|---|---|---|---|---|---|
| 25 | 20 | 3 | 2 | 0 | 0 | 0 |

| # | Record | Wikidata | Value | Homepage HTTP | Verdict |
|---|---|---|---|---|---|
| 1 | `sec-2488` | Q128896 | https://www.amd.com/ | 200 | accepted |
| 2 | `sec-51143` | Q37156 | https://www.ibm.com/ | 200 | accepted |
| 3 | `sec-97210` | Q2404292 | https://www.teradyne.com/ | 200 | accepted |
| 4 | `sec-804328` | Q544847 | https://www.qualcomm.com/ | 200 | accepted |
| 5 | `sec-877212` | Q2443609 | https://www.zebra.com/ | 200 | accepted |
| 6 | `sec-883241` | Q2303478 | https://www.synopsys.com/ | 200 | accepted |
| 7 | `sec-1035267` | Q2743863 | https://www.intuitive.com/ | 200 (block page) | needs_evidence |
| 8 | `sec-1045810` | Q182477 | https://www.nvidia.com/ | 200 | accepted |
| 9 | `sec-1048477` | Q4914632 | https://www.biomarin.com/ | 200 | accepted |
| 10 | `sec-1056696` | Q3285819 | https://www.manh.com/ | 200 | accepted |
| 11 | `sec-1108524` | Q941127 | https://www.salesforce.com/ | 200 | accepted |
| 12 | `sec-1321655` | Q2047336 | https://www.palantir.com/ | 200 | accepted (with override) |
| 13 | `sec-1327567` | Q7128508 | https://www.paloaltonetworks.com/ | 200 | accepted |
| 14 | `sec-1393052` | Q24204493 | https://www.veeva.com/ | 200 | accepted |
| 15 | `sec-1404655` | Q5926631 | https://www.hubspot.com/ | 200 | accepted |
| 16 | `sec-1441816` | Q4546965 | https://www.mongodb.com/ | 200 (retry 09:26:28; first try timed out) | accepted |
| 17 | `sec-1477333` | Q4778915 | https://www.cloudflare.com/ | 200 | accepted |
| 18 | `sec-1477449` | Q20715093 | https://www.teladochealth.com/ | 200 | accepted |
| 19 | `sec-1517413` | Q34045622 | https://www.fastly.com/ | 200 | accepted |
| 20 | `sec-1535527` | Q24890758 | https://www.crowdstrike.com/ | 200 | accepted (with override) |
| 21 | `sec-1561550` | Q16248637 | https://www.datadoghq.com/ | 200 | accepted |
| 22 | `sec-1596532` | Q2861324 | https://www.arista.com/ | 406 (empty) | needs_evidence |
| 23 | `sec-1713683` | Q8074786 | https://www.zscaler.com/ | 200 | accepted |
| 24 | `sec-1730168` | Q790060 | https://www.broadcom.com/ | 200 | accepted (with override) |
| 25 | `sec-1734722` | Q55080120 | https://www.uipath.com/ | 200 | accepted |

## Method

- **Wikidata.** I re-ran `wikidata-query.rq` at https://query.wikidata.org/sparql at 09:24:17 UTC. The result was 181 rows and its sha256 `0c04b2ddb29dc9d5c1e81b4969de9809a1f754595674c437961ea2015fe738c6` is identical to the proposer's.
  - I then ran a wider query for the same 44 CIKs, in both the 10-digit and the unpadded form. It read P5531 at every rank, including deprecated, and returned P856 with rank, end-date and language qualifiers. Result sha256 `14ef74f9…`, 09:24:27 UTC.
- **Homepages.** I fetched each `source.url`, and the P856 form where it differs, with curl and a generic browser User-Agent, about 1.5 requests a second. I recorded status, final URL and sha256.
- **Page text.** I parsed the pages with `python3 -I`. I looked for each quoted phrase in the visible text and in the page source, along with schema.org data, the page title and copyright lines. I scanned every page for block-page markers. Hits on real pages were only reCAPTCHA form scripts or Cloudflare's passive script; the one real block page was Intuitive's.
- **Records and registry.** I checked each record at HEAD and checked `dataset/sources.json` for the URLs, the hosts and the `org-site-sec-*` IDs.

## Checks

1. **The Wikidata item is unique and lists the URL. All 25 pass.**
   - Each CIK is on exactly one item, also counting unpadded and deprecated statements. The item labels name the companies.
   - Each item lists the locator's P856 value, and `wikidata-rows-used.json` agrees on every line.
   - Four items list several sites. The proposer picked the right one each time:
     - IBM, Nvidia and Palantir have a preferred-rank root (https://www.ibm.com/, https://www.nvidia.com/, https://www.palantir.com/). The other values are locale paths: /uk-en, /de-de/, /us-en/, nvidia.cn, /zh-tw/ and /uk/.
     - Zscaler's http form is deprecated. The https root is the only non-deprecated value.
   - Every other item has a single P856. None of the P856 statements used has an end date.
2. **The homepage loads and names the company. 23 pass; Intuitive and Arista were not checked.**
   - The quoted footer lines appear in the visible text of AMD, Teradyne, Zebra, Synopsys, NVIDIA, BioMarin, Manhattan, Palo Alto Networks, Veeva, HubSpot, MongoDB, Cloudflare, Teladoc, Fastly, Datadog, Zscaler and UiPath.
   - IBM's quote is schema.org `legalName` in the page source, as the locator says.
   - MongoDB timed out once at 40 s. The retry returned 200.
3. **The value form passes.** Every value is the https root of the final host with a trailing slash, as Microsoft's is (https://www.microsoft.com/).
   - Locale redirects are dropped: AMD /en.html, IBM /us-en, Zebra /us/en.html (/gb/en.html from here), NVIDIA /en-us/, CrowdStrike /en-us/ and Salesforce /?bc=OTH.
   - BioMarin and HubSpot list http in Wikidata, and those URLs redirect to the https root. Intuitive, Manhattan, Salesforce, Palo Alto Networks and Fastly list the root without a slash, and those URLs end at the same root.
   - **Teladoc:** Wikidata lists http://www.teladoc.com/, which redirects to https://www.teladochealth.com/. That page's footer says "© Teladoc Health, Inc.", the record's own name. The redirect target is the right value.
4. **Field state.** All 25 `website_url` fields are null with empty evidence, and `value_status` is `not_researched`. The records are unchanged since base and the working tree is clean for them.
5. **Registry.** None of the 25 URLs or `org-site-sec-*` IDs is in `sources.json`, and no entry there is on any of these hosts. The IDs match the ID pattern, and each new-sources entry's `url` equals its line's `source.url`.
   - The apply script registers a new source only when an accepted line uses it, so the Intuitive and Arista entries will stay out.

## The six lines without a legal-name footer

The CIK join plus the domain is not enough on its own. Intuitive shows why: the proposal says that homepage "loads (HTTP 200)", but the 200 is a block page that says nothing about any company.

I accept a line when the site itself names the company in its footer, schema.org data or title, together with the unique CIK join. A brand name is enough, as it is for the accepted brand-only footers ("© 2026 BioMarin", "© Fastly 2026", "© Datadog 2026", "© 2005-2026 UiPath").

- **Qualcomm (4): accepted as proposed.**
  - The homepage's schema.org node has type Corporation, `"name": "Qualcomm"` and url https://www.qualcomm.com/.
  - The static HTML has no legal-name footer and no legal links to follow.
- **Salesforce (11): accepted as proposed.**
  - The schema.org WebSite node is named "Salesforce".
  - The website terms page on the same domain (https://www.salesforce.com/company/legal/sfdc-website-terms-of-service/, HTTP 200, 09:27:47 UTC) is an agreement with "Salesforce, Inc.", the record's name. That settles it.
- **Palantir (12): accepted with override.**
  - The page's embedded footer data, which a script draws, holds "© 2025 Palantir Technologies Inc. All rights reserved.", the record's legal name.
- **CrowdStrike (20): accepted with override.**
  - The static footer is a "Copyright © {currentYear}" template with no name.
  - The homepage's schema.org Organization node (@id https://www.crowdstrike.com/#org) is named "CrowdStrike", with url https://www.crowdstrike.com.
  - The website terms page on the same domain (https://www.crowdstrike.com/en-us/legal/website-terms-of-use/, HTTP 200, 09:27:49 UTC) names "CrowdStrike Inc." That is the operating subsidiary of the registrant, CrowdStrike Holdings, Inc. The group site is the right `website_url` for the holding company.
- **Broadcom (24): accepted with override.**
  - The page title and og:title are "Broadcom Inc. | Connecting Everything", the record's name.
- **Intuitive (7): `needs_evidence`.**
  - Both https://www.intuitive.com/ and the P856 form return an 846-byte Incapsula "Request unsuccessful" page with HTTP 200.
  - I did not try to get past it. Its new-sources entry should not be registered.
  - A re-proposal needs a page on the domain that names Intuitive Surgical and that actually loads.
- **Arista (22): `needs_evidence`.**
  - https://www.arista.com/ answers 301 to /en/, and /en/ answers HTTP 406 with an empty body. I tried three times, with and without Accept headers.
  - The proposer reports HTTP 200, so the response may depend on the client. I did not use a browser.

The three override locators are in `checked_locator`. Each keeps the proposal's Wikidata clause unchanged.

## Holds (19): all right

- **CIK on more than one item, or several root sites:**
  - Apple: 109 P856 values with no preferred rank. Both https://apple.com/ and https://apple.com.cn/ are normal-rank roots; mac.com is deprecated.
  - Twilio: authy.com and twilio.com, both normal rank.
  - Snowflake: the CIK is on two items, Q22078063 "Snowflake Inc." and Q124040368 "Castor Maritime". The second looks like a Wikidata error, but either way the join is ambiguous.
- **Homepage refused curl:** I curled each once at 09:28 UTC and got the same refusals.
  - 403: Intel, Adobe, Cadence, Rockwell (after an http to https redirect), Tesla, Oracle and Alphabet (abc.xyz).
  - 202: Amazon, its bot-check response.
  - 400: Meta.
  - HTTP/2 stream error: ServiceNow.
  - In each case Wikidata has one item and a preferred or single root. Only the site check is missing.
- **No Wikidata item:** Autodesk, ABB, Guardant Health, Tempus AI and GE HealthCare have none, even in unpadded form or at deprecated rank.
- **DigitalOcean (sec-1582961):** the hold is right, but its reason is slightly off.
  - Q5275937 ("Digital Ocean") does carry CIK 0001582961, at **deprecated** rank, and its P856 https://www.digitalocean.com/ is also deprecated. The truthy `wdt:` query hides both.
  - Suggested reason: "Wikidata Q5275937 carries this CIK only at deprecated rank, so there is no usable join."

## Evidence shape

Recommendation: register Wikidata and cite it as a second evidence item. The homepage alone shows that a site names a brand. Only Wikidata ties that site to the SEC registrant, so the CIK join is load-bearing evidence.

- **The problem today.** The join sits only in the locator text, under a source that is not in the registry. A reader of `website_url.evidence` cannot follow a `source_id` to it.
- **What to add.** Batch 72 registers `wikidata-query-service`, and its reuse line already covers P856 and P5531. Add a second item, for example `{"source_id": "wikidata-query-service", "locator": "item Q128896: SEC CIK (P5531) 0000002488; official website (P856) https://www.amd.com/ (normal rank)"}`.
- **The tool gap.** `apply_reviewed_batch.py` writes one evidence item per line, so this needs a small follow-up pass or a script option.
- **If that waits.** The current shape is acceptable, because all 25 records are also in batch 72. Once batch 72 lands, each record carries its Wikidata QID with Wikidata evidence, and the QID in the locator can be traced on the record. The homepage stays the right primary source: it shows that the URL is live and belongs to the named company.

## For the applier

- Apply the 23 accepted lines with `--locator-override` for `sec-1321655`, `sec-1535527` and `sec-1730168`, using their `checked_locator` text.
- Hold `sec-1035267` (Intuitive) and `sec-1596532` (Arista). Their new-sources entries will not register.
- Optional: Broadcom's new-sources reuse line says "footer or structured data". Its name comes from the page title, so "footer, title or structured data" would fit better.
- Recheck that each field is still null and `not_researched` at apply time.
