# Verification ledger — run 2026-12-24T0927-a80fc8

Revision `5a05c3d665d801c4425ad8a1013a714389e9325d`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18810.

Checks: 2 — pass 0, fail 2, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F31 | 0 | 2 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F31.overview-card-picker | QA Table Factory > Overview > Edit layout > Add cards | installed cards listed at the size + places them at (Merged per day Large, Open PRs Full) → listed as Merged per day Small, Open PRs Small (glyph small too); + placed merged-per-day-2:large, open-prs-2:full; 2/2 attempts | fail |  | `evidence/F31.overview-card-picker/d1-after-add.png` |
| F31.overview-time-series-card | QA Avg Factory (avg & max sparkline cards) > Overview, pinned automation 2.3.0 | line through reported days with gaps for empty days → no line drawn (only end dot); path d 'M0.00 NaN L14.29 NaN ...'; console 'Error: <path> attribute d: Expected number' x4; SSE points for empty days omit value | fail |  | `evidence/F31.overview-ratio-card/d2-avg-on-2.3.0.png` |
