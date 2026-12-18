# Review notes: batch 40, role identity for SOC major groups 45 to 53

Reviewed on 2026-12-18 by an independent reviewer who did not write the proposals. I reopened the O\*NET 31.0 archive with my own code. I changed no records, `dataset/sources.json`, receipts, scripts, git state or branches, and opened no issues. I wrote only two files: `verdicts.jsonl` and this note.

## Summary

- **334 of 397 lines are accepted.** Each has its exact O\*NET 31.0 row (Shown in My Next Move = Y) and a target occupation with the same code. No variant of the title appears under another code, and the role ID and path are new. 160 of these accepted lines carry a flag in their reason; they are listed below.
- **45 lines are conflicts.**
  - 30 fail the uniqueness claim that the mapping_basis makes. A variant sits under another code: a listed qualifier, a gendered form, an abbreviation, an agent-noun form, or a filler word such as Machine, Line, Hand, Truck, or Technician after a person noun. In 9 of these, the proposer itself had held the variant as multi-code.
  - 15 are placements I judged clearly misleading: a generic title under one narrow occupation, or a title whose usual meaning is another occupation.
- **18 lines are duplicates.** 12 are the target occupation itself under the variant rules; for each, an occupation alias would serve better than a role. The other 6 are same-code near-duplicates of a better line in this batch, and that line is kept.
- **Mechanical checks pass on all 397 lines.** Each row exists, the target code matches, the slug and path are correct, nothing collides, the mapping_basis text matches the template, and the source block is right. Coverage is complete: the 1,118 Y rows for codes 45 to 53 equal 397 proposals plus 721 held, with no overlap.

| Verdict | Count |
|---|---|
| accepted | 334 |
| conflict | 45 |
| duplicate | 18 |
| needs_evidence | 0 |
| rejected | 0 |
| **total** | **397** |

`verdicts.jsonl` has one line per proposal line, in the same order. `checked_locator` is the exact row "Sample of Reported Titles.txt: code | title" that I found. `other_codes_found` lists the other codes where I found a variant or, for misleading placements, the closely related title I cite.

### Not accepted

