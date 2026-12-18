# Batch 96: university headquarters by physical locality

Proposer: the coordinating session, 2026-12-18 17:40–17:46 UTC. Base commit: `906f9034693ae8377dc6220cb2db7cd95e99f0f0`.

## What and why

- One line: `boston-college` `headquarters_area` = Newton, Massachusetts, US.
- Batch 02 held Boston College because IPEDS CITY is "Chestnut Hill", a postal village rather than a municipality. The dataset owner decided on 2026-12-18 to record the verified physical locality and state (an official census-designated place is allowed) and to keep a different postal locality in the evidence.

## Method

1. IPEDS HD2024 (the same archive as batch 02, sha256 `d98425c1…f28345`): row UNITID 164924 gives ADDR "140 Commonwealth Avenue", CITY "Chestnut Hill", STABBR "MA", COUNTYNM "Middlesex County". The dictionary defines ADDR as the institution's street address or PO box and CITY as the city location of the institution. The ADDR here is a street address, not a PO box, so it is not a mailing-only address.
2. U.S. Census Bureau Geocoder, one-line address query with benchmark Public_AR_Current and vintage Current_Current, at 17:44 UTC: HTTP 200, one match, "140 COMMONWEALTH AVE, CHESTNUT HILL, MA, 02467". Geographies: Incorporated Place "Newton city", County Subdivision "Newton city", County "Middlesex County", State "Massachusetts". The response is saved in the proposer's scratch folder (sha256 prefix `3a645073957dbadc`).
3. City = "Newton" (the municipality's name without the "city" suffix, as batch 58 records municipalities), region "Massachusetts", country_code "US".

## Sources

- `ipeds-hd2024` (reused). Its reuse line currently says the street address and ZIP are not used. Proposed widened line: replace "Not used: street address, ZIP, telephone, …" with "Street address and ZIP used only as location evidence for a Census Geocoder lookup of an institution's physical locality, never as a field value. Not used: telephone, chief administrator name or title, or any other individual contact information."
- `census-geocoder-2026-12-18` (new): cited as a second evidence entry through `extra-evidence.json`.

## For the reviewer

- Rerun the geocoder query yourself and reopen the IPEDS row.
- Check that the line follows the 2026-12-18 decision: physical locality recorded, postal locality kept in the evidence, no headquarters inferred from a mailing address.
