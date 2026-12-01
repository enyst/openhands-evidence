# Verification ledger — run 2026-12-01T0922-f3906b

Revision `ca145f42eb9b85afca0e9eea5ddb796e4c9ce306`, local mode, Agent Server 1.65.0, base http://127.0.0.1:18810.

Checks: 3 — pass 3, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F22 | 3 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F22.setup-prerequisites | BASE ca145f4 (ext 0.44.0) direct URL /automations/new/github-pr-reviewer (desktop) | Setup form opens; Continue enabled → No Before you start step; form 'GitHub code review' with setup-continue-button enabled=true (same for issue-to-pr, issue-triage, delivery-watchdog, stale-ci-pr-closer) | pass |  | `evidence/F22.setup-prerequisites/base-pr-reviewer.png` |
| F22.setup-prerequisites | BASE direct URL after reload (phone 390x844) | Continue enabled → enabled=true | pass |  | `evidence/F22.setup-prerequisites/base-pr-reviewer-phone.png` |
| F22.setup-prerequisites | BASE /automations/templates click github-issue-triage card (x2, second after reload) | Card opens setup form directly → URL /automations/new/github-issue-triage, dialog 'GitHub issue triage', no responder dialog, Continue enabled | pass | second: base-triage-card-2.png | `evidence/F22.setup-prerequisites/base-triage-card-1.png` |
