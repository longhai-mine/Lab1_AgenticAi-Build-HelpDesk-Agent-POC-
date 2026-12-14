# Match-specific build guidance from Pros.lol

## Source and capture

Pros.lol describes its champion pages as items, runes, and skill orders from professional players' latest games, and says a user can filter by role or league and open a game for its full build. The champion index says it lists champions the pros play in solo queue and supports role filtering. Captured 2026-12-14 20:05:07 Asia/Saigon (UTC+08:00). The page text did not identify a patch, data window, or the sample denominator for displayed frequencies.

Sources: [champion index](https://pros.lol/champions/), [Ahri builds](https://pros.lol/champion/ahri/probuilds/), [Fiora builds](https://pros.lol/champion/fiora/probuilds/).

## What was visible in this snapshot

| Champion / role | Page observations | How to read it |
|---|---|---|
| Ahri / mid | Page role share: mid 96%, top 3%. Electrocute was the prominent rune label; visible rune-tree frequencies included 8200 at 66% and 8400 at 20%. Item summary showed Malignance 78%, Ionian Boots of Lucidity 56%, Lich Bane 54%, Zhonya's Hourglass 30%, Sorcerer's Shoes 28%, Rabadon's Deathcap 28%. | The first three listed items are common page-level signals, but the aggregate does not show which sequence is optimal for a specific matchup. The two boot choices suggest builds vary. Rune tree IDs are preserved as shown because detailed names did not render in the captured text. |
| Fiora / top | Page role share: top 98%, bottom 2%. Visible keystone labels included Hail of Blades 24% and Press the Attack 20%. Item summary showed Ravenous Hydra 98%, Trinity Force 57%, Plated Steelcaps 47%, Death's Dance 45%, Endless Hunger 20%, Mercury's Treads 20%. | Ravenous Hydra is a strong common-item signal in this snapshot; defensive boots/items vary. Different keystones on the same page mean do not assume one rune setup applies to every lane/game. |

These are page-level summaries observed at capture time, not patch-filtered statistics with a known denominator. Full values are in `snapshot.json`.

## Applying observations to an actual match

For a draft recommendation, first confirm champion and role, then ask for enemy lane matchup and the relevant enemy composition (damage types, crowd control, healing/sustain, and threats). For an in-progress recommendation, also ask current game time, gold, completed components/items, whether the player is ahead or behind, and the next objective/team-fight need. Rank or comfort level can affect whether a mechanically demanding choice is appropriate.

Use Pros.lol aggregate frequencies to identify a **typical starting point** for the exact champion and role. Then use individual game examples as evidence that alternatives exist, not as proof those alternatives counter the user's opponents. State a short typical core and explain any deviation in terms of the supplied matchup/state. Clearly label (a) page observation, (b) contextual reasoning, and (c) unknowns. If context is missing, ask rather than fabricate an exact six-item build.

## Limits

- The observed population is pro players' solo-queue games, not all ranked players and not necessarily pro-stage games.
- Pros.lol's captured text did not expose patch, capture window, match denominator, or item-specific sample counts. Do not infer these from its “latest” wording or page percentages.
- Page percentages lack enough context here to calculate confidence intervals or compare causal outcomes.
- Item lists visible under a game were not accompanied by purchase timestamps in the captured text. `items_as_displayed` is not claimed to be purchase order.
- A high-frequency item is not automatically correct into every opponent composition. These observations do not guarantee performance or replace current patch/game-state validation.
- This dataset covers only two champion/role examples and cannot support other champions. Query a current source or ask for context when there is no matching record.
- Pros.lol states it is not endorsed by Riot Games; Riot and associated properties remain Riot trademarks.
