# Verification ledger — run 2026-12-24T0944-53f167

Revision `5a05c3d665d801c4425ad8a1013a714389e9325d`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18830.

Checks: 2 — pass 1, fail 1, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F31 | 1 | 1 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F31.overview-ratio-card | Ratio daily sparkline with empty days (#ISSUE_RATIO_NAN, not yet filed) | Solid line drawn for the days with data → Reproduced: path d 'M0.00 NaN L14.29 NaN … L71.43 0.00 L85.71 10.67' (second path 'M85.71 10.67 L100.00 5.33' dotted open bucket only drawn); browser errors x2 'Error: <path> attribute d: Expected number, "M0.00 NaN L14.29 NaN L…".' | fail |  | `evidence/F31.overview-ratio-card/sparkline-nan.png` |
| F31.overview-ratio-card | QA Ratio Factory Overview on launch --new --automation-ref main (desktop + phone) | preflight valid, install 201; — No data yet; after 3/5, 2/5, 1/2: both 50% n = 3 · last 7 days live, after reload and at phone; aria-label ends 'Dec 22 · 60%; Dec 23 · 40%; Dec 24 · 50%, in progress, as of HH:MM'; Chart Sparkline → Bucket Day, PATCH {chart:sparkline,group_by:day} 200; direct PATCH group_by none + sparkline 422 view_not_supported → All matched; full label 'Cache hit rate per day: Dec 17 · —; …; Dec 21 · —; Dec 22 · 60%; Dec 23 · 40%; Dec 24 · 50%, in progress, as of 09:45'; 422 view_not_supported 'A sparkline chart needs group_by to have buckets to draw'. NOTE: recipe selector role=button[name="Options for Cache hit rate"] is a strict-mode violation (also matches 'Options for Cache hit rate per day'); [exact] works | pass |  | `evidence/F31.overview-ratio-card/no-data.png` `evidence/F31.overview-ratio-card/live.png` `evidence/F31.overview-ratio-card/phone.png` `evidence/F31.overview-ratio-card/sparkline-saved-2.png` |
