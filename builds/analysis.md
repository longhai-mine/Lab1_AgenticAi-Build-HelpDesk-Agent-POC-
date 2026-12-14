# Pros.lol build coverage and analysis

## Method

Collected from [Pros.lol Champions](https://pros.lol/champions/) between 2026-12-14T19:33:03+07:00 and 2026-12-14T19:54:42+07:00. The index listed 173 champions. Each index page was checked; for each page with visible role shares, positive-share roles were opened through their direct role filters. No league filter was applied. Up to five distinct rendered game rows were retained for each collected role page; all rows were kept when fewer than five appeared. Item order as rendered is not verified purchase chronology.

## Coverage

Status: **partial**. Champion pages: 173/173 checked; 172 with build data; 0 confirmed no-data pages; 1 with data inaccessible; 0 unchecked. Role pages: 295 collected, 0 no data, 2 inaccessible, 3 unchecked. Snapshot contains 1285 rendered game rows. 69 collected role pages displayed fewer than five rows; all visible rows were included. The per-champion evidence is in `coverage.json`.

The Katarina index page returned HTTP 200, but its current live data wrapper was empty. Direct bottom and jungle filter requests also returned empty wrappers. Top, mid, and support were not checked because no current role-share summary rendered. The web-readable page was cached three months earlier and was excluded from the snapshot. This is the remaining coverage gap.

| Role | Collected | No data | Inaccessible | Not checked |
|---|---:|---:|---:|---:|
| top | 81 | 0 | 0 | 1 |
| jungle | 66 | 0 | 1 | 0 |
| mid | 58 | 0 | 0 | 1 |
| bot | 38 | 0 | 1 | 0 |
| support | 52 | 0 | 0 | 1 |

## Visible aggregate item labels by role

Counts indicate the number of collected role-page summaries where an item appeared; they are page-presence counts, not pooled player usage rates.

| Role | Pages | Items most often displayed |
|---|---:|---|
| top | 81 | Plated Steelcaps (43/81 summaries), Mercury's Treads (27/81 summaries), Boots of Swiftness (21/81 summaries), Death's Dance (15/81 summaries) |
| jungle | 66 | Mercury's Treads (32/66 summaries), Plated Steelcaps (28/66 summaries), Death's Dance (21/66 summaries), Sorcerer's Shoes (17/66 summaries) |
| mid | 58 | Sorcerer's Shoes (27/58 summaries), Ionian Boots of Lucidity (25/58 summaries), Shadowflame (19/58 summaries), Zhonya's Hourglass (18/58 summaries) |
| bot | 38 | Infinity Edge (19/38 summaries), Berserker's Greaves (16/38 summaries), Lord Dominik's Regards (15/38 summaries), Yun Tal Wildarrows (9/38 summaries) |
| support | 52 | Celestial Opposition (35/52 summaries), Ionian Boots of Lucidity (28/52 summaries), Locket of the Iron Solari (25/52 summaries), Knight's Vow (22/52 summaries) |

## Agent use and limits

Use exact champion-role records and cite each `source_url` and `captured_at`. Page frequencies describe the source page, not optimality or win effects. Game examples show rendered choices, not purchase order or matchup counters. Ask for match context before situational guidance. Pros.lol describes pro solo-queue games; dataset-wide patch, window, denominator, and sample size were not exposed. These data are descriptive and are not Riot advice.
