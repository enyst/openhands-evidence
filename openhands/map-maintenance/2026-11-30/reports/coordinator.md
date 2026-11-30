# Verification ledger — run 2026-11-30T0858-d7e8ac

Revision `02f5e035cdcb08eb4df5bdc430a3553dfd07a720`, local mode, Agent Server 1.65.0, base http://127.0.0.1:18800.

Checks: 5 — pass 4, fail 0, blocked 0, not-run 0, xfail 1, xpass 0. Families: 3.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F25 | 1 | 0 | 0 | 0 | 1 | 0 |
| F26 | 2 | 0 | 0 | 0 | 0 | 0 |
| F31 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F25.selector-dropdown | known bug: escape-closed | Local →  | xfail | known bug reproduced at its marked assertion | `evidence/known-bugs/F25.selector-dropdown-escape-closed-1796029324122-2.json` |
| F25.manage-backends | Backend selector > Manage backends | Local row shows v<server_info version>, v1.65.0 on default launch → Local v1.65.0 http://127.0.0.1:18800 Connected LOCAL | pass |  | `evidence/F25.manage-backends/v1650.png` |
| F26.cli-info | node bin/agent-canvas.mjs --info | versions read from config/defaults.json; pin meets minimum → agent-server 1.65.0, automation 1.37.0, minimum >= 1.63.1: match, pin-meets-minimum | pass |  |  |
| F26.cli-version | node bin/agent-canvas.mjs --version / -v | one line equal to package.json version, exit 0 → 1.47.0 = package.json 1.47.0, exit=0 | pass |  |  |
| F31.capabilities | api GET /api/automation/v1/capabilities | features include factories on automation 1.37.0 → features list includes factories (and outcomes) | pass |  |  |
