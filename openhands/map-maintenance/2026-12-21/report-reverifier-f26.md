# Verification ledger — run 2026-12-21T0917-10789e

Revision `1c1d84fd99d6b84a45ebad15c2d7c48a44201b72`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18800.

Checks: 1 — pass 0, fail 1, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F26 | 0 | 1 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F26.automation-startup-failure | fresh run (automation 2.1.0, alembic 052) -> OH_AUTOMATION_VERSION=1.40.0 in launcher-env.json -> timeout 400 control-openhands restart --timeout 300 | launcher refuses: DB written by newer automation, names both versions and how to recover → Known failure #20947 reproduced 3/3 as described (xfail-equivalent): '[automation] Using PyPI (1.40.0)', 'Failed to apply database migrations: Can't locate revision identified by '052'', '[automation] Exited with code 3', '✗ The automation backend exited during startup (code 3).', stack torn down, restart exit 3. In the ~6 s window /automations showed 'Automations Unavailable' and /api/automation/v1/health answered 502 (attempt 3). | fail | Known failure #20947 (expected failure, reproduced); launcher-env.json restored | `evidence/F26.automation-startup-failure/automations-unavailable-attempt3.png` `evidence/F26.automation-startup-failure/restart-attempt1.json` |
