# Verification ledger — run 2026-11-30T0907-cce108

Revision `02f5e035cdcb08eb4df5bdc430a3553dfd07a720`, local mode, Agent Server 1.64.1, base http://127.0.0.1:18850.

Checks: 1 — pass 0, fail 1, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F14 | 0 | 1 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F14.agent-request | BASELINE Agent Server 1.64.1: profile QA_restricted (QA_SECRET1 only) active; request_secret QA_SECRET2 > Add secret | granted secret usable in the running conversation → card reports saved, agent says available, but 'test -n "$QA_SECRET2" && echo present \|\| echo absent' -> absent; launched secret_refs stays [QA_SECRET1] (SDK issue #7192 reproduced on old pin) | fail | baseline for 1.65.0 comparison; fixed on 1.65.0 run 2026-11-30T0901-d78c2c | `evidence/F14.agent-request/baseline-1.64.1-restricted.png` |
