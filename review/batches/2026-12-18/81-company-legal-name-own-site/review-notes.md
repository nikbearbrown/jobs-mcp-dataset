# Company legal names from the company's own site: review notes (batch 81), 2026-12-18

## Summary

I accepted all 29 lines. Each quote is on the cited page, either in my own curl copy or in my own browser read. Each value matches its quote character for character. Each statement names the registrant, not a subsidiary, as the party, operator, provider, owner or controller. Each value passes the display_name cross-check: 22 lines directly, ignoring case and punctuation, and 7 with the allowed CORP → Corporation or INC → Incorporated expansion.

- **Required overrides: none.**
- **Recommended overrides: four,** in each line's `checked_locator`.
  - Teladoc and IBM: they add a second, stronger sentence from the same page.
  - Rockwell: it adds the controller sentence.
  - Tesla: it names the page section that holds the quote.
- **Comma forms.** HubSpot, UiPath and Rockwell take the company's no-comma form verbatim from its formal statement. For UiPath and Rockwell the SEC conformed name has the comma. The maintainer may want to decide which form wins (see "Comma forms").
- **Challenged hosts.** No cited host is one of tonight's challenged hosts. No page I loaded showed a challenge.

I am a separate reviewer. I wrote only `verdicts.jsonl` and this note. I changed no records, sources, receipts, scripts or git state, and did not fetch sec.gov.

| Lines | Accepted | Rejected | Conflict | Needs more evidence | Duplicate |
|---|---|---|---|---|---|
| 29 | 29 | 0 | 0 | 0 | 0 |

## Local checks

- **HEAD moved.** The proposals' base is aee2e88. HEAD is now 9e29b52, after four commits: bb43c90, 34be71d, 3ed43f7 and 9e29b52 (descriptions, and headquarters for academic units). None of them touches any of the 29 records, and none registers any of their URLs.
- **Field state.** At 34be71d every target `legal_name` is null, with no evidence, and `value_status.legal_name` is `not_researched`. The later commits change no company record.
- **Sources.**
  - None of the 29 source ids or URLs is in `dataset/sources.json` at 34be71d, and none was added after it.
  - Each URL is cited by exactly one line.
  - No URL appears in another batch's proposals or new-sources. The only other mention is the Salesforce terms URL as checked context in my own batch 70 notes, which does not register it.
- **Hosts.** Every page is on the record's `website_url` host, except HubSpot's, which is on legal.hubspot.com, a subdomain of it.
- **No copied details.** No street, suite, phone or EIN appears in the proposals, new-sources, held file or my verdicts.

## Cross-check against display_name

I lowercased both names, dropped punctuation and a "/XX" state suffix, and compared them.

- **22 lines match as they stand.**
- **7 lines match only with the expansion**, and the other words match exactly:
  - NVIDIA CORP → NVIDIA Corporation
  - INTERNATIONAL BUSINESS MACHINES CORP → International Business Machines Corporation
  - MICROSOFT CORP → Microsoft Corporation
  - ZEBRA TECHNOLOGIES CORP → Zebra Technologies Corporation
  - ORACLE CORP → Oracle Corporation
  - INTEL CORP → Intel Corporation
  - QUALCOMM INC/DE → Qualcomm Incorporated

## How I checked

- **curl.**
  - One GET per cited URL, 10:16:45–10:18:21 UTC, with a generic desktop browser User-Agent and no contact details, plus 12 context pages up to 10:18:36.
  - Saved to my own empty folder and parsed with `python3 -I` and my own stdlib text parser.
  - Retries:
    - MongoDB over HTTP/1.1 at 10:19:53 (about 90 s).
    - ServiceNow over HTTP/1.1 at 10:21:24 (no response in 120 s).
    - Palo Alto Networks at 10:23:23.
  - Palo Alto Networks: the first fetch returned HTTP 200 with an unrelated, stale 2024 homepage and no terms text. It was not a challenge page. The second fetch returned the real terms.
