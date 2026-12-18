# Review notes: batch 58b, Day Laboratory headquarters_area re-cite

Reviewer: the batch 58 reviewer, 2026-12-18 (EST). This line follows my own batch 58 lead, so this is not a fully independent review.

## Summary

**1 line, accepted.** The line sets northeastern-university-day-laboratory to Boston, Massachusetts, US. The re-cited contact page is the lab's own, and it gives a lab-specific address in Boston. One wording fix is suggested below; it does not block the line.

## How I fetched

- **Fetch:** one `curl` GET of https://daylab.northeastern.edu/contact/ at 04:31:53 EST, with a generic desktop Chrome User-Agent. It returned HTTP 200 with no redirect.
- **Parsing:** I read the page with `python3 -I`.
- **Scratch copy:** <scratch>/reviewer-58/b58/contact.html

## Checks

1. **The quote is on the page.**
   - The page is titled "Contact" and has a "CONTACT INFORMATION" heading.
   - Under that heading, the "Office Address" line ends "Boston, MA 02115".
   - A "Mailing Address" block below it ends "Boston, MA 02115-5005".
   - The university boilerplate footer, which caused the batch 58 hold, is still at the bottom. The cited lines are separate from it and lab-specific: they sit next to the lab's contact email and name a campus building and rooms.
2. **The page is the lab's own.** It is on daylab.northeastern.edu, the host of the record's `website_url`, and it has the same site menu as the lab home page (RESEARCH / PEOPLE / PUBLICATIONS / CONTACT / JOIN US).
3. **The field is empty at HEAD 6bc2bdc.** `headquarters_area` is {null, null, null} with evidence [], and value_status is `not_researched`. The record file is unchanged since the seed commit.
4. **The URL is unregistered.**
   - The URL is not in dataset/sources.json, either exactly or after normalizing scheme, `www.` and trailing slash.
   - The new id `lab-loc-northeastern-university-day-laboratory-contact` does not collide with an existing id.
   - Batch 58's home-page source for this lab, `lab-loc-northeastern-university-day-laboratory`, was not registered, so no entry is left unused. sources.json has 267 `lab-loc-*` entries: 270 minus the 3 held lines.
5. **The locator wording is accurate:** 'lab "Contact" page, "CONTACT INFORMATION", "Office Address" line [building and room omitted] ending "Boston, MA 02115"'.
   - It omits the building, room, street and email.
   - The new source's reuse line covers city and state only.

## One wording fix (not blocking)

**What I found:**
- The `release_or_version` field gives "html sha256 f5f2fdef7c7f052b…". That hash matches, byte for byte, the copy of this page I fetched at 04:23 EST for batch 58.
- The page embeds a per-request WordPress token that changes on every request. My fetch at 04:31 differs from the 04:23 copy only in that token and a trailing newline. So an independent fetch would almost certainly hash differently; the stated hash is probably of my copy.
- The visible text is identical, so the evidence and value are unaffected.

**Suggested fix:** reword the field to say whose fetch the hash comes from, or use a hash from the proposer's own fetch.
