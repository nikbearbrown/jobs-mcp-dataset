# Review of batch 86f: company descriptions, reworded

Executive summary: **both lines are accepted.** Each value matches its cited paragraph and states nothing as fact that the page only claims. No copied run is longer than 3 words. Both fields are still `not_researched`. The reuse texts are fine. `startup-site-adden-energy` is the right source for Adden.

I am independent here: I did not write these lines or the 86d originals. Base: d94f9c4. HEAD has since moved to 6a93ab7 ("Add descriptions for six more companies"). That commit touches only `dataset/sources.json`, not these records. At 6a93ab7 both fields are still `not_researched`, `org-page-airanaculus-about` is still unregistered, and the `startup-site-adden-energy` reuse line is unchanged.

| Record | Verdict | Fetch (UTC, 2026-12-18) | Longest copied run |
|---|---|---|---|
| adden-energy | accepted | 11:47:37, HTTP 200, sha256 2f5c196d… | 3 words (proper subject term) |
| airanaculus | accepted | 11:47:38, HTTP 200, sha256 2438f2aa… | 2 words |

Neither page showed a challenge or bot check. Both were fetched with curl and a generic User-Agent.

## adden-energy

- The cited paragraph is the third `<p>` of body text, under "Dynamic stability", as the locator says.
- The 86d problem was that the separators were said to "heal themselves", which is a capability claim. The replacement attributes it instead: "it describes as self-healing", "an effect it calls dynamic stability". The page calls it a "phenomenon", and "effect" is a fair paraphrase.
- Origin, patents and "world's first" are left out.
- The page hash differs from the proposal's (e6097bf0… then, 2f5c196d… now). The paragraph text is the same, so the change is most likely the page's rotating script tokens.
- **Source:** the URL `https://addenenergy.com` is registered twice:
  - `startup-site-adden-energy` is titled "official website".
  - `startup-route-adden-energy-1` is titled "recruiting navigation", and its reuse line covers only a navigation link.

  The site source is the right one to cite. The proposed widening is fine: "Company operating name, public homepage URL, and a short paraphrased self-description (homepage third paragraph of body text) only; no other source prose."

## airanaculus

- The cited paragraph is the opening `<p>` under the h1 "About AiRANACULUS", as the locator says.
- The 86d problem was that intended applications had been turned into deployment. The replacement keeps "for applications from smart cities to space" as a range of applications.
- "At the forefront" and "world's leading experts" are left out.
- **Minor, not a reason to reject:** the page says "reference architectures", and the value says "reference designs". If the applier wants the closer word, this optional exact alternative keeps the longest run at 3 words: *A company providing algorithms, reference architectures and products for intelligent radio-frequency and networking systems, for applications from smart cities to space.*
- **Source:** `org-page-airanaculus-about` (`https://airanaculus.com/about-us/`) is unregistered, and no other source uses that exact URL. The registered `startup-site-airanaculus` and `startup-route-airanaculus-1` both point to the homepage, so citing the About page under a new ID is correct.
- The new source's reuse line is fine: "Name, link and a short paraphrased self-description (About Us page opening paragraph) only; no other page text."

`python3 scripts/check_proposals.py` passes on the batch's proposals.jsonl: 2 lines pass the format checks.
