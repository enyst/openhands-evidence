# Verification ledger — run 2026-12-01T0920-e72420

Revision `526a458c820c3fad46385246204d0a94e69ed02f`, local mode, Agent Server 1.65.0, base http://127.0.0.1:18820.

Checks: 5 — pass 0, fail 5, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F22 | 0 | 5 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F22.setup-prerequisites | direct URL /automations/new/github-pr-reviewer (desktop, local backend) | GitHub worker template reads GITHUB_PERSONAL_ACCESS_TOKEN; Before you start step lets user Continue → Before you start lists GitHub; setup-continue-button enabled=false (also for github-issue-to-pr, github-issue-triage, github-delivery-watchdog, github-stale-ci-pr-closer) | fail | Reproduced twice (second after reload: target-pr-reviewer-2.png). Suspected #20182 extensions 0.45.0 requires.integrations.github | `evidence/F22.setup-prerequisites/target-pr-reviewer.png` |
| F22.setup-prerequisites | direct URL after reload (desktop) | Continue enabled → enabled=false | fail |  | `evidence/F22.setup-prerequisites/target-pr-reviewer-2.png` |
| F22.setup-prerequisites | direct URL (phone 390x844) | Continue enabled → enabled=false | fail |  | `evidence/F22.setup-prerequisites/target-pr-reviewer-phone.png` |
| F22.setup-prerequisites | direct URL with GITHUB_PERSONAL_ACCESS_TOKEN secret saved (dummy, via api PUT) | Continue enabled once the PAT secret exists → enabled=false; secret does not satisfy the prerequisite | fail |  | `evidence/F22.setup-prerequisites/target-pr-reviewer-with-pat-secret.png` |
| F22.setup-prerequisites | /automations/templates click recommended-automation-card-github-issue-triage (x2, second after reload) | Card opens the worker setup form directly (scheduled poller, not a responder) → Dialog 'Choose how your responder should run' appears; Continue with local setup -> /automations/new/github-issue-triage with Continue disabled | fail | second: target-triage-card-2.png; after local: target-triage-after-local.png | `evidence/F22.setup-prerequisites/target-triage-card-1.png` |
