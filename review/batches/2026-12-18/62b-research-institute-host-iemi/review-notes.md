# Review notes: IEMI host organization (2026-12-18)

## Summary

The one line is **accepted**. `harvard-hls-iemi` gets `subtype_details.host_organization_id` = `harvard-university`.

- The quote is on the institute's own page.
- That page is on the same host as the record's `website_url`.
- "Housed at" supports a host link. The page's independence statement is about speech, endorsement and money, not about where the Institute sits.
- The value follows the convention that institutes point to the university record.
- The field is still null and `not_researched`, and the URL is not registered.

The `ambiguity` note, that this does not make Harvard the legal employer, is accurate and worth keeping.

## Independence and scope

I fetched the page myself with curl and a generic browser User-Agent. My copy and the text I extracted from it are in `<scratch>/reviewer-44/b62b/`.

The batch 62 review notes are where this lead came from. I read them only for the host-convention counts, and I recounted those from the records myself.

I wrote only `verdicts.jsonl` and this file.

## Check 1: quote

I fetched `https://endmassincarceration.org/our-relationship-with-harvard/` on 2026-12-18.

- **Response:** HTTP 200, no redirect, 41,934 bytes. The canonical link is the same URL.
- **Page date:** `article:modified_time` is 2023-10-12.
- **Page hash:** my copy hashes to `88639603…7b6c`, not the proposer's `d218f2e8…`. WordPress pages change bytes between requests, and the visible text is what matters here.

In the visible text, under the heading "Our Relationship with Harvard University and Harvard Law School" (the heading is split across two lines in the HTML), the first paragraph opens with the exact sentence:

> "The Institute to End Mass Incarceration is housed at Harvard Law School."

The page's `og:description` repeats it. The proposal's locator is accurate.

## Check 2: whose site

The record's `website_url` is `https://endmassincarceration.org/`, which is the same host. On the page itself:

- `og:site_name` is "Institute to End Mass Incarceration".
- The footer reads "© 2026 All Rights Reserved. Institute to End Mass Incarceration".
- The site's main navigation (menu item 496) links "Relationship with Harvard" to this exact URL.

So this is the institute's own official page, and `official_organization_page` is the right `source_type`.

I also tried to find a Harvard-side confirmation through HLS site search. The search results are rendered in the browser, so the raw HTML had no hits, and I did not pursue it further. The value rests on the institute's own statement. That is the same footing as other host values in the dataset, which rest on official organization pages.

## Check 3: does "housed at" support a host link?

Yes.

The page's second paragraph says the Institute is "a distinct and independent project within the Law School and University". It then says the Law School, the University and the Institute do not speak for one another or necessarily endorse each other's work. Finally, it says that although the Institute is housed at Harvard, it must raise its own funds for overhead and programs.

Read together, the page puts the Institute *within* Harvard, both "housed at" and "within the Law School and University". The independence it claims covers voice, endorsement and funding, not location or affiliation. A host link records where an institute sits, and it does not claim employment, control or funding. So "housed at" is enough.

The proposal's `ambiguity` field states that limit correctly. The applier could carry the same idea into `verification.method`, for example: "institute's own statement that it is housed at Harvard Law School; independent, self-funded project; not a legal-employer claim".

**Convention.** I recounted from the records at HEAD:

- Every other HLS research institute points to `harvard-university`: `harvard-hls-clje`, `-clp`, `-iglp`, `-olin` and `-petrie-flom`.
- Both HLS labs (`harvard-hls-a2j`, `harvard-hls-ylab`) also point to `harvard-university`.
- The `harvard-hls` academic-unit record itself points to `harvard-university`.

No research institute points to an academic-unit record. Pointing IEMI at `harvard-hls` would be the only school-level link in the dataset. So `harvard-university` is the right value, even though the page names the Law School.

## Check 4: field state

At `base_commit` `ae9e83d`:

- `subtype_details.host_organization_id` is null, with no evidence and a null `review_status` and `as_of`.
- `value_status` is `not_researched`.

HEAD has since moved to `292e1ee` ("Add Floor Finisher alias…"). That commit does not touch this record, `harvard-university` or `dataset/sources.json`. `scripts/check_proposals.py` passes the line (it checks format only).

## Check 5: source registration

Neither the URL nor the key `org-page-harvard-hls-iemi-harvard` is in `dataset/sources.json`, and no source on `endmassincarceration.org` is registered at all. I checked both the exact URL and a normalised form.

The new entry has the standard keys, and the `org-page-…` naming matches existing entries. Its reuse line ("Host-organization statement only; no other page text.") fits.

The proposal's `source.url` matches the new entry exactly, so `apply_reviewed_batch.py` will register it.