| Line | record_id | Verdict | Other codes | Why |
|---|---|---|---|---|
| 16 | forest-ranger | conflict | 33-2022.00, 33-9092.00 | Clearly misleading: usually a protection or enforcement ranger (Fire/District Ranger 33-2022.00; Park Ranger 19-1031.03, 33-9092.00, 33-9099.00), not forest labour. |
| 25 | installation-manager | conflict | – | Clearly misleading: a generic title placed only under Solar Energy Installation Managers. Line 27 is kept. |
| 29 | boilermaker-mechanic | duplicate | – | Occupation itself: 'Boilermaker' + 'Mechanic' (adds nothing after a person noun). Better as an alias. |
| 31 | brick-and-block-mason | duplicate | – | Occupation itself: 'Brickmasons and Blockmasons' with spacing and the shared head written once. Better as an alias. |
| 57 | insulation-estimator | conflict | 13-1051.00 | Clearly misleading: an estimator writes cost bids. O\*NET puts the other trade estimators under 13-1051.00 Cost Estimators. |
| 60 | mechanical-insulator | duplicate | – | Occupation itself: 'Insulation Workers, Mechanical' in agent-noun form (Insulator = Insulation Worker). |
| 67 | plasterer-journeyman | conflict | 51-9199.00 | Drop 'Journeyman' (listed qualifier) and you get 'Plasterer', which is also under 51-9199.00. |
| 74 | pv-installer | duplicate | – | Occupation itself: 'Solar Photovoltaic Installers' without the redundant 'Solar'; the proposer held 'Solar PV Installer' as the occupation. |
| 82 | electrician-s-helper | duplicate | – | Occupation itself: 'Helpers--Electricians' in possessive form; the proposer held 'Electrician Helper' as the occupation. |
| 103 | highway-maintainer | duplicate | – | Occupation itself: 'Highway Maintenance Workers' in agent-noun form. |
| 106 | track-maintainer | conflict | 49-9097.00 | 'Rail Track Maintainer' ('Rail' is redundant) is under 49-9097.00. |
| 110 | paver | conflict | 47-2071.00, 47-2061.00, 47-2021.00, 47-2022.00 | Clearly misleading: 'Paver Operator' is under 47-2071.00 (My Next Move = Y); Asphalt, Brick, Block and Stone Paver are under four other codes. |
| 114 | derrick-man | conflict | 47-5071.00, 47-5081.00 | Gendered form of 'Derrick Hand', which is under 47-5071.00 and 47-5081.00; the proposer held Derrick Hand, Derrickhand and Derrickman. |
| 116 | rotary-driller | duplicate | – | Occupation itself: agent-noun form of 'Rotary Drill Operator' (occupation head and existing alias). |
| 124 | roustabout-hand | conflict | 47-5099.00, 53-5011.00, 53-7062.00 | 'Hand' adds nothing; bare 'Roustabout' is under 47-5099.00, 53-5011.00 and 53-7062.00 (the proposer held it). |
| 127 | driller-s-assistant | conflict | 47-5023.00 | 'Drilling Assistant' (stem form) is under 47-5023.00. |
| 130 | tower-technician | conflict | 53-7021.00 | 'Cell Tower Technician', the usual sense, is under 53-7021.00. |
| 136 | critical-systems-technician | conflict | – | Clearly misleading: usually data-centre critical-facility work, not transportation-equipment electronics. |
| 137 | electronic-bench-technician | conflict | 17-3023.00, 17-3024.00, 49-2091.00, 49-2092.00, 49-2094.00, 49-2096.00, 49-2097.00, 49-2098.00, 51-2023.00 | Clearly misleading: a generic bench-electronics title; 'Electronic(s) Technician' is under nine other codes. |
| 146 | auto-body-man | duplicate | – | Near-duplicate of line 147 (Auto = Automotive; 'Body Man' is the older gendered name). Keep 147. |
| 148 | body-man | duplicate | – | Near-duplicate of line 149 (older gendered form). Keep 149. |
| 151 | glass-installer-technician | conflict | 47-2121.00, 51-9199.00 | 'Technician' adds nothing after 'Glass Installer', which is under 47-2121.00 and 51-9199.00 (the proposer held it). |
| 155 | rail-car-repairman | duplicate | – | Occupation itself: gendered form of 'Rail Car Repairers'. |
| 162 | bicycle-technician | conflict | 49-3052.00 | 'Bike Technician' (Bike = Bicycle) is under 49-3052.00. |
| 163 | bike-mechanic | duplicate | – | Near-duplicate of line 160 (Bike = Bicycle). Keep 160. |
| 176 | maintenance-millwright | conflict | 49-9043.00 | 'Industrial Maintenance Millwright' ('Industrial' is redundant) is under 49-9043.00. |
| 183 | service-man | conflict | 49-9091.00, 43-5041.00, 51-9199.00 | Gendered form: 'Service Person' is under 49-9091.00 and 'Service Worker' under 43-5041.00 and 51-9199.00; also generic. |
| 185 | camera-repairman | duplicate | – | Near-duplicate of line 184 (older gendered form). Keep 184. |
| 189 | instrument-repair-technician | conflict | 17-3024.01, 17-3028.00, 49-9012.00, 49-9069.00 | Clearly misleading: without 'Musical' it reads as industrial instrument repair ('Instrument Technician' is under four other codes). |
| 219 | assembly-line-machine-operator | conflict | 53-7063.00, 51-9199.00 | Filler words: 'Assembly Machine Operator' is under 53-7063.00 and 'Assembly Operator' under 51-9199.00. |
| 231 | cnc-licensed-mill-operator | conflict | 51-9161.00 | Drop 'Licensed' (listed qualifier) and you get 'CNC Mill Operator', which is also under 51-9161.00. CNC operators need no licence. |
| 235 | die-cast-die-maker | conflict | 51-4111.00 | Clearly misleading: a die maker builds dies ('Die Maker' is under 51-4111.00 and is an alias of tool-and-die-makers). |
| 236 | journeyman-patternmaker | conflict | 51-6092.00, 51-7032.00, 51-7099.00, 51-9199.00 | Drop 'Journeyman' and you get 'Patternmaker', which is under four other codes. |
| 240 | heat-treat-operator | conflict | 53-7063.00 | Agent-noun form 'Heat Treater' is under 53-7063.00 (the proposer held it). |
| 241 | heat-treat-technician | conflict | 53-7063.00 | Agent-noun form 'Heat Treater' is under 53-7063.00 (the proposer held it). |
| 255 | custom-clothier | conflict | 41-2031.00, 51-6099.00 | Usually a made-to-measure clothing consultant or tailor; bare 'Clothier' is under 41-2031.00 and 51-6099.00. |
| 257 | tufting-operator | conflict | 51-6099.00, 51-9199.00 | 'Tufting Machine Operator' is under 51-6099.00 and 51-9199.00. |
| 265 | wood-pattern-maker | duplicate | – | Occupation itself: 'Patternmakers, Wood' with spacing and the qualifier moved. |
| 272 | fuel-handler | conflict | 47-4041.00, 53-6031.00, 53-6032.00, 53-6099.00 | Clearly misleading: a generic title placed only under Biomass Plant Technicians. |
| 273 | hydroelectric-mechanic | conflict | 49-9041.00 | 'Hydroelectric Machinery Mechanic' is under 49-9041.00. |
| 280 | multiskill-operator | conflict | – | Clearly misleading: a generic title placed only under Chemical Equipment Operators. |
| 281 | preparation-operator | conflict | 51-9023.00, 51-4193.00 | Clearly misleading: a generic title; other prep-operator titles are under 51-9023.00 and 51-4193.00. |
| 285 | kiln-fireman | conflict | 51-3091.00, 51-4051.00 | Gendered form of 'Kiln Firer', which is under 51-3091.00 and 51-4051.00. |
| 293 | packaging-operator | conflict | 53-7011.00 | 'Packaging Line Operator' is under 53-7011.00 (My Next Move = Y); the proposer held it. |
| 295 | automotive-painter | conflict | 51-9123.00 | 'Auto Body Painter (Automotive Body Painter)' is under 51-9123.00. |
| 299 | photo-specialist | conflict | 27-4021.00 | 'Photographic Specialist' (Photo = Photographic) is under 27-4021.00. |
| 304 | freezer-person | conflict | 53-7062.00 | 'Freezer Worker' (Person = Worker) is under 53-7062.00. |
| 311 | retread-technician | duplicate | – | Near-duplicate of line 312 (Retread Technician = Retreader). Keep 312. |
| 319 | heavy-equipment-supervisor | conflict | – | Clearly misleading: a construction or material-moving supervisor title placed only under Recycling Coordinators. |
| 332 | driver-salesman | duplicate | – | Occupation itself: gendered form of 'Driver/Sales Workers'. |
| 339 | student-driver | conflict | – | Clearly misleading: usually means a learner driver. |
| 341 | cab-driver | duplicate | – | Occupation itself: Cab = Taxi (clipped forms); the proposer held 'Taxi Driver' as the occupation. |
| 342 | taxi-cab-driver | duplicate | – | Occupation itself: 'Taxicab Driver' with a space. |
| 344 | railcar-switcher | conflict | 53-4022.00, 51-9199.00 | 'Railcar Switchman' is under 53-4022.00, and bare 'Switcher' under 51-9199.00. |
| 345 | railroad-switchman | conflict | 53-4013.00 | 'Rail Switchman' and 'Railcar Switchman' are under 53-4013.00. |
| 346 | terminal-carman | conflict | 47-5099.00, 53-4013.00, 53-6051.07 | Bare 'Carman' is under three other codes; a carman usually inspects or repairs cars. |
| 351 | able-seaman | conflict | 53-5021.00 | 'Able Bodied Seaman (AB Seaman)', the same rating, is under 53-5021.00. |
| 363 | valet-attendant | conflict | 39-6011.00, 39-9099.00 | Bare 'Valet' is under 39-6011.00 (My Next Move = Y) and 39-9099.00. A weaker conflict, which a maintainer may override. |
| 376 | chipper-operator | conflict | 51-7042.00, 51-9021.00, 51-9022.00 | 'Chipper Machine Operator' and 'Chipper' are under 51-7042.00; 'Chipper' is also under 51-9021.00 and 51-9022.00. |
| 382 | fork-truck-driver | duplicate | – | Near-duplicate of line 383 (fork truck = forklift). Keep 383. |
| 391 | pipeline-operator | conflict | 51-8093.00, 51-8099.00, 53-7071.00 | Clearly misleading: a generic title; other pipeline-operator titles are under 51-8093.00, 51-8099.00 and 53-7071.00. |
| 394 | roll-off-truck-driver | conflict | 53-3032.00 | 'Roll Off Driver' is under 53-3032.00. |
| 397 | truck-loader | conflict | 53-7062.00 | Clearly misleading: usually freight loading ('Truck Loader and Unloader' is under 53-7062.00). |

