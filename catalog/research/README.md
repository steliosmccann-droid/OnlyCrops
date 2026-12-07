# Only Crops — Historical FarmVille additions (2009–2020)

## Purpose

Research index of missing items from the original FarmVille; this **does not** add playable objects or change Market, grid, saves, sprite engine, or gameplay. Batch 11 additionally records separate client-code promotions; earlier research files remain historical snapshots.

## Research staging totals: 239 entries (Batch 01: 43 + Batch 02: 15 + Batch 03: 18 + Batch 04: 15 + Batch 05: 15 + Batch 06: 11 + Batch 07: 21 + Batch 08: 9 + Batch 09: 10 + Batch 10: 50 + Batch 11: 32)

Batch 02 covers verified named items across 2012, 2013, 2014, 2015 and 2018, including the location/event exclusive Treasure Tides entries. It remains an incomplete historical collection, not a claim that all 2009–2020 objects were found.

Data: [Batch 02 JSON](farmville-2009-2020-missing-batch-02.json).

## Batch 11 — 32 new research entries and 29 runtime promotions

Data: [Batch 11 JSON](farmville-2009-2020-missing-batch-11.json). {"buildings":3,"trees":7,"crops":6,"animals":11,"decorations":5}. Separately, 25 existing archived crops and four existing research trees (lemon, lime, peach, plum) were promoted to GitHub main client code with documented economy and timers. Standalone module tests passed; browser deployment and server/database not verified. New historical entries are not yet playable. Existing crop references not counted twice. Prior batch status fields describe their original staging state.

## Batch 10 — 50 trees, crops, animals and decorations

Data: [Batch 10 JSON](farmville-2009-2020-missing-batch-10.json). New research entries: 14 trees, 4 crops, 24 animals, 8 decorations. Existing crop archive references: 17, not counted as new. Historical harvest hours are explicit; quest rewards are not item prices. No live Market changes. Alias and runtime ID review is required before activation.

## Batch 09 — 10 castle and palace references

Data: [Batch 09 JSON](farmville-2009-2020-missing-batch-09.json). Seven castles, two palace buildings and one castle-themed decoration. Jade Coins and Gold Items are separate original currencies. Royal Palace plot size is not treated as a verified microtile footprint. Functional and constructible castles/palaces need separate mechanics research. Unknown fields remain null; no live Market, grid or currency changes.

## Batch 08 — 9 mansion, manor and related residential references

Data: [Batch 08 JSON](farmville-2009-2020-missing-batch-08.json). Five already referenced game IDs are kept separate (Manor, Black Manor, Pink Manor, Villa, Estate). Black Manor footprint and XP conflict across historical sources. Mansion price and level verified; no guessed dimensions. Mini Villa is a distinct decoration. Functional stationary buildings are excluded for separate research. No live Market, grid or currency changes.

## Batch 07 — 21 cottage references

Data: [Batch 07 JSON](farmville-2009-2020-missing-batch-07.json). Black Cottage is an existing reference, not counted. Cottage Deluxe has conflicting historical footprints, Adobe Cottage has a documented later price, and a same-name Lighthouse Cove Cottage offer is not counted twice. Functional crafting and constructible event cottages are excluded for separate research. Category-only entries have unverified fields. No live Market, grid or currency changes.

## Batch 06 — 11 farmhouse and residential home references

Data: [Batch 06 JSON](farmville-2009-2020-missing-batch-06.json). Four named farmhouse variants and seven related homes; classic Farm House is an existing reference, not counted. Cottages, mansions and manor houses are kept separate. Three homes are name-only references; other fields remain null where evidence is missing. Historical prices and footprints are not live game values. No live Market, grid or currency changes.

## Batch 05 — 15 storage shed variants for art production

Data: [Batch 05 JSON](farmville-2009-2020-missing-batch-05.json). Nine variants have documented full storage capacities, one has initial capacity only and five are name-only references. The existing Tool Shed is separate and not counted. Cowprint Shed has conflicting historical Farm Cash prices (24/28), so neither is chosen. Deluxe Tool Shed appears only once. Garden Shed (flower storage) and Garden Tool Shed (crafting) are separate building types, not part of this batch. No live Market, grid or currency changes.

## Batch 04 — 15 storage barn variants for art production

