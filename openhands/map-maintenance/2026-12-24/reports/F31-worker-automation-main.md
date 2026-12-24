# Verification ledger — run 2026-12-24T0918-7c6a79

Revision `5a05c3d665d801c4425ad8a1013a714389e9325d`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18840.

Checks: 3 — pass 2, fail 1, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F31 | 2 | 1 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F31.overview-ratio-card | QA Ratio Factory, Cache hit rate per day (sparkline, days without data), automation main | line drawn through Dec 22 60% -> Dec 23 40%, gap for empty days, open bucket dotted → only the dotted open segment draws; solid path d='M0.00 NaN L14.29 NaN ... L71.43 0.00 L85.71 10.67' (invalid), console.error 'Error: <path> attribute d: Expected number' on every render; the reads event stream omits 'value' for empty buckets and Canvas maps undefined to NaN | fail | new defect; reproduces on every reload; not reachable on pinned automation 2.3.0 (no ratio cards) | `evidence/F31.overview-ratio-card/sparkline-nan.png` |
| F31.overview-card-bucket | automation main: ratio card without group_by, Options > Chart Sparkline > Save | Bucket shows Day; PATCH chart+group_by 200 (service refuses sparkline without group_by) → Bucket auto->day; PATCH {chart:sparkline,group_by:day} 200; reload keeps sparkline; direct PATCH {group_by:none,chart:sparkline} is 422 view_not_supported | pass |  | `evidence/F31.overview-card-bucket/ratio-sparkline-main.png` |
| F31.overview-ratio-card | QA Ratio Factory Overview (automation main 80bf2261, --automation-ref main) | ratio card shows window ratio as percent, never summed buckets → cache_hits/cache_lookups 3/5, 2/5, 1/2 over 3 days: scalar card 50%, n = 3 · last 7 days; daily sparkline card headline 50% (window_value 0.5), aria 'Dec 22 · 60%; Dec 23 · 40%; Dec 24 · 50%, in progress'; same after reload and at phone (scrollWidth 390) | pass |  | `evidence/F31.overview-ratio-card/live.png` |