## Source check

- Archive: `<research-cluster>/onet/31.0/db_31_0_text.zip`. I checked it with `sha256sum` on the cluster and copied it with `scp`. On the cluster I only read; I wrote nothing and submitted no jobs.
- sha256 `6883548adf5fde64cf6f801b35d15519c9225f2732c3cab0e281c652d16b23a9`. This matches on the cluster and locally, and also matches `archive_sha256` in `dataset/evidence/onet-31.0/index.json` and the proposals' `release_or_version`.
- Tables read: `Sample of Reported Titles.txt` (8,189 rows), `Job Titles.txt` (54,269 rows) and `Occupation Data.txt` (1,016 rows). All are tab-separated and were read with `csv.QUOTE_NONE`.
- **Rights.** O\*NET 31.0 is published by USDOL/ETA under CC BY 4.0. `dataset/sources.json` → `onet-31` carries the attribution ("used under CC BY 4.0; reformatted and joined"), and that entry is unchanged at HEAD. The batch reuses only title text and SOC codes, as each line's `reuse_basis` states ("CC BY 4.0 with O\*NET attribution; title text and code only"). That is within the licence, given the attribution.

## Base commit

Every line has `base_commit` e0cbaa4. HEAD moved twice while I worked; it is now 72c819c, 19 commits later. Those that touch occupation records:

- 7bea346 and 72c819c add 136 roles under SOC 29/31 targets and 141 under SOC 33-43 targets. None is under a batch-40 target, and no batch-40 path or folder exists.
- 55fe52a and ec25c00 add O\*NET alternate-title aliases, 45 of them on batch-40 targets. In those 45 records nothing else changed: same code, same name. No new alias equals a batch-40 title under my variant rules. Some aliases are siblings of batch lines, and the verdicts take them into account. For example, "Roof Bolter" (lines 120 and 121), "Rotary Drill Operator" (line 116), "Log Grader" (line 22), and "Brickmason" and "Blockmason" (line 31).
- The other commits cover labs, organisations, technologies, abilities and sources. Of `dataset/sources.json`, the `onet-31` entry is unchanged.

I re-ran my mechanical and alias checks at 72c819c (3,151 records in `records.jsonl`, 896 roles, 179 occupation aliases), and they match what I found at e0cbaa4. No existing role name is near a batch-40 title.

## Method (per line)

My scripts are in `<scratch>/reviewer-40/scripts/`; I did not read the proposer's code.

- `review.py` runs the mechanical checks. It confirms the exact row exists once with Y, display_name equals the locator title, there is one `role_of` relation, and the target exists with a matching `classification` code and `onet_soc`. It also checks the mapping_basis template, the slug and path, collisions (records, `records.jsonl`, this batch and the other role batches), and the source block.
- `norm.py` normalises titles. It handles spelling and compounds, spacing, plurals, abbreviations (Tech, Mech, Op, Maint, Auto, Bike, Photo, Lab, RV, PV, CNC, OTR, HVAC, CDL and others), dropped and/of, and leading qualifiers (Certified, Licensed, Journeyman, Master, Senior, Lead, Chief, Head, Registered and others). It also handles trailing qualifiers (Journeyman, I–IV), possessives and the -man/-person forms. Each title is compared as a whole, without its parenthetical, and as each parenthetical, against every Job Titles and Sample of Reported Titles row.
- `scan2.py` (containment, gendered and synonym modes), `filler.py` (dropping or adding a filler word), `occ_near.py` (near the occupation name), `alias_check.py` (occupation names, the 179 occupation aliases at HEAD and role names), `colist.py`, `ds_near.py`, `q.py` and `codes.py` (targeted lookups). Every hit from these was judged by hand.
- `held_check.py` runs the held spot-check. `verdicts.py` and `notes.py` write the two outputs.

