# Review notes: BLS government_level (2026-12-18)

## Summary

The one line is **accepted**: `us-bureau-of-labor-statistics` gets `subtype_details.government_level` = `"federal"`.

- The banner text is on the live page.
- "federal" is worded the same way as the MA PE board's "state".
- The field is still null and `not_researched` at HEAD.
- The URL is not registered yet.

I also **agree with the headquarters hold**. An official Census geocoder check puts the page's "Washington, DC" street address in Prince George's County, Maryland, inside the Suitland census-designated place (CDP), with no incorporated place. This case is sharper than Chestnut Hill, because the state differs as well as the city.

## Independence and scope

I read the page in a new built-in-browser tab that I opened myself (tab-13) and closed when I was done. I did not touch tab-6. I opened no forms, cookie banners or challenge pages. The page loaded directly; there was no challenge page.

The only other request I made was one read-only call to the U.S. Census Bureau geocoder, described under check 5. Its response is saved in `<scratch>/reviewer-44/b65/geo.json`.

I wrote only `verdicts.jsonl` and this file.

## Check 1: banner text

On 2026-12-18 I read the rendered page `https://www.bls.gov/bls/contact.htm`, titled "Contact BLS : U.S. Bureau of Labor Statistics". The page text begins, in this order:

1. "An official website of the United States government"
2. "Here is how you know"
3. "United States Department of Labor". This is a link to `https://www.dol.gov/`, next to an image with alt text "Department of Labor Logo".
4. "U.S. BUREAU OF LABOR STATISTICS"

So the proposal's locator is accurate as written. The collapsed "Here is how you know" panel also says the reader should make sure they are on a federal government site. That is the page's own use of the word "federal". The applier could add it to the locator if they want, but it is not needed.

## Check 2: wording

The MA PE board record has `government_level` = `"state"`: lowercase, one word, the level of government only. `"federal"` follows the same pattern. The schema allows any non-empty string or null for `government_level.value`, so `"federal"` is valid.

The `evidence_summary` calls the Department of Labor "a federal executive department". The page does not say that, but it is true, and the value does not rest on it.

## Check 3: field state

At HEAD `5c1927f`, which is the `base_commit`:

- `subtype_details.government_level` is null, with no evidence and a null `review_status` and `as_of`.
- `value_status["subtype_details.government_level"]` is `not_researched`.

`scripts/check_proposals.py` passes the line (it checks format only).

## Check 4: source registration

Neither `https://www.bls.gov/bls/contact.htm` nor the key `bls-contact-page` is in `dataset/sources.json`, including after normalising the scheme, `www.` and any trailing slash. BLS already has four registered sources (`bls-about`, `org-id-check-us-bureau-of-labor-statistics`, `bls-agricultural-engineers`, `bls-ep-table-5-4`), all at other URLs.

The new entry has the same keys as the registry entries, and its `source_type` (`official_organization_page`) is already used elsewhere. Its reuse line excludes addresses and phone numbers, which fits: the page footer has both.

Because the proposal's `source.url` matches this new entry, `apply_reviewed_batch.py` will register it. This avoids the problem in batch 61, where the dictionary source would have been dropped.

## Check 5: headquarters hold

I agree with holding `headquarters_area`.

The page footer gives the Office of Publications and Special Studies at the Suitland Federal Center, 4600 Silver Hill Road, "Washington, DC 20212-0002". I geocoded that street address with the U.S. Census Bureau geocoder (`geocoding.geo.census.gov`, Public_AR_Current benchmark). It returned:

| Geography | Result |
|---|---|
| State | Maryland |
| County | Prince George's County |
| Census designated place | Suitland CDP |
| Incorporated place | none |

I queried it with the street address under the Census Bureau's own ZIP (20233), which is the same building. The geocoder matched the street location.

So this is not like Chestnut Hill, where only the city label was in doubt within Massachusetts:

- If `city` means postal city, the value would be Washington, District of Columbia.
- If it means physical location, the value would be Suitland, Maryland.

Suitland is a CDP with no incorporated place. A municipality convention would therefore also need to say whether a CDP name counts as a city.

Under a postal-city convention, `region` would name a jurisdiction (the District of Columbia) that the building is not in. The hold is right until the maintainer settles the same open convention that blocks boston-college. That convention should also say what `region` means when the postal city and the physical location are in different states.