- **Hashes.**
  - 11 hashes match the proposer's: Manhattan Associates, Palantir, Veeva, MongoDB, Fastly, Datadog, Zscaler, UiPath, IBM, Zebra and Teradyne.
  - 9 differ because those pages have per-request parts: NVIDIA, BioMarin, Salesforce, Palo Alto Networks, HubSpot, Teladoc, AMD, Microsoft and Synopsys. The quoted text is unchanged.
- **Oracle.** curl got HTTP 200 with the full terms this time, so I checked it by curl and did not need the browser.
- **Browser.** I used it only for the eight lines where curl was refused again:

  | Line | curl result |
  |---|---|
  | Arista | 406, empty body |
  | Rockwell | 403, Akamai "Access Denied" |
  | Tesla | 403, Akamai "Access Denied" |
  | Intel | 403, Akamai "Access Denied" |
  | Adobe | 403, Akamai "Access Denied" |
  | ServiceNow | no response, twice |
  | Broadcom | 200 shell, 16 characters of text |
  | Qualcomm | 200 shell, "You need to enable JavaScript to run this app." |

  - I read each page once in my own new tab (tab-11), 10:25:54–10:27:18 UTC. Read only: no clicks, forms or banner answers.
  - A script read the text and looked for challenge wording.
  - Broadcom and Qualcomm needed a plain wait (10 s and 4 s) for their script to render. Adobe's text rendered within a few seconds.
  - No page showed a CAPTCHA, "Just a moment" or other challenge. I closed tab-11 and did not touch the `seed` tab.
- **Bot-check markers.** These hits are form widgets, not challenges:
  - reCAPTCHA or hCaptcha form scripts on BioMarin, Palo Alto Networks, Teradyne and NVIDIA;
  - Cloudflare's passive `jsd/main.js` tag on Synopsys, Broadcom and Qualcomm.

## Your points

1. **Quote, role, exact value, registrant.** All 29 pass. Every value appears character for character inside its quote, and each statement names the registrant, not a subsidiary.
   - **Subsidiaries elsewhere on cited pages** are not the value:
     - Broadcom, U.S. Inc. (DMCA service provider);
     - Qualcomm Technologies, Inc. (footer only, "a subsidiary of Qualcomm Incorporated");
     - Datadog Ireland Limited (GDPR Article 27 representative);
     - Zscaler's US subsidiaries (Data Privacy Framework list).
2. **Multi-entity clauses.** In all three the registrant is a named party.
   - **Microsoft:** Microsoft Corporation is the default data controller; Microsoft Ireland Operations Limited covers only the EEA, UK and Switzerland.
   - **ServiceNow:** ServiceNow, Inc. is the party for the USA, Canada and Mexico; ServiceNow Nederland B.V. for everyone else.
   - **Adobe:** Adobe Inc. is the North American entity among the four the terms define as "Adobe", and notices go to Adobe Inc.
3. **Weaker statements.** I judge all three enough.
   - **IBM.** The statement "applies to IBM Corporation and IBM subsidiaries". Its controller clause names "International Business Machines Corporation (IBM Corp.)". The next sentence gives the IBM Corp. contact as International Business Machines Corporation. ibm.com/legal separately says "United States trademarks owned by International Business Machines Corporation (“IBM”)". I recommend the override that adds the contact sentence.
   - **Teladoc.**
     - The cited sentence ("owned by Teladoc Health, Inc.") is in section 6.
     - The same Terms of Service define "Teladoc", the party to "the legal agreement between you and Teladoc Health", as Teladoc Health, Inc. and its affiliates and subsidiaries.
     - Arbitration notices go to Teladoc Health, Inc.
     - Section 21 says "Teladoc Health, Inc. is headquartered in New York, New York, in the United States of America".
     - I recommend the override that names sections 6 and 21.
   - **Palantir.** The quote is twice in the raw HTML, in the page's own `__NEXT_DATA__` rich text under "1. Acceptance of Terms". The next sentence is "The Site is owned and operated by Palantir". That is the page's served content, so it is fair evidence. The locator's ambiguity already says the page is drawn by script.