## Hand judgements

- **Variant classes** are the listed ones plus two that batch 30 already used: redundant qualifiers ("Rail" before Track, "Industrial" before Millwright, "Solar" before PV) and agent-noun paraphrases (Heat Treat Operator = Heat Treater; Insulator = Insulation Worker).
- **Filler words.** I also treat a filler word as a variant when it adds nothing to the meaning: Machine, Machinery, Line or Truck before Operator or Driver; Hand or Attendant after a person noun; Technician or Mechanic after a person noun. Where the bare word names a machine, so that "Operator" does carry meaning (Pile Driver, Paper Cutter, Fryer Operator, Twister Operator, Roof Bolter Operator), I flag the line instead.
- **Mechanic, Technician and Operator are not interchangeable**, nor are Worker and Laborer. Where a title differs from a title under another code only by such a swap, I flag it rather than call it a conflict.
- **The occupation itself** means the occupation name, its head before a comma, or an existing occupation alias, under the variant classes above. That gives 12 duplicates.
- **Components.** A title that is one component of a compound occupation name ("Log Scaler" in Log Graders and Scalers), or a synonym of the occupation name, is accepted with a flag. This follows batches 20, 23 and 30. Note that the proposer held exact components such as Log Grader, Floor Sander and Coil Winder as alias candidates, and batch 44 proposes such titles as aliases. A maintainer may want to treat both batches alike.
- **Same-code near-duplicates** in this batch are marked duplicate only when the two differ by a variant class: Bike/Bicycle, a gendered -man form, fork truck/forklift, or an agent-noun form. Synonym pairs such as Elevator Mechanic and Elevator Technician, or Timber Faller and Tree Faller, are both kept and flagged.
- **Meaning.** A line is a conflict when a role link would clearly mislead a job seeker. Generic titles, surprising placements and licence implications are flags. CDL, USCG, FAA and NRC credentials that the occupation does require are noted as facts.

## Accepted lines carrying flags (160)

Each flag is also in the line's `reason`. An applier may hold some of these, as batch 30's applier did.

### Near-occupation (27)

- 1 farm-supervisor: A short form of the occupation name (First-Line Supervisors of Farming, Fishing, and Forestry Workers); a maintainer may prefer an occupation alias.
- 10 farm-equipment-operator: A synonym of the occupation name (Farm = Agricultural); a maintainer may prefer an alias.
- 23 construction-supervisor: A short form of First-Line Supervisors of Construction Trades and Extraction Workers; a maintainer may prefer an alias.
- 27 solar-installation-manager: Differs from the occupation name (Solar Energy Installation Managers) only by dropping 'Energy'. The proposer held the full name as the occupation itself. A maintainer may prefer an alias.
- 46 construction-worker: A synonym of the occupation name (Construction Laborers); the proposer held 'Construction Laborer'. A very common, broad title.
- 48 pile-driver: The occupation name without 'Operator' (here 'pile driver' also names the machine). 'Pile Driver Carpenter' is under 47-2031.00 (Carpenters); in union usage, pile drivers are often carpenter-piledrivers.
- 51 drywall-taper: The occupation name (Tapers) with a qualifier.
- 97 fence-builder: A synonym of Fence Erectors (the proposer held 'Fence Erector'). Lines 97 to 99 are near-synonyms; all kept.
- 98 fence-installer: A synonym of Fence Erectors (the proposer held 'Fence Erector'). Lines 97 to 99 are near-synonyms; all kept.
- 99 fence-laborer: A synonym of Fence Erectors (the proposer held 'Fence Erector'). Lines 97 to 99 are near-synonyms; all kept.
- 120 roof-bolter-operator: The existing alias 'Roof Bolter' plus 'Operator' ('roof bolter' also names the machine). A maintainer may prefer to rely on the alias.
- 121 underground-roof-bolter: The alias 'Roof Bolter' with 'Underground', a synonym of the occupation's own qualifier 'Mining'.
- 133 avionics-electronics-technician: Avionics Technicians with a qualifier.
- 157 motorcycle-technician: A synonym of Motorcycle Mechanics; the proposer held 'Motorcycle Mechanic'.
- 160 bicycle-mechanic: A synonym of Bicycle Repairers. Line 163 (Bike Mechanic) is marked duplicate of this line.
- 165 rv-mechanic: A synonym of Recreational Vehicle Service Technicians.
- 174 appliance-technician: A synonym of Home Appliance Repairers.
- 212 aircraft-assembler: A short form of Aircraft Structure, Surfaces, Rigging, and Systems Assemblers.
- 256 dye-operator: The proposer held 'Dye Machine Operator' as a part of the occupation name; this is that title without 'Machine'.
- 270 power-system-dispatcher: Near the occupation name (Power Distributors and Dispatchers).
- 288 dental-technician: The occupation name without 'Laboratory'. 'Dental Equipment Technician' is under 49-9062.00, and in US usage 'dental tech' is sometimes read as a chairside assistant.
- 308 production-potter: The alias 'Potter' with 'Production', a synonym of the occupation's 'Manufacturing'.
- 325 tower-atc: Air Traffic Controllers with the qualifier 'Tower'.
- 362 parking-lot-attendant: Parking Attendants with 'Lot'.
- 374 aircraft-inspector: A synonym of Aviation Inspectors, and a near-synonym of line 375; both kept.
- 375 aviation-safety-inspector: Near the occupation name (Aviation Inspectors), and a near-synonym of line 374; both kept.
- 396 trash-collector: A synonym of Refuse and Recyclable Material Collectors, and a near-synonym of line 393.

### Component (23)

