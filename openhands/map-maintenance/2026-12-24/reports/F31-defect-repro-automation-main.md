# Verification ledger — run 2026-12-24T0932-f16f06

Revision `5a05c3d665d801c4425ad8a1013a714389e9325d`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18810.

Checks: 1 — pass 0, fail 1, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F31 | 0 | 1 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F31.overview-ratio-card | QA Ratio Factory > Overview (automation main) | solid line 60%->40% with gaps for empty days, dotted open bucket → only dotted open segment; solid path d 'M0.00 NaN L14.29 NaN ... L71.43 0.00 L85.71 10.67'; console Error <path> attribute d: Expected number; SSE omits value on empty buckets; 2/2 (live + reload) | fail |  | `evidence/F31.overview-ratio-card/sparkline-nan-reload.png` |
