# Verification ledger — run 2026-12-24T0928-5197a4

Revision `10d51819a0a9d488d19f770ec469f65f9e99528b`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18820.

Checks: 1 — pass 0, fail 1, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F31 | 0 | 1 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F31.overview-card-picker | 10d5181 build: QA Table Factory > Edit layout > Add cards | installed cards listed at their default size → Merged per day listed Large (correct, + places large); Open PRs listed Small, + places full (already wrong before #21018) | fail |  | `evidence/F31.overview-card-picker/wt10d5181-after-add.png` |
