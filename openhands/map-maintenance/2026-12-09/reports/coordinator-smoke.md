# Verification ledger — run 2026-12-09T0858-536a56

Revision `930e9feec643ab95868c8ebc5ac8abd2c5bf0f75`, local mode, Agent Server 1.67.0, base http://127.0.0.1:18800.

Checks: 7 — pass 5, fail 0, blocked 1, not-run 1, xfail 0, xpass 0. Families: 7.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F08 | 1 | 0 | 0 | 0 | 0 | 0 |
| F19 | 1 | 0 | 0 | 0 | 0 | 0 |
| F21 | 1 | 0 | 0 | 0 | 0 | 0 |
| F23 | 0 | 0 | 0 | 1 | 0 | 0 |
| F24 | 1 | 0 | 0 | 0 | 0 | 0 |
| F28 | 1 | 0 | 0 | 0 | 0 | 0 |
| F29 | 0 | 0 | 1 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F29.narration-order | Home composer with ACP profile | ACP session → not driven | blocked | prerequisite: approved Codex (ACP) login; none in this session; no F29 path changed in range |  |
| F23.open-detail | /automations/<id> | automation detail opens → not driven | not-run | tier-3 smoke skipped: needs an automation fixture; no F23 path changed in BASE..TARGET |  |
| F08.panel-toggle | conversation header toggle | toggle opens drawer, label Hide panel, aria-pressed true, Files visible → Hide panel / true; Files tab with workspace path and tree | pass | tier-3 smoke | `evidence/F08.panel-toggle/drawer-open-files.png` |
| F19.page | direct URL /plugins | Plugins page lists catalog with Install buttons, no app errors → Plugins page with 9 catalog cards, filters All/Installed/Available/Local; errors --app-only 0 | pass | tier-3 smoke | `evidence/F19.catalog/smoke.png` |
| F21.sidebar-entry | direct URL /automations | Automate dashboard renders → Dashboard with stats tiles, empty state, recommended automations; 0 app errors | pass | tier-3 smoke (direct URL, not the sidebar click) | `evidence/F21.list/smoke.png` |
| F24.open | direct URL /automations/git-sync | Git Sync page with status and configuration → Sync Status Disabled/Not encrypted, Configuration form; 0 app errors | pass | tier-3 smoke | `evidence/F24.status/smoke.png` |
| F28.open-blank | direct URL /automations/setup | blank New Automation form → New Automation with Schedule/Event trigger, Daily preset, prompt box, Save draft / Create Automation; 0 app errors | pass | tier-3 smoke | `evidence/F28.blank-form/smoke.png` |