Data: [Batch 04 JSON](farmville-2009-2020-missing-batch-04.json). Includes classic color variants and themed barns, historical prices/capacities/footprints where documented, proposed sprite filenames, and a separate existing Red Barn reference. German Barn is name-only pending corroboration. Historical grid dimensions are separate from the unapproved OnlyCrops grid mapping. No live Market, save, server or currency changes. Not an exhaustive 2009–2020 list.

## Batch 03 — 18 quest-documented historical entries

- 2017: 2 items; 2019: 6 items; 2020: 10 items
- Categories: crops, trees, animals, and two provisionally classified event decorations
- Documentation: [Batch 03 JSON](farmville-2009-2020-missing-batch-03.json)
- **documentedYear is not the first release year**; the purchase costs, grid and harvest payout remain unknown
- Quest-completion XP and Coins must not be copied into item price or harvest fields
- 2016 and 2018 item-by-item evidence still needs targeted research

Historical quest sources:
- https://farmvilletask.com/farmville-quest/sand-fest/
- https://farmville-novinky2012.blogspot.com/
- https://farmvilletask.com/farmville-quest/farmville-fondue-for-two-2019-quests/
- https://farmvilletask.com/farmville-quest/farmville-wine-tasting-quests/
- https://farmvilletask.com/farmville-quest/farmville-international-family-day-quest/
- https://farmvilletask.com/farmville-quest/happy-independence-day-2020/
- https://farmvilletask.com/farmville-quest/bastille-day-2020/

## Batch 01 — 43 historically named entries

- 19 crops/seeds not present in the game's four live seeds
- 15 trees absent from the existing object definitions
- 2 animal variants: Brown Cow and Black Sheep
- 7 functional/crafting buildings, mainly from 2010–2011

Data: [Batch 01 JSON](farmville-2009-2020-missing-batch-01.json). Existing IDs in the game are not overwritten.

## Batch 02 sources

- https://farmville.fandom.com/wiki/Money_Tree_II
- https://farmville.fandom.com/wiki/Twilight_Crape_Tree
- https://farmville.fandom.com/wiki/Royal_Poinciana_Tree
- https://farmville.fandom.com/wiki/Balloons_Event
- https://farmville.fandom.com/wiki/Mericorn
- https://farmville.fandom.com/wiki/Piggyback_Pig
- https://farmville.fandom.com/wiki/Candy_Factory
- https://farmville.fandom.com/wiki/Neon_Lemons
- https://farmville.fandom.com/wiki/Treasure_Tides
- https://farmville.fandom.com/wiki/Saw_Mill

## Evidence

- Classic animals: https://onthefarm.fandom.com/wiki/Animals
- Classic seeds and categories: https://farmville.fandom.com/wiki/Market
- Tree reference: https://onthefarm.fandom.com/wiki/Trees
- Buildings: https://farmville.fandom.com/wiki/Pigpen , https://farmville.fandom.com/wiki/Orchard , https://farmville.fandom.com/wiki/Beehive , https://farmville.fandom.com/wiki/Bakery , https://farmville.fandom.com/wiki/Winery , https://farmville.fandom.com/wiki/Duck_Pond , https://farmville.fandom.com/wiki/Craftshop

## Admission rules

1. Historical name + source is enough for **research catalog** listing.
2. Do **not** add to live Market until precise unique ID mapping, grid footprint, currency, price, harvest mechanics and sprite are reviewed.
3. Preserve the approved seven top-level categories and existing save identifiers.
4. Do not invent unknown dimensions, prices, year or harvest returns. A null field means **unverified**.
5. Later batches must include 2012–2020 event/location-specific content, marked by the year and original farm/edition. Do not claim exhaustive 2009–2020 coverage yet.
6. Keep seasonal decorations, farm expansions, consumables and farmer clothing distinct from placeable objects; map them to an approved category or a non-placeable auxiliary catalog only after review.

## Outstanding inventory issues

- Current legacy `wagon-small` still needs item identity verification vs. the already present `lil-red-wagon`.
- Approved but **not yet applied** from chat: `plot` belongs to Plot/Field; `holiday-tree` belongs to Decorations/Seasonal; `pink-outhouse` belongs to Decorations/Outdoor with a creator-approved 2×2 footprint.
