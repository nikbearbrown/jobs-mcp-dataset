# Review notes: batch 86, company `description` (own-site meta descriptions)

Independent reviewer, 2026-12-18.

## Result

- **38 accepted.**
- **6 rejected, each with an exact replacement:** emvolon, sublime-systems, able-innovations, ras-labs, modalai and skyline-therapeutics. Five keep a claim the company makes, or strengthen one; ModalAI adds "US company".
- **The applier will stop on 26 of the 44 lines as they stand**, because their URL matches more than one registry entry. See "Before applying".
- **The reuse widening is right.** The exact text is below.

## Before applying: source resolution

`apply_reviewed_batch.py` resolves each line's source by its URL, through `source_for`, and stops unless that URL matches exactly one entry in `sources.json` and `new-sources.json` together. The proposer's notes say each target URL also matches other registered sources.

- **Single match:** 18 lines match only `startup-site-<id>`. Those will apply.
- **Two or three matches:** 26 lines also match `startup-route-<id>-1`, `sec-company-identity-<id>` or both, so `source_for` would stop. The 26 are:
  - pearl-bio, wibotic, cartesian-systems, veir, axiomatic-ai, amide, tutor-intelligence
  - evoloh, acumino, modalai, skyline-therapeutics, terrestrial-bio, qunett, kraken-robotics
  - quera, glidance, mvp-robotics, optigon, kernal-biologics, flexxbotics, atdev
  - haply-robotics, able-innovations, limax-biosciences, teradar, code-metal
- **Why `--source-id` won't help.** It forces one source for every line, and each line here needs its own `startup-site-<id>`.

These lines need a per-record source choice. `reused-sources.json` already gives each record its `startup-site-<id>`, so it could serve as the map. That means a change to the applier (or one apply per record), which is the coordinator's call. I changed nothing.

## State checked

- **Branch and HEAD.** The branch is `overnight/2026-12-18-dataset-batches`. The proposals' base is `ba8bc45`; HEAD is `265d664`.
- **What changed since the base.** The diff touches no company record.
- **Proposer's notes.** They name `265d664` as the base; the proposal lines say `ba8bc45`.
- **Field state.** At HEAD all 44 records have `description.value` null, empty evidence and `value_status.description` `not_researched`.
- **URLs.** Each record's `website_url` equals the fetched URL. Each `reused-sources.json` id is that URL's `startup-site-<id>`, and all 44 are registered with the reuse line "Company operating name and public homepage URL only; no source prose."
- **`scripts/check_proposals.py`:** "44 candidate lines pass format checks".
- **Schema.** All 44 records, with the value and a `startup-site-<id>` evidence entry written in, validate against `dataset/record.schema.json` in memory. Nothing was written to the record files.

## Fetches and challenge check

- **Fetch.** I fetched each of the 44 URLs once with curl, between 10:38:28 and 10:38:30 UTC:
  - a generic desktop Chrome User-Agent with no contact details;
  - `--compressed`, following redirects;
  - into a new, empty scratch folder.
  - I did not use the browser and did not fetch sec.gov.
- **Result.** All 44 returned HTTP 200 at their own URL with no redirect, and each served the site's real homepage and title.
- **No challenges.** No page has a SiteGround `sgcaptcha` redirect (HTTP 202), "Just a moment" or a Cloudflare challenge.
- **Form CAPTCHAs only.** These do not gate the page:
  - reCAPTCHA scripts or widgets in page forms: xyz-robotics, sublime-systems, qunett, quera, able-innovations and smartdrone;
  - Contact Form 7 Turnstile fields: evodenovo and teradar. Their `challenges.cloudflare.com` hits are the Turnstile loader and a preconnect.
  - Cloudflare's passive `jsd` script only: amide, sublime-systems and flexxbotics.
- **Tags.** I confirmed every tag the proposals use:
  - 42 use `name="description"`.
  - acumino and sublime-systems use `og:description`.
  - sublime-systems has no name tag.
  - acumino's name tag adds "unmatched ROI and scalability", which its og tag leaves out.

## Copied runs

I measured runs in lowercase, with punctuation removed and hyphens split. The longest shared run is 4 words or fewer on 42 lines. Two lines go over by my count, and both fall under the exceptions:
- **able-innovations:** "the ALTA Platform, a robotic system" is the name plus 3 words. The proposer's count missed it because the tag writes "Platform®". In the replacement, keep "transfer" singular; "lateral patient transfers and transport" would copy 5 words.
- **terrestrial-bio:** "therapies, starting with GLP-1" is 4 words when GLP-1, a subject term, counts as one.

The 4-word runs are all subject terms or plain connectors. The proposer's list also leaves out "unloading and case picking" (xyz-robotics) and "developing a strong" and "flexible hydrogel adhesive for" (limax-biosciences); these are within the limit.