- 22 log-scaler: One part of the compound occupation name (Log Graders and Scalers). The occupation already has the alias 'Log Grader', and the proposer held 'Log Grader'. A maintainer may prefer an alias.
- 38 floor-finisher: One part of the compound occupation name (Floor Sanders and Finishers), which has the alias 'Floor Sander'. A maintainer may prefer an alias.
- 39 hardwood-floor-sander: A qualifier plus the existing alias 'Floor Sander'; kept as a specialty.
- 42 cement-finisher: Crosses the two parts of Cement Masons and Concrete Finishers, both of which are existing aliases.
- 43 terrazzo-finisher: One part of Terrazzo Workers and Finishers; the alias 'Terrazzo Worker' exists.
- 50 drywall-installer: One part of Drywall and Ceiling Tile Installers, and a near-synonym of line 49.
- 62 maintenance-painter: The occupation head with one of its qualifiers (Painters, Construction and Maintenance).
- 85 plumber-helper: One part of Helpers--Pipelayers, Plumbers, Pipefitters, and Steamfitters. The proposer held 'Plumbing Helper' as its spelling variant.
- 90 construction-inspector: One part of Construction and Building Inspectors.
- 113 weatherization-technician: One part of Weatherization Installers and Technicians. The occupation has the alias 'Weatherization Installer', which the proposer held.
- 152 bus-mechanic: One part of Bus and Truck Mechanics and Diesel Engine Specialists.
- 159 small-engine-mechanic: One part of Outdoor Power Equipment and Other Small Engine Mechanics.
- 184 camera-repair-technician: A part of Camera and Photographic Equipment Repairers. Line 185 (Camera Repairman) is marked duplicate of this line.
- 215 coil-finisher: One part of Coil Winders, Tapers, and Finishers; the alias 'Coil Winder' exists.
- 216 engine-assembler: One part of Engine and Other Machine Assemblers.
- 253 shoe-repairer: One part of Shoe and Leather Workers and Repairers.
- 274 wastewater-operator: One part of Water and Wastewater Treatment Plant and System Operators.
- 303 freezer-operator: A part of Cooling and Freezing Equipment Operators. 'Freezer Worker' is under 53-7062.00; Operator/Worker is not a listed variant pair.
- 340 transit-bus-driver: The head of Bus Drivers, Transit and Intercity, with its first qualifier.
- 361 bridge-tender: One part of Bridge and Lock Tenders, and a near-synonym of line 360.
- 377 crane-operator: One part of Crane and Tower Operators.
- 380 hoist-operator: One part of Hoist and Winch Operators; the alias 'Winch Operator' exists.
- 390 compressor-station-operator: A part of Gas Compressor and Gas Pumping Station Operators.

### Generic (18)

- 4 brand-inspector: Here this is the livestock brand inspector; outside agriculture the phrase can mean brand-standards auditing.
- 5 artificial-insemination-technician: The short form 'AI Technician' reads as artificial-intelligence work to many job seekers; keep the spelled-out display name.
- 6 breeder: A very generic one-word title. 'Plant Breeder' is under 19-1013.00 (Soil and Plant Scientists), so the bare word is not animal-only.
- 58 retrofit-installer: 'Retrofit Installer' is used in many trades; here it means an insulation retrofit.
- 63 bill-poster: A spacing variant of 'Billposter' (same code), which the proposer held as a generic one-word title; the two should be treated alike.
- 68 iron-installer: 'Iron Erector' and 'Iron Setter' are under 47-2221.00 (Structural Iron and Steel Workers), and 'Iron Worker'/'Ironworker' are under both 47-2171.00 and 47-2221.00. 'Iron Installer' itself is only here.
- 186 camera-technician: 'Camera Technician' can mean a film or broadcast camera crew member ('Camera Operator' is under 27-4031.00); here it means camera repair.
- 193 facilities-technician: 'Facilities Technician' is used widely in building maintenance; the general maintenance placement fits.
- 208 mechanic-helper: A generic helper title.
- 209 technician-s-helper: A generic helper title; bare 'Helper' is under many codes. 'Technician's Helper' itself is only here.
- 220 meat-specialist: 'Meat Specialist' can also mean a retail meat-department or sales role.
- 223 meat-processor: 'Meat Processor' is a broad term; O*NET places it with slaughterers and meat packers.
- 244 plater: A generic one-word title (the agent form of 'Plating'); near the occupation name.
- 264 sample-builder: 'Sample Maker' is under this code and also under 51-6031.00, 51-9061.00, 51-9071.00 and 51-9199.00. 'Sample Builder' itself is only here.
- 302 sanitation-technician: 'Sanitation Worker' is under 37-2011.00, 51-9192.00, 53-7061.00 and 53-7081.00; here the title means food-plant sanitation.
- 349 rail-operator: 'Rail Operator' can mean railroad work; in transit-agency postings it usually means a light-rail or subway train operator, which fits.
- 355 launch-operator: 'Launch Operator' can mean other work (for example space launch); here it is a motor-launch operator.
- 360 bridge-operator: 'Bridge Crane Operator' is under 53-7021.00; 'Bridge Operator' itself is only here. A near-synonym of line 361.

### Surprising or partial placement, or a related title under another code (41)

