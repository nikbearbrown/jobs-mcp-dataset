# Review notes: batch 82b, healthcare `description` (Brigham and Women's, MGH)

Reviewed 2026-12-18 by the same independent reviewer as batch 82; I did not write the proposals. Verdicts are in `verdicts.jsonl` in this folder, in proposal order. This review changed no records, sources, receipts, scripts, proposals or git state.

## Result

Both lines are **accepted**: `An academic medical center that helped found the Mass General Brigham health care system.`

This is the replacement wording from the batch 82 review. The pages still support it, and both fields are still null and `not_researched`.

## Checks

1. **Pages.** I re-fetched both cited about pages with curl at 10:11 UTC (HTTP 200). I used a generic Chrome User-Agent with no contact details, and saved the pages in the new folder `<scratch>/reviewer-82b/dl/`.
   - `https://www.brighamandwomens.org/` and `https://www.massgeneral.org/` still redirect once to these pages.
   - On each page, `name="description"`, `og:description` and `twitter:description` are identical and unchanged since batch 82. They call the hospital a world-class academic medical center and a founding member of the Mass General Brigham integrated health care system.
   - Each page's visible intro also says the hospital is a founding member of Mass General Brigham and an academic medical center.
2. **Value.**
   - "Academic medical center" is the tag's own type.
   - "Helped found" restates "a founding member".
   - "World-class" is dropped, and nothing is added.
   - The longest run of words shared with the tag is 4 ("the Mass General Brigham"); in batch 82 it was 12.
   - The two hospitals get the same description because MGB uses the same sentence for both.
3. **Field state.** HEAD is `a0416ae`, the batch 82 apply.
   - That commit did not touch either record, and neither file has uncommitted edits.
   - In both records, `description.value` is null with empty evidence, and `value_status.description` is `not_researched`.
4. **Source and reuse.** Each URL matches exactly one registered source: `org-home-brigham-and-womens-hospital` or `org-home-massachusetts-general-hospital`. Both reuse lines were widened in `a0416ae` and now cover "a short paraphrased self-description (page meta description)".
5. **Shape.** `scripts/check_proposals.py` passes ("2 candidate lines pass format checks"). With the line's source and locator, each value validates against `dataset/record.schema.json` in an in-memory simulation. Nothing was written.

## For the applier

- Apply both lines with `--mode set`. No `--new-sources` and no locator override are needed.
