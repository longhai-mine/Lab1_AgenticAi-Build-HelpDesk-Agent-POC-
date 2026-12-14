# LoL meta snapshot

This folder is a dated statistical snapshot for the Rift Support helpdesk agent. It helps the agent describe observed champion performance by role and patch; it is not a guaranteed-win recommendation or official Riot Games data.

## Snapshot context

- Updated: 2026-12-14 19:01 ICT (12:01 UTC).
- Source: Lolalytics tier list, captured on patch **16.24**.
- Filters: **Global**, **Ranked Solo/Duo**, **Emerald+**. Each role-specific source link is included in `snapshot.json` and beside the corresponding table in `analysis.md`.
- Lolalytics displayed an average Emerald+ win rate of 51.58% on the main/top/mid/bot views and 51.57% on the support view while the pages were read. The site updates live, so the small difference is recorded as an observed range rather than treated as an exact invariant. The main view displayed 10,273,289 champion observations; the support view displayed 10,242,317. These are bracket-level counts, not per-champion sample sizes.

## Fields and metrics

`snapshot.json` contains `metadata` describing the capture and `champions`, a set of notable champion/role rows observed in the role-filtered lists.

- `role`: lane filter (`top`, `jungle`, `middle`, `bottom`, or `support`). `bottom` is the bot/ADC lane.
- `tier`: Lolalytics tier label as displayed.
- `win_rate_percent`: champion win rate as a percentage, using Lolalytics' individual-player-tier method. It is not normalized to 50%; the selected bracket's average can differ from 50%.
- `pick_rate_percent` and `ban_rate_percent`: displayed pick and ban rates, as percentages.
- `lane_rate_percent`: the displayed lane percentage, retained as published; use it to judge how consistently the champion is played in the selected role.
- `sample_size`: per-champion/per-role games count, when the source view provides a verifiable count. The tier-list tables used for this pack do not expose that count, so it is `null`; do not infer it from bracket-wide totals or rates.
- `source_url`: direct lane-filtered Lolalytics URL for that row's role.

## How to use and cite

Use this snapshot only when the user asks about the matching patch and filters. State patch, role, rank bracket, region, and queue with any comparison. Compare champions within the same role and filter. Attribute each numeric claim to its `source_url` (or the corresponding link in `analysis.md`) and identify the capture date. Explain that win rates reflect Lolalytics' method and can be above or below the bracket average; never present them as causal proof, a promise of success, or Riot advice. Do not infer per-champion sample size.

## Limits and refresh

These are descriptive aggregate statistics from one provider at one time. Champion strength varies by player skill, matchup, team composition, patch, rank, queue, and region. A high win rate can coincide with very low pick rate or a high ban rate; role rate and popularity matter when interpreting a figure. The tier grade is Lolalytics' composite and not a Riot rating. Riot does not endorse Lolalytics, and this project is not affiliated with Riot Games.

Refresh this pack after a patch or when the agent needs a different rank, region, or queue: revisit the live main page and all five role filters, record the actual filters and access time, copy only metrics visible in the source, retain `null` for unverified per-role game counts, update every source link and both documents, and check that the JSON parses. Do not reuse this snapshot as current after its patch/filter has changed.