## Rejected lines: exact replacements

Each replacement keeps the proposal's locator. Its longest shared run is 3 words or fewer, with two exceptions: ModalAI keeps the proposal's 4-word "on-board AI and", and Able keeps the ALTA name plus 3 words.

| Record | Problem | Replacement value |
|---|---|---|
| emvolon | "green methanol" states the company's environmental claim, for methanol made from stranded methane, as fact. | A company whose modular units convert stranded methane from waste gas into methanol. |
| sublime-systems | "lower-carbon" states the company's carbon-footprint claim as fact. The og tag is cut off ("[…]"), and the value rightly uses only complete sentences. | A company that makes a replacement for portland cement using its own manufacturing process. |
| able-innovations | "lowers physical strain" states the claimed effect ("reduces physical burden") as fact. | A company that makes the ALTA Platform, a robotic system for lateral patient transfer and transport. |
| ras-labs | "a human-like sense of touch" keeps the tag's marketing comparison as fact. | A company making tactile fingertip sensors for robotic grippers. |
| modalai | "A US company" is not in the tag. The tag says only that the products are designed and assembled in the USA, and the record has no headquarters. "Open software development kit" for "open SDK" is fine. | A company making Blue UAS aircraft and autopilots that carry on-board AI and come with an open software development kit. |
| skyline-therapeutics | The value turns the tag's aim ("dedicated to the discovery, development and delivery of … therapies") into a fact ("discovers, develops and delivers therapies"). | A gene therapy company focused on discovering, developing and delivering therapies. |

## The flagged points

- **rowbot-systems: "farming" for "production agriculture".** Fine; it is the plain word. The aim stays an aim ("working to make … more efficient").
- **chronospace: "four dimensions" for "4D".** Fine. "In four dimensions over time" is a little redundant, but it is faithful.
- **modalai: "open software development kit".** That part is fine; the line is rejected for "US company" (above).
- **sublime-systems: "lower-carbon".** Rejected (above).
- **able-innovations: "lowers physical strain".** Rejected (above).
- **Thin tags.**
  - qunett, veir and venova-technologies are thin but enough: each says what the company makes or develops, and the rest of the tag is adjectives or figures.
  - For veir, the page body now speaks of superconducting power delivery for AI data centers, and the title is "Superconducting Data Centers". The value, "superconducting power line technology", is still consistent with that, so it is accepted.
  - skyline-therapeutics is thin but would be enough; it is rejected only for turning the aim into a fact.
- **Truncated tags.**
  - terrestrial-bio: in my fetch the name tag is complete (it ends "refrigeration."); only the og and twitter tags are cut off. The value is faithful either way.
  - sublime-systems: the og tag is cut off, and the value uses only complete sentences.
  - evoloh, which was not flagged: its name tag is cut off ("units delivering…"), and the value uses only the complete first sentence.

## Other lines I looked at closely and accepted

- **Product functions.** These are what the product does, not claimed outcomes:
  - glidance: steers around obstacles and describes the surroundings;
  - kairox-systems: can fly, dive, swim and fly back out;
  - almetra: a continuous picture of the shop floor.
- **Product specifications, not superlatives:**
  - general-robotics: "compact, high-torque";
  - optigon: "high-speed";
  - limax-biosciences: "strong, flexible".
- **quera.** "Fault-tolerant quantum computers based on neutral atoms" is the product category the company names, and "building" reads as work in progress. The 2028 date is dropped.
- **code-metal.** "Verified … with proofs of correctness" rests on the tag's second sentence ("verify … with proofs that it is correct").
- **evodenovo.** "First-in-class" is dropped. Blocking mGlyR is the drug's stated mechanism.
- **Effects kept as intent ("meant to"):** koi-biotherapeutics and neurobionics.
- **kernal-biologics.** "Cambridge, Massachusetts" is in the tag ("Cambridge, MA"), and the record's headquarters is null, so nothing conflicts.

## Reuse lines

The proposed widening is right. It changes "no source prose" to "no other source prose".

- **42 meta-description sources.** Change each `startup-site-<id>` reuse line from "Company operating name and public homepage URL only; no source prose." to:
  **"Company operating name, public homepage URL, and a short paraphrased self-description (page meta description) only; no other source prose."**
- **`startup-site-acumino` and `startup-site-sublime-systems`:**
  **"Company operating name, public homepage URL, and a short paraphrased self-description (page og:description tag) only; no other source prose."**
- **Timing.** Widen the 38 accepted lines' sources with this apply. Widen the six rejected lines' sources when their replacements are applied, using the same text; sublime-systems takes the og:description form.

## Evidence locators

`checked_locator` in each verdict line is the proposal's locator, unchanged:
- `page meta description (name="description")` for 42 lines;
- the og:description locator for acumino and sublime-systems.

Each falls within the widened reuse line.