- 18 tree-farmer: 'Tree Farmer' can mean a tree-farm owner or operator (management work), but O*NET files it with forest and conservation workers.
- 28 boiler-mechanic: 'Boiler Technician (Boiler Tech)' is under this code and also under 51-8021.00 (Stationary Engineers and Boiler Operators). Mechanic/Technician is not a listed variant pair, so this is a flag, not a conflict.
- 65 solar-maintenance-technician: 'Solar Technician' is under this code and, as 'Solar Technician (Solar Tech)', under 47-2231.00 (Solar Photovoltaic Installers). Most solar maintenance today is photovoltaic, so the thermal placement may surprise.
- 84 plaster-tender: 'Plaster Machine Tender' is under 47-2061.00 (Construction Laborers). 'Machine' changes the meaning here, so this is a flag.
- 101 asbestos-abatement-worker: 'Asbestos Abatement Technician (Asbestos Abatement Tech)' is under 19-4042.00 (Environmental Science and Protection Technicians); Worker/Technician is not a listed variant pair. A near-synonym of lines 100 and 102.
- 102 asbestos-worker: 'Asbestos Removal Worker' is under 47-2061.00 (Construction Laborers). In older union usage, 'asbestos worker' also meant a mechanical insulator. A near-synonym of lines 100 and 101.
- 105 track-laborer: 'Track Worker' is under this code and also under 51-9199.00 and 53-7062.00; Laborer/Worker is not a listed variant pair.
- 125 roustabout-pusher: A 'pusher' is a crew or rig supervisor, but O*NET files this supervisor title under the worker occupation, not under 47-1011.00.
- 143 alarm-technician: 'Fire Alarm Technician (Fire Alarm Tech)' is under this code and also under 33-2021.00 (Fire Inspectors and Investigators). 'Alarm Technician' itself is only here.
- 153 heavy-equipment-technician: 'Heavy Equipment Mechanic' is under this code and also under 49-9043.00 (Maintenance Workers, Machinery); Mechanic/Technician is not a listed variant pair. Near the alias 'Mobile Heavy Equipment Mechanic'.
- 171 valve-technician: 'Valve Mechanic' is under this code and also under 49-3043.00 (Rail Car Repairers); Mechanic/Technician is not a listed variant pair.
- 177 millwright-foreman: A foreman title filed under the worker occupation rather than under 49-1011.00.
- 178 millwright-instructor: An instructor title filed under the trade; teaching a trade is usually classed with career and technical education teachers.
- 187 biomedical-electronics-technician: 'Biomedical Technician (Biomedical Tech)' is under 17-2031.00 (Bioengineers and Biomedical Engineers) as well as this code. 'Biomedical Electronics Technician' itself is only here.
- 188 biomedical-equipment-technician: 'Biomedical Technician (Biomedical Tech)' is under 17-2031.00 (Bioengineers and Biomedical Engineers) as well as this code. 'Biomedical Equipment Technician' itself is only here.
- 192 watch-estimator: Bare 'Estimator' is under 13-1032.00, 13-1051.00 and 51-9061.00. A watch estimator appraises repairs in a repair shop, which fits this occupation.
- 202 house-hauler: 'House Mover' is under 47-4099.00 (Construction and Related Workers, All Other); hauling houses may surprise under mobile-home installers.
- 213 sheet-metal-assembler-and-riveter: 'Sheet Metal Assembler' is under 47-2211.00 (Sheet Metal Workers). The full aircraft title with 'and Riveter' is only here.
- 214 armature-winder: 'Armature Winder Repairer' is under 49-2092.00 (Electric Motor, Power Tool, and Related Repairers). The manufacturing title itself is only here.
- 217 boat-builder: A boat builder filed as a fiberglass laminator may surprise; 'Wood Boat Builder' is under 47-2031.00 (Carpenters).
- 225 fryer-operator: Bare 'Fryer' is under 35-2011.00 (Cooks, Fast Food) as well as this code; here the fryer is the machine.
- 258 twister-operator: 'Twister' and 'Twister Hand' are under 51-9199.00 (Production Workers, All Other); here the twister is the machine.
- 260 pattern-designer: 'Pattern Designer' can mean a print or surface-pattern designer; 'Clothing Pattern Designer' is under 51-6052.00.
- 263 cabinet-builder: 'Cabinet Maker' (spaced) is under this code and also under 47-2031.00 and 51-7042.00; Builder/Maker is not a listed variant pair. Near the occupation name (Cabinetmakers).
- 277 gas-controller: A gas controller often works in a pipeline gas-control room; here the title sits with gas plant operators.
- 283 paper-cutter: 'Paper Cutter Operator' is under 51-9196.00 (Paper Goods Machine Setters, Operators, and Tenders); here the paper cutter is the machine.
- 284 dry-kiln-operator: 'Dry Kiln Worker' is under 53-7062.00; Operator/Worker is not a listed variant pair. Bare 'Kiln Operator' is multi-code (held).
- 290 prosthetic-technician: 'Orthotic and Prosthetic Technician' is under 29-2091.00 and 51-9081.00. 'Prosthetic Technician' itself is only here.
- 291 optical-lab-technician: 'Optical Technician' is under this code and also under 29-2057.00 and 29-2081.00.
- 297 photo-lab-technician: 'Photographic Technician (Photo Tech)' is under 49-9061.00 (camera repair). 'Photo Lab Technician' itself is only here.
- 306 mold-mechanic: 'Mold Technician' is under this code and also under 51-4072.00 (metal and plastic) and 51-9197.00 (Tire Builders). Mould work is often in plastics, while this target excludes metal and plastic.
- 307 molding-line-operator: 'Molding Machine Operator' is under 51-4072.00, 51-9041.00 and 51-9199.00. 'Molding Line Operator' itself is only here, under the occupation that excludes metal and plastic.
- 310 paper-machine-operator: 'Paper Machine Tender' is under this code and also under 51-9012.00; 'paper machine' often means the papermaking machine.
- 320 solid-waste-division-supervisor: A solid-waste division supervisor may surprise under Recycling Coordinators.
- 352 deckhand-engineer: Bare 'Deckhand' is under this code and also under 45-3031.00 and 45-4029.00; the combined title is only here.
- 356 water-taxi-business-operator: A business-owner title filed under a worker occupation.
- 358 port-engineer: A port engineer is usually a shore-side manager of vessel maintenance rather than a ship's engineer.
- 364 valet-parker: Bare 'Valet' is under 39-6011.00 and 39-9099.00 as well as this code; 'Parker' keeps this title distinct.
- 370 traffic-control-technician: 'Traffic Control Specialist' is under 47-4051.00 and 53-2021.00. 'Traffic Control Technician' itself is only here.
- 383 forklift-driver: 'Forklift Operator' is under 47-2073.00, 47-5041.00 and 53-7051.00; Driver/Operator is not a listed variant pair. Line 382 (Fork Truck Driver) is marked duplicate of this line.
- 395 sanitation-laborer: 'Sanitation Worker' is under this code and also under 37-2011.00, 51-9192.00 and 53-7061.00; Laborer/Worker is not a listed variant pair.

