# Verification ledger — run 2026-12-04T0944-13d050

Revision `2c4f474509b1d9c7ce89f3420dcd33bbf3269396`, local mode, Agent Server 1.66.0, base http://127.0.0.1:18800.

Checks: 1 — pass 0, fail 1, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F03 | 0 | 1 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F03.pinned-automations-grid | / (Home) Pinned automations grid; pin via running-automation-menu > running-automation-pin | A pinned enabled automation keeps its card in Pinned automations regardless of how many newer automations exist; server pin list home_pinned_automations keeps the id → 1 automation pinned: pinned-automation-card count 1 (desktop+phone). After creating 20 newer enabled automations via API (21 total, target at index 20 newest-first): pinned card count 0 and pinned-automations-dashboard count 0 on desktop and phone, while GET /api/settings home_pinned_automations still lists the id and /automations still lists QA_PIN Target. Deleting the 20 restores count 1. Reproduced twice. | fail | PRODUCT DEFECT: use-home-automations.ts slices enabledAutomations to MAX_HOME_AUTOMATION_CHIPS=20 before pinned-automations-dashboard.tsx resolves pinnedIds against it. Before: /tmp/claude-0/ohv/2026-12-04T0944-13d050/evidence/F03.pinned-automations-grid/pin-visible-1-automation-desktop.png /tmp/claude-0/ohv/2026-12-04T0944-13d050/evidence/F03.pinned-automations-grid/pin-visible-1-automation-phone.png; after: /tmp/claude-0/ohv/2026-12-04T0944-13d050/evidence/F03.pinned-automations-grid/pin-missing-21-automations-desktop.png /tmp/claude-0/ohv/2026-12-04T0944-13d050/evidence/F03.pinned-automations-grid/pin-missing-21-automations-phone.png; settings: /tmp/claude-0/ohv/2026-12-04T0944-13d050/evidence/F03.pinned-automations-grid/settings-pin-list-after-20-newer.png; list page: /tmp/claude-0/ohv/2026-12-04T0944-13d050/evidence/F03.pinned-automations-grid/automations-list-still-lists-target.png; restored: /tmp/claude-0/ohv/2026-12-04T0944-13d050/evidence/F03.pinned-automations-grid/pin-restored-after-delete-desktop.png | `evidence/F03.pinned-automations-grid/pin-missing-21-automations-desktop.png` |
