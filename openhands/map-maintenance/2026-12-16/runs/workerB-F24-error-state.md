# Verification ledger — run 2026-12-16T0918-e82a67

Revision `899db5ffb2125a7e663ed731e271c4c8aacfeb81`, local mode, Agent Server 1.71.1, base http://127.0.0.1:18850.

Checks: 1 — pass 1, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F24 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F24.error-state | /automations/git-sync with automation_git_sync_state held (renamed) in the run-private DB | health 200, status 500; Failed to load automations + Retry, no pill; Retry re-requests 500; restored -> page → as expected; hold qa_hold_f24_aec44d7a restored, columns/fks/indexes/count(0) match | pass | recovered /tmp/claude-0/ohv/2026-12-16T0918-e82a67/evidence/F24.error-state/recovered.png; fixture run, stopped after | `evidence/F24.error-state/failed.png` |