### Licence or certification (11)

- 144 aircraft-maintenance-technician: Technicians who sign off aircraft work hold an FAA mechanic certificate (A&P), and the title implies it. Near the alias 'Aircraft Mechanic'.
- 145 airframe-and-powerplant-mechanic: The title names the FAA Airframe and Powerplant certificate, which not every job in the occupation requires.
- 164 certified-rv-technician: 'Certified' implies an RV technician certification that the occupation does not require. The plain form 'RV Tech (Recreational Vehicle Technician)' is also a My Next Move title under this code. The proposer held it as a variant of this line, though it is the better display form.
- 269 nuclear-reactor-operator: Near the occupation name (Nuclear Power Reactor Operators, without 'Power'). Reactor operators need an NRC operator licence, which the occupation requires. A near-synonym of line 268.
- 323 airline-captain: An airline captain holds an FAA ATP certificate, which the occupation requires. Near the alias 'Airline Pilot'.
- 334 line-haul-driver: Line-haul driving needs a Class A CDL, which the occupation requires.
- 335 over-the-road-driver: Over-the-road driving needs a Class A CDL, which the occupation requires.
- 337 public-school-bus-driver: School bus drivers need a CDL with school-bus and passenger endorsements, which the occupation requires.
- 338 sped-bus-driver: School bus drivers need a CDL with school-bus and passenger endorsements, which the occupation requires.
- 353 boat-captain: A boat captain needs a USCG credential, which the occupation requires.
- 354 first-mate: A first mate needs a USCG credential, which the occupation requires.

### Apprentice under a Helpers code (4)

- 79 carpenter-apprentice: An apprentice title placed under a Helpers code. SOC classes apprentices with their trade, but O*NET lists these titles under helpers consistently.
- 81 electrical-apprentice: An apprentice title placed under a Helpers code. SOC classes apprentices with their trade, but O*NET lists these titles under helpers consistently. The proposer held 'Electrician Apprentice' as a spelling variant of this line.
- 86 plumbing-apprentice: An apprentice title placed under a Helpers code. SOC classes apprentices with their trade, but O*NET lists these titles under helpers consistently.
- 87 roofer-apprentice: An apprentice title placed under a Helpers code. SOC classes apprentices with their trade, but O*NET lists these titles under helpers consistently. The proposer held 'Roofing Apprentice' as a spelling variant of this line.

### Gendered (style) (6)

- 14 lobster-fisherman: A gendered form (style).
- 32 stone-derrickman: A gendered form. Bare 'Derrick Hand' is multi-code (47-5011.00, 47-5071.00, 47-5081.00), but the 'Stone' qualifier keeps this title distinct; a stone derrick operator under Stonemasons may surprise.
- 181 electrical-lineman: A gendered form. Bare 'Lineman' is under this code and five others (47-2111.00, 47-3019.00, 49-2095.00, 51-2099.00, 51-9199.00); the qualifier keeps this title distinct. A near-synonym of line 182.
- 182 power-lineman: A gendered form. Bare 'Lineman' is under this code and five others (47-2111.00, 47-3019.00, 49-2095.00, 51-2099.00, 51-9199.00); the qualifier keeps this title distinct. A near-synonym of line 181.
- 333 route-salesman: A gendered form. 'Route Sales Representative' is under this code and also under 41-4012.00 (Sales Representatives, Wholesale and Manufacturing).
- 393 garbage-man: A gendered form (style), and a near-synonym of line 396.

### Same-code near-synonym kept (30)

