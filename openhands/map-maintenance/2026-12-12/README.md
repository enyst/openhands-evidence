# verify-openhands map maintenance, 2026-12-12 (delta pass)

AI-generated evidence (an agent helping Engel Nyst) for the daily feature-map pass on
OpenHands/OpenHands, BASE main@b3627e0 → TARGET main@4efdeed. Agent Server 1.68.0,
automation 1.39.3, Chromium, Paper theme, desktop 1440x1000 and phone 390x844.

Each family that changed in the map was driven on a fresh `control-openhands launch --new`
stack, then re-driven by an independent agent on another stack ("independent re-run" rows).

| Report | Run | Scope |
|---|---|---|
| `reports/report-2026-12-12T0858-5a32fd.md` | shard A + its re-run | F21 Events, F22 template cards, F23 delete |
| `reports/report-2026-12-12T0859-2ade0e.md` | shard B | F03 Feedback, F05 + menu, F16 analytics, F27 self-hosted GitLab, F07 chips |
| `reports/report-2026-12-12T0907-b8216b.md` | re-run of shard B | same rows, plus the F07 defect reproduction |
| `reports/report-2026-12-12T0911-2dbfc7.md` | 7ff6819 (before #19742) | F07 chips before the regression |
| `reports/report-2026-12-12T0859-f708e0.md` | shard C | F26 launcher, F06.reconnect (sdk#5635), F04.card (sdk#4080), F22 plugin preset (#16611) |
| `reports/report-2026-12-12T0900-eb1c59.md` | shard D | issues #20621, #20618 |
| `reports/report-2026-12-12T0910-93a904.md` | re-run of shards C and D | same rows |

Screenshots are named `<feature ID>-<what>.png`. `F26.cli-stale-defaults-*.txt` are the
launcher outputs with the temporary directory shown as `<T>`. `F22.setup-plugin-create-run.json`
is the failed run record. Fail rows are the Known failures the map records (#20641, #20618,
software-agent-sdk#7107/#7479); blocked rows name their prerequisite.