4. **Browser reads.** All eight re-reads match their locators exactly. Tesla's quote, with straight quotes, opens the "Full Self-Driving (Supervised) Rideshare Terms of Service" section; the "Robotaxi Terms of Service" section repeats it with curly quotes. Oracle needed no browser read (see "How I checked").
5. **Challenged hosts.** None of the 29 cited hosts is on tonight's list. Five lines cite a sibling host on the same domain, and none of those pages showed a challenge to me:
   - NVIDIA: www.nvidia.com
   - Qualcomm: www.qualcomm.com
   - Zebra: www.zebra.com
   - Oracle: www.oracle.com
   - HubSpot: legal.hubspot.com

   No line cites abc.xyz, cadence.com or cloudflare.com.
6. **Field state and sources.** See "Local checks".

## Comma forms

Every value matches its own quote exactly. Where the company writes its name in more than one way:

| Line | Value (as quoted) | Other forms on the same site | display_name |
|---|---|---|---|
| HubSpot | HubSpot Inc. (terms, operator clause) | "HubSpot, Inc." in the privacy policy postal block and the copyright line | HUBSPOT INC |
| UiPath | UiPath Inc. (privacy controller and incorporation statements; legal terms) | "UiPath, Inc." in the site-wide trademark notice | UiPath, Inc. |
| Rockwell | Rockwell Automation Inc. (the only full-name statement on the page) | none found on this page | ROCKWELL AUTOMATION, INC |
| Teladoc | Teladoc Health, Inc. (ToS section 6) | "Teladoc Health, Inc," in the ToS intro; "Teladoc Health Inc." in the 2019 Terms and Conditions party clause | Teladoc Health, Inc. |
| Teradyne | Teradyne, Inc. (privacy defining clause) | "Teradyne Inc." in the controller contact block and footer | TERADYNE, INC |
| MongoDB | MongoDB, Inc. (terms) | "MongoDB Inc." in the privacy controller clause, per the proposer; it timed out for me | MongoDB, Inc. |

- **Why I accepted the no-comma forms.** I accepted HubSpot, UiPath and Rockwell as verbatim formal statements. That follows the convention, and the dataset already keeps source spellings such as "Nanopath Inc" from Form D.
- **For the maintainer.** For UiPath and Rockwell the SEC conformed name in the record carries the comma, which suggests the charter form has it. If the maintainer prefers the charter form, these two lines, and HubSpot, are the ones to revisit. Teladoc, Teradyne and MongoDB already agree with the comma form.

## Effective dates (for the applier)

The applier sets `as_of` to the line's `effective_date`, or to `accessed_on` (2026-12-18) when that is null.

- **Lines with a page date.** 12 lines carry one: BioMarin, Manhattan Associates, Salesforce, HubSpot, Teladoc, Fastly, Datadog, Zscaler, AMD, IBM, Intel and Qualcomm. I confirmed each on the page.
- **Dates left out.** Four pages state a date the proposals leave null:
  - Zebra: "V7 Effective Date July 27, 2026"
  - Synopsys: "This Policy is effective March 7, 2022."
  - Oracle: "Last Revised: August 10, 2024"
  - Adobe: "Effective as of October 3, 2025"

  This is harmless, since every name was live on 2026-12-18. If you want one rule for all 29, pass `--as-of 2026-12-18`.

## Applying

- **Lines and sources.** Apply all 29 and register all 29 new sources.
- **Overrides.** Use the `checked_locator` of sec-1477449, sec-51143, sec-1024478 and sec-1318605 as `--locator-override` if you take the recommended overrides. The other 25 keep the proposer's locator.

## Not reviewed

I did not check the five lines in `held.json` (Meta, Alphabet, CrowdStrike, Cadence, Cloudflare). I did not open any page on those hosts.
