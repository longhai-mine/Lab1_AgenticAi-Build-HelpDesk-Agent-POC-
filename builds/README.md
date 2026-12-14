# Pros.lol build knowledge pack

Collection ran from **2026-12-14T19:33:03+07:00** through **2026-12-14T19:54:42+07:00** using the [Pros.lol champion index](https://pros.lol/champions/), which listed **173 champions**. Coverage status: **partial**. Read `coverage.json` first, then look up champion and role in `snapshot.json`.

## Lookup and fields

- Find the canonical champion and requested role in `coverage.json`. Use `snapshot.json` only when that pair is `collected`; `no_data`, `not_accessible`, and `not_checked` mean there is no usable observation.
- `champion`, `source_slug`, `role`, and `source_url` identify the exact champion-role and its direct filtered page. `mid` and `bot` map to Pros.lol filters `middle` and `bottom`.
- `captured_at` is the role-page observation time. Metadata gives collection start and finish. Times use Asia/Ho_Chi_Minh (UTC+07).
- `filter_context` contains role and league filters; null league means no league filter. `role_share_percent` is page role share, not global pick rate.
- `aggregate_patterns` contains visible page-frequency labels. Percentages have unknown denominators and are descriptive only. Rune-tree IDs remain as displayed.
- `game_examples` contains up to five distinct rows displayed for that role. `items_as_displayed` preserves render order; `purchase_order_verified` is false because purchase timestamps were not exposed. `game_date_displayed` is partial; `game_timestamp` stays null without a precise time.
- All visible rows are included when fewer than five are available. The manifest records `examples_available` and `examples_collected`.
- Keep unverified `patch`, `collection_window`, and `sample_size` null. Individual game patch labels are included when shown.

## Agent use

Confirm champion and role, then ask for matchup, enemy composition, rank, and champion comfort. For an ongoing match, ask game time, gold, completed items, lead or deficit, and next objective or fight. Use aggregate frequencies only to describe what appears often on that exact page. Separate source observations from gameplay reasoning; do not substitute another champion-role or promise a win.

## Freshness and limits

Pros.lol describes the population as professional players' latest solo-queue games. It does not expose a synchronized dataset-wide patch, collection window, or aggregate denominator. Pages can update during collection. This snapshot is incomplete: the Katarina page and checked bottom/jungle filters returned an empty live data wrapper, while top/mid/support remain unchecked. The older cached page was excluded. This is not Riot Games data; refresh when the source changes.
