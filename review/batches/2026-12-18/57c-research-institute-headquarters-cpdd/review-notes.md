# CPDD headquarters area re-proposal review notes (batch 57c), 2026-12-18

## Summary

I accepted the single line. It sets `umass-boston-cpdd` `headquarters_area` to Boston, Massachusetts, US. Everything checks out:

- The Center's own site has a footer contact block that ends "Boston, MA 02125".
- The block is the Center's, not a UMass Boston template.
- The field is still empty.
- The source is not yet registered.
- The locator is accurate and leaves out the room, street, phone and email.

I am a separate reviewer. I wrote only `verdicts.jsonl` and this note. I did not change records, sources, receipts, scripts or git state. Checks ran at about 09:20 UTC on 2026-12-18, at HEAD `9e844ff`, which is also the proposal's base.

| Lines | Accepted | Needs evidence | Conflict | Rejected | Duplicate |
|---|---|---|---|---|---|
| 1 | 1 | 0 | 0 | 0 | 0 |

## Fetches

Both fetches used curl with a generic browser User-Agent and no contact details.

| URL | Status | Time (UTC) | Bytes | sha256 |
|---|---|---|---|---|
| https://sites.google.com/umb.edu/cpdd/home | 200, no redirect | 09:20:28 | 181,472 | `49a408692300d3bff5583aee4ee011fd405e2e9bfb124024b4e43093ba5529e2` |
| https://www.umb.edu/cpdd/ | 200, no redirect | 09:20:55 | 35,588 | `8e547d444a674877e830dc453c66403aa21e0f33c4925a97f9c9486d62a93371` |

## Checks

1. **The block belongs to the Center.**
   - The page header names the Center for Peace, Democracy & Development and the McCormack School of Policy & Global Studies. The site is on UMass Boston's Google Sites domain.
   - The old umb.edu page still says "We have moved!" and links to this site. That matches the batch 68 change to `website_url`.
   - The page's `<footer>` holds one contact block. It begins "Loc:" with the Center's building and room, then the department line "Department of Conflict Resolution, Human Security and Global Governance, UMass Boston.", a street line, and "Boston, MA 02125".
   - The block is followed by a phone number and an email address. The phone differs from the one in the university footer on the old umb.edu page.
   - This is not a site-wide UMass template. The UMass Boston footer does not appear on the Google site at all, and "Boston, MA 02125" occurs only once on the page.
   - The batch 57 hold cited only the university-wide footer on the old umb.edu page, so this is the evidence that hold lacked.
2. **Value.** Boston, Massachusetts, US matches the block. The block names Boston, a municipality, not a postal place such as Chestnut Hill, so the batch 55 postal-place question does not arise.
3. **Field state.** At HEAD `9e844ff` the field is still empty:
   - `headquarters_area.value` is all null, `evidence` is empty and `review_status` is null.
   - `value_status.headquarters_area` is `not_researched`, which matches the proposal's `current_*`.
   - The working tree equals HEAD.
4. **Source.** `dataset/sources.json` has no entry for any `sites.google.com/umb.edu/cpdd` URL, and the ID `org-page-umass-boston-cpdd-site` is unused. The new entry's reuse line excludes street, room, phone and email, which fits the locator. `scripts/check_proposals.py` passes the line.
5. **Locator wording.** The locator matches the page:
   - It says the block begins "Loc:", omits the building and room, quotes the department line, omits the street, and quotes "Boston, MA 02125".
   - On the page the department line breaks before "UMass Boston."; the quote joins the two lines with a space.
   - It contains no room, street, phone, email or person name.

   `checked_locator` equals the proposal locator, so no override is needed.

## For the applier

- Pass `new-sources.json` as it is.
- Confirm the field is still null and `not_researched` when applying.