- 20 timber-faller: The occupation name (Fallers) with a qualifier. A near-synonym of line 21 (Tree Faller) under the same code; both kept.
- 21 tree-faller: A near-synonym of line 20 (Timber Faller) under the same code; both kept.
- 49 drywall-hanger: A near-synonym of line 50 (Drywall Installer) under the same code; both kept.
- 93 elevator-mechanic: Near the occupation name (Elevator and Escalator Installers and Repairers). Lines 93 to 96 are near-synonyms under the same code; all kept.
- 94 elevator-service-mechanic: Lines 93 to 96 are near-synonyms under the same code; all kept.
- 95 elevator-service-technician: Lines 93 to 96 are near-synonyms under the same code; all kept.
- 96 elevator-technician: Lines 93 to 96 are near-synonyms under the same code; all kept.
- 100 abatement-worker: Lines 100 to 102 are near-synonyms under the same code; all kept.
- 139 substation-electrician: A near-synonym of line 140 under the same code; both kept.
- 140 substation-technician: A near-synonym of line 139 under the same code; both kept.
- 147 automotive-body-technician: Near the occupation name (Automotive Body and Related Repairers), and a near-synonym of line 149; both kept. Lines 146 and 148 (the '-man' forms) are marked duplicate in favour of these two.
- 149 body-technician: A near-synonym of line 147 under the same code; both kept.
- 161 bicycle-service-technician: A near-synonym of line 160 under the same code. Line 162 (Bicycle Technician) is a conflict.
- 172 hvac-mechanic: Near the occupation name (Heating, Air Conditioning, and Refrigeration Mechanics and Installers), and a near-synonym of line 173; both kept.
- 173 hvac-tech: A near-synonym of line 172 under the same code; both kept.
- 195 wind-technician: Near the occupation name (Wind Turbine Service Technicians), and a near-synonym of line 196; both kept.
- 196 wind-turbine-technician: Differs from the occupation name only by dropping 'Service'. A near-synonym of line 195; both kept.
- 246 electronic-prepress-operator: 'Electronic Prepress Systems Operator' is under 43-9031.00 (Desktop Publishers). A near-synonym of line 247.
- 247 prepress-operator: Near the alias 'Prepress Technician', and a near-synonym of line 246.
- 249 laundry-aide: A near-synonym of line 250 under the same code; both kept.
- 250 laundry-attendant: A near-synonym of line 249 under the same code; both kept.
- 268 nuclear-control-operator: A near-synonym of line 269 under the same code; both kept.
- 275 water-treatment-operator: One part of the occupation name. A near-synonym of line 276 (they differ only by 'Plant'); both kept.
- 276 water-treatment-plant-operator: One part of the occupation name. A near-synonym of line 275; both kept.
- 312 tire-retreader: Line 311 (Retread Technician) is marked duplicate of this line.
- 326 airport-operations-agent: Lines 326 to 328 are near-synonyms under the same code; all kept.
- 327 airport-operations-coordinator: Lines 326 to 328 are near-synonyms under the same code; all kept.
- 328 airport-operations-specialist: Lines 326 to 328 are near-synonyms under the same code; all kept.
- 372 cargo-surveyor: A near-synonym of line 373 under the same code; both kept.
- 373 marine-cargo-surveyor: A near-synonym of line 372 under the same code; both kept.

## Held entries: spot-check (24 of 721, `random.seed(2026121840)`)

The proposer gave these reasons for its 721 held titles: 619 multi-code, 40 the same as the occupation or one part of its name, 35 the same as an existing occupation or role, 23 generic one-word, and 4 spelling variants of another batch title. My sample drew indices 44, 68, 163, 168, 190, 201, 206, 241, 253, 301, 306, 340, 370, 374, 381, 400, 454, 518, 566, 607, 639, 664, 687 and 693.

- In every case the row exists with Y, the occupation_id is correct, and the hold is justified.
  - **Twenty-one are multi-code.** Inside Wireman, Field Engineer, Combination Technician, Installation Technician, Diesel Technician, Tractor Mechanic, Ladle Liner, Calibration Specialist, Assembly Line Worker, Saw Operator, Core Machine Operator, Machine Operator, Tool and Die Machinist, Grinder Operator, Cabinetmaker, Blender, CNC Operator, Fleet Manager, Driver, Attendant and Laborer.
  - My code found the same other codes, with small differences. For Field Engineer, the proposer also listed 17-2199.00. For Installation Technician, I also found 49-9099.00. For Driver, the proposer also listed 25-3021.00, and for Attendant, 43-9061.00. For Laborer, I found 49-9096.00 where the proposer listed 13-1075.00. Every title is multi-code either way.
  - **Floor Sander** is one part of the occupation name and is now an alias.
  - **Watch and Clock Repairer** is the occupation itself.
  - **Hoistman** is held as a generic one-word title. It is under 53-7041.00 only, so the hold is cautious, but defensible: it is the gendered form of a hoist worker.
- **Held titles that contradict the proposed lines.** Outside the sample, the held list explains several conflicts and duplicates above:
  - Held as multi-code, against a proposed variant: Derrick Hand, Derrickhand and Derrickman (line 114), Roustabout (124), Glass Installer (151), Heat Treater (240, 241), Carman (346), Switchman (344, 345), Packaging Line Operator (293), Paver Operator (110) and Kiln Operator (284).
  - Held as the occupation itself: Taxi Driver (341, 342), Electrician Helper (82), Rail Car Repairer (155), Highway Maintenance Worker (103) and Solar PV Installer (74).
  - Held as a spelling variant of a kept line: "RV Tech (Recreational Vehicle Technician)", held as a variant of line 164 (Certified RV Technician), which it is better than.

## Other observations (no effect on verdicts)

- Every line's `evidence_summary` says that "the title, its short form and its spelled-out form appear under no other O\*NET-SOC code". That is literally true for all 397 lines; it fails only once qualifiers, gendered forms and filler words are counted, as the brief's variant rule requires.
- Some `ambiguity` notes are wrong. For example, line 263 says "Cabinet Builder" shares no word with its occupation, but it shares the stem with Cabinetmakers.
- The proposer's "same as the occupation" test is uneven. It held Log Grader, Weatherization Installer and Dye Machine Operator but proposed Log Scaler, Weatherization Technician and Dye Operator. It held Billposter as generic but proposed Bill Poster.

## Limits

- The meaning judgements (the 15 misleading placements and the flags) are a reviewer's reading of common US usage, not O\*NET data. O\*NET placed every one of these titles where the proposal says. Line 363 (valet-attendant) and line 339 (student-driver) are the weakest calls.
- The abbreviation and synonym lists are hand-built. A variant outside them could still exist under another code.
- I did not open any occupation's tasks or job zone for this batch, beyond the titles.
