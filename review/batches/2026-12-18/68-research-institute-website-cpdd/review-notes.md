# Review notes: CPDD website_url correction (2026-12-18)

## Summary

The one line is **accepted**. `umass-boston-cpdd` `website_url` changes from `https://www.umb.edu/cpdd/` to `https://sites.google.com/umb.edu/cpdd/home`.

The center's own page on umb.edu announces the move and links to the new site. The new site is plainly the same center, with current content. This corrects an outdated value; it does not contradict it.

There are two things for the applier:

1. **Locator spacing.** The proposal's locator says `here : Center`, but the page reads `here: Center`. `apply_reviewed_batch.py` copies the proposal locator into the evidence, not `checked_locator`. Please apply with `--locator-override` using the `checked_locator` text in `verdicts.jsonl`.
2. **Reuse line.** It needs widening. Suggested wording is under check 6.

## Independence and scope

I fetched both pages myself with curl and a generic browser User-Agent. My copies and the text I extracted from them are in `<scratch>/reviewer-44/b68/`.

I wrote only `verdicts.jsonl` and this file.

## Check 1: the move notice on umb.edu

I fetched `https://www.umb.edu/cpdd/` on 2026-12-18. It returned HTTP 200 with no redirect, 35,588 bytes.

- **Title:** "Center for Peace, Democracy & Development - UMass Boston".
- **Footer:** "Copyright © University of Massachusetts Boston".
- **Notice:** right under the heading "Building Human Security", the page reads: "We have moved! You can find the new CPDD website here: Center for Peace, Democracy & Development". The link text is the center's name and the `href` is exactly `https://sites.google.com/umb.edu/cpdd/home`.
- **Spacing:** in the raw HTML, "here" sits inside a `<strong>` and is followed directly by a colon, so there is no space before the colon.

## Check 2: is the new page the same center?

I fetched `https://sites.google.com/umb.edu/cpdd/home` on 2026-12-18. It returned HTTP 200 with no redirect, and `og:url` is the same URL.

- **Name and school:** the page's title and site name are "CPDD". Its heading block reads "Center for Peace, Democracy & Development" and then "McCormack School of Policy & Global Studies".
- **Same text:** it repeats, word for word, the mission paragraphs that are still on the umb.edu page. That includes "The Center for Peace, Democracy, and Development (CPDD) …", which matches the record's `display_name`, and the description of CPDD as "an action-oriented academic center situated within a policy-based public research institution".
- **Current content:** it links a "Center for Peace, Democracy & Development 2025-26 Annual Report" marked "Released: August 24, 2026". Its navigation has live sections: People, Key initiatives, seven Labs, Blog, News & Events and Small Grants.
- **Contact block:** it places the center in UMass Boston's Department of Conflict Resolution, Human Security and Global Governance, on the UMass Boston campus, with an email address on the umb.edu domain.

This is the same center, and the site is current.

## Check 3: correction, not contradiction

This is an unambiguous correction. The source for the move is the page that is the current `website_url` value, and it says the center has moved.

The umb.edu page does still load. It is more than a bare redirect notice: it keeps the mission paragraph and links to three degree programs on umb.edu. But every center link on it goes to the Google site:

- the move link;
- "four key areas of work";
- all four "Areas of Impact" tiles.

No `umb.edu/cpdd/` subpage is linked anywhere on it. So the old URL is now a landing stub pointing at the new site. The center's live content, with its people, labs, news and reports, is only on the new site.

## Check 4: is a sites.google.com/umb.edu/ URL acceptable?

Yes.

- In a Google Sites URL of the form `sites.google.com/<domain>/<site>`, the middle part is the Google Workspace domain that owns the site. Here that domain is `umb.edu`, the university's own.
- The link comes from the university's official page for the center.
- The dataset already accepts hosted-platform websites when the organization itself uses them: `northeastern-university-simbiosys-lab` is on `sites.google.com/view/…`, which is a weaker consumer path, and eight labs are on `github.io`.

The proposal's `ambiguity` note is accurate.

## Check 5: current value at HEAD

At HEAD `8ec7e4e`, `website_url.value` is `https://www.umb.edu/cpdd/` and `value_status.website_url` is `populated`. Both equal the proposal's `current_value` and `current_status`.

The proposal's `base_commit` is `8d63ba2`. The commit between that and HEAD, "Set headquarters city for 99 research institutes", changes `dataset/sources.json` but not this record or the `org-page-umass-boston-cpdd-home` entry.

The applier checks only `value_status`, not the current value, so this comparison had to be done here. `scripts/check_proposals.py` passes the line (it checks format only).

## Check 6: reuse line for `org-page-umass-boston-cpdd-home`

The current line is "Host-organization statement only; no other page text." Suggested replacement:

> Host-organization statement (page title and footer) and the center's site-move notice with its link to the new website only; no other page text.

It still excludes the mission text, the program list and the university's address and phone number in the footer.

## Check 7: other fields citing the old URL

- **`recruiting_routes`:** `[]`. Nothing to change.
- **`headquarters_area`:** empty and `not_researched`.
- **`display_name` and the current `website_url` evidence:** both cite `research-jobs-targets` (targets.csv `start_url`). The `website_url` evidence is replaced when the value changes. The `display_name` evidence is a pinned snapshot and stays valid, since the name is unchanged.
- **`subtype_details.host_organization_id`:** cites `org-page-umass-boston-cpdd-home`, which is the old URL. That evidence stays valid, because the page still loads with its UMass Boston title and footer, and its locator already mentions the move. No change is needed.
- **Elsewhere in the repo:** the old URL appears only in this record, in `dataset/records.jsonl` (a generated index that will refresh), in the registered source URL above, and in the historical `receipts/62-research-institute-host-organization.json`. No other record cites it.

## Lead, not in scope

Batch 57 held CPDD's `headquarters_area` because the umb.edu page showed only the university-wide footer. The new site has a center-specific location block that places the center on the UMass Boston campus in Boston, MA. A city-only proposal could now cite that block, without copying the street address.
