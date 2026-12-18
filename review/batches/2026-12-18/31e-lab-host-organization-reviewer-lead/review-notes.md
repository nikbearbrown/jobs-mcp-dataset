# Review notes: batch 31e, one lab host line (harvard-digital-reskilling-lab)

I am the independent reviewer. I proposed none of this line. I did write the 31d hold that it overturns.

## Verdict: accepted
`harvard-digital-reskilling-lab` → `subtype_details.host_organization_id` = `harvard-university`.

## Checks
- **Refetch.**
  - I fetched https://aiinstitute.hbs.edu/digital-reskilling with curl, a generic desktop Chrome User-Agent and no contact headers, at 11:45:29 UTC.
  - It returned HTTP 200 after one redirect, which adds a trailing slash. The html sha256 begins `a3d8bae912f6002c`.
  - The page had no challenge marker (cf-chl, "just a moment", sgcaptcha, "verify you are human").
- **Is the tag a statement about the lab's home? Yes.**
  - Both `name="description"` and `og:description` begin "The Digital Reskilling Lab at HBS researches …". That sentence is about the lab, and "at HBS" names where the lab is.
  - It is the lab's own page text, not the shared header or footer.
  - The 31d hold was wrong: my 31d scan read only the body text, missed the meta tags, and so saw Harvard only in the site chrome.
  - Nothing on the page names a second home. The page mentions "partnerships" generally and names no partner institution.
- **Is `harvard-university` the right ID? Yes.**
  - HBS is a Harvard school. Under batch 31's convention (review-notes, "Convention check"), Harvard school and department labs record `harvard-university`, as for GSD Just City, HLS A2J and HKS GPL.
  - An academic-unit record `harvard-hbs` exists, but batch 31 does not use school records as lab hosts.
- **Field state at af3dcda:** the host value is null, and `value_status["subtype_details.host_organization_id"]` is `not_researched`, which matches `current_status`.
- **Locator:** the quoted phrase "The Digital Reskilling Lab at HBS" is 6 words and appears in both tags. My `checked_locator` names both tags. That is optional; the proposal's locator is accurate as written.
- **Source:** the cited URL matches the registered `org-home-harvard-digital-reskilling-lab` exactly, without the trailing slash. The redirect is noted in `release_or_version`. That field gives no sha256; mine is recorded in verdicts.jsonl.
- **Proposed reuse text: fine as written.** It keeps the name, link and paraphrased meta description, and adds "the host affiliation that tag states, restated as an organization ID". That covers this line and nothing more. Apply it in place of the current text.
