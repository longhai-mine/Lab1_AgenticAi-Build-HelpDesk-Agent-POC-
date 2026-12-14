# Pros.lol build knowledge pack

## Purpose and freshness

This folder is a compact reference for Helpdesk question 2: “What should I build in this match?” It records examples and aggregate patterns shown by Pros.lol for professional players' solo-queue games. It is a dated snapshot, not a live feed, patch-verified recommendation, or Riot Games source.

Snapshot captured **2026-12-14 20:05:07 Asia/Saigon (UTC+08:00)**. Pros.lol pages were live and showed “latest” game/build wording, but the rendered page did not expose a patch identifier, collection window, or denominator for item/rune percentages. Those fields are therefore `null` in `snapshot.json`; do not infer them.

## Files

- `snapshot.json`: machine-readable sample for Ahri mid and Fiora top. Includes visible aggregate rune/item percentages and a few individual game observations.
- `analysis.md`: interpretation guidance, observed patterns, and limits.

## How an LLM should use this data

1. Ask for the player's champion and role if missing.
2. Ask for the enemy champions or at least lane matchup and enemy composition. Ask for relevant game state when this is an in-progress game (current minute, gold, completed items, ahead/behind, and immediate threats). Ask the player's rank/experience if the recommendation should account for execution difficulty.
3. Use a matching champion/role record only as evidence of common pro solo-queue choices. Treat aggregate item frequency as “often shown on this page,” never as causal proof, a win-rate effect, or an automatic best build.
4. Separate the **typical core** (items with high page frequency) from **situational options** (items visible in individual games but not necessarily frequent). Explain the condition that would make a situational option relevant only when supported by game context or well-established game mechanics; mark that reasoning separately from the Pros.lol observation.
5. Adapt for matchup, enemy damage/control/healing, player's role, and current game state. If key matchup data is absent, state the uncertainty or ask a follow-up instead of inventing a counter-build.
6. Link the champion's `source_url` when describing observations and mention the snapshot date. If no champion/role match exists, say this pack has no observation and consult a current source.

Never imply a guaranteed win or an exact build uniquely follows from pro data. Pro players' solo-queue patterns are not proof of the best build for every rank, player, patch, matchup, or game state.

## JSON schema and field meaning

Top level keys:

- `metadata`: source, capture timestamp/timezone, and fields that were unavailable at capture.
- `champions`: per champion and role observations.
- `aggregate_patterns`: page-level item/rune labels and visible frequencies.
- `game_examples`: individual rendered game records.

Each champion record uses:

- `champion`, `role`, `source_url`: identity and source page.
- `role_share_percent`: role share shown on that champion page; it is not pick rate over all players.
- `aggregate_patterns`: visible page-summary labels/frequencies. Values are numeric percentages (e.g. `78.0` means 78%), not fractions. A `null` value means not visible or not verified.
- `game_examples`: a handful of game rows as rendered, not a representative sample. `items_as_displayed` preserves the visible list only; `purchase_order_verified` is false because the captured text did not establish timestamps/order.
- `patch`, `collection_window`, `sample_size`: `null` unless a source page explicitly exposes the value.

## Refresh procedure

Revisit the champion index and relevant champion/role pages. Record a fresh timezone-aware timestamp. Copy only fields visibly supported by the page; keep unknown values `null`. Do not merge observations across patches or recast old data as current. Update both this README and the snapshot when schema/semantics change, and review source links.
