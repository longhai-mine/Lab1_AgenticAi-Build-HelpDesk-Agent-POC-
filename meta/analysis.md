# Meta analysis — patch 16.24

## Executive summary

At capture time, Lolalytics' Global Ranked Solo/Duo Emerald+ role filters placed multiple champions in S/S+ tiers across all five positions. Examples include Fiora and Camille top, Taliyah and Jarvan IV jungle, Ekko and Ahri mid, Zeri and Jinx bot, and Thresh and Rell support. The displayed win rates are generally above the bracket average, which was about 51.57–51.58% during capture. These are descriptive observations, not proof that a champion causes wins or will perform the same for an individual player.

Thresh support was highly contested (12.98% pick, 11.01% ban), as was Yone mid (7.16% pick, 13.19% ban). Both figures can affect practical availability. Karthus bot illustrates why role and pick context matter: a 54.39% displayed win rate came with a 0.63% pick rate and a 27.48% lane rate. It is a noteworthy low-popularity result, not a broad recommendation. The tier-list tables did not show verifiable champion/role game counts, so this report does not claim that any particular row has a small sample.

## Method and filters

Captured 2026-12-14 at 19:01 ICT (12:01 UTC) from Lolalytics, patch **16.24**, **Global**, **Ranked Solo/Duo**, **Emerald+**. Figures below are copied from each role-filtered tier list, in the order **tier / lane rate / win rate / pick rate / ban rate**. Rates are percentages. Rows are selected notable entries from the visible role-filtered lists, not a complete ranking of every champion.

Lolalytics says its champion win rate uses individual player tiers rather than assigning games by an averaged game tier. It also notes that average win rates differ between rank brackets. The main tier-list page displayed a 51.58% Emerald+ average and 10,273,289 champion observations; role views showed a slightly varying live average (51.57–51.58%). That bracket-level observation count must not be read as a champion-level sample size.

## Role snapshots

### Top

Source: [Lolalytics top lane filter](https://lolalytics.com/lol/tierlist/?lane=top), Global Ranked Solo/Duo Emerald+, patch 16.24.

| Champion | Tier | Lane rate | Win rate | Pick rate | Ban rate | Note |
|---|---:|---:|---:|---:|---:|---|
| Fiora | S+ | 96.66% | 52.59% | 4.59% | 6.46% | High role concentration among these examples. |
| Camille | S | 75.32% | 51.88% | 4.82% | 1.83% | Solid presence in the selected top filter. |
| Zaahen | S | 71.38% | 52.90% | 3.84% | 1.50% | Listed among top-filter champions. |

### Jungle

Source: [Lolalytics jungle filter](https://lolalytics.com/lol/tierlist/?lane=jungle), Global Ranked Solo/Duo Emerald+, patch 16.24.

| Champion | Tier | Lane rate | Win rate | Pick rate | Ban rate | Note |
|---|---:|---:|---:|---:|---:|---|
| Taliyah | S+ | 46.21% | 52.08% | 2.69% | 1.96% | Listed near the top of the jungle-filtered view. |
| Zyra | S+ | 41.59% | 53.30% | 2.02% | 5.44% | Strong displayed rate; lane rate indicates meaningful off-role distribution. |
| Jarvan IV | S | 94.49% | 51.82% | 8.21% | 2.14% | High pick rate among these jungle examples. |

### Mid

Source: [Lolalytics mid lane filter](https://lolalytics.com/lol/tierlist/?lane=middle), Global Ranked Solo/Duo Emerald+, patch 16.24.

| Champion | Tier | Lane rate | Win rate | Pick rate | Ban rate | Note |
|---|---:|---:|---:|---:|---:|---|
| Vladimir | S+ | 70.71% | 53.07% | 4.24% | 6.55% | S+ entry with moderate pick rate. |
| Ekko | S+ | 52.56% | 53.44% | 5.23% | 4.74% | High displayed win rate among these examples. |
| Ahri | S | 95.82% | 52.76% | 10.56% | 4.13% | Most picked of these examples. |
| Yone | S | 49.38% | 51.71% | 7.16% | 13.19% | High ban rate; availability may be limited. |

### Bot (bottom lane)

Source: [Lolalytics bot lane filter](https://lolalytics.com/lol/tierlist/?lane=bottom), Global Ranked Solo/Duo Emerald+, patch 16.24.

| Champion | Tier | Lane rate | Win rate | Pick rate | Ban rate | Note |
|---|---:|---:|---:|---:|---:|---|
| Zeri | S | 97.59% | 52.64% | 5.56% | 1.51% | High role concentration among these examples. |
| Jinx | S- | 99.67% | 52.63% | 9.92% | 3.00% | Popular, with a high displayed lane rate. |
| Karthus | S | 27.48% | 54.39% | 0.63% | 0.99% | High win rate but very low pick and lane rates; interpret cautiously. |

### Support

Source: [Lolalytics support filter](https://lolalytics.com/lol/tierlist/?lane=support), Global Ranked Solo/Duo Emerald+, patch 16.24.

| Champion | Tier | Lane rate | Win rate | Pick rate | Ban rate | Note |
|---|---:|---:|---:|---:|---:|---|
| Thresh | S+ | 99.71% | 52.61% | 12.98% | 11.01% | High pick and ban rates; likely to be contested. |
| Rell | S+ | 99.43% | 53.10% | 3.89% | 1.37% | High role concentration among these examples. |
| Sona | S | 99.37% | 52.83% | 3.43% | 0.32% | High role concentration and low ban rate in this snapshot. |

## Guidance for the agent

- First confirm the requested role, patch, rank, region, and queue. If they differ from this snapshot, say the data does not match instead of silently applying it.
- Present a few relevant options with their rates, tier, and capture filter. Link to the corresponding role filter so the user can inspect the live page.
- Compare rates within the same filter. Mention that the Emerald+ average is not exactly 50% under Lolalytics' method.
- Treat tier as Lolalytics' composite, not as a guarantee or an official ranking. Factor in pick rate, ban rate, and lane rate; flag unusual combinations such as Karthus bot.
- The report has no per-champion game counts. Do not claim statistical certainty, a margin of error, or small-sample cause without a separate verifiable source.

## Limitations and source context

The role tables on Lolalytics display tier, lane rate, win rate (and win-rate delta), pick rate, and ban rate, but not games for each champion in the list. The count of champions analysed is bracket-wide. As a result, `sample_size` is `null` in the machine-readable snapshot. A detailed champion build page can expose a game count, but that is a separate view and may refresh at a different moment; it was not substituted into these role-tier-list observations.

All figures are time-sensitive aggregates from one website and can move during a patch. The rows are illustrative notable entries rather than an exhaustive role ranking. Player skill, matchups, team composition, and champion familiarity are not controlled in this comparison. Lolalytics' methodology and tier label do not establish causation. Lolalytics states that it is not endorsed by Riot Games.
