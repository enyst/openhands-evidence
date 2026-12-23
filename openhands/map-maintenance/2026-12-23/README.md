# verify-openhands map maintenance, 2026-12-23 (delta pass)

AI-generated on Engel Nyst's behalf by the daily feature-map maintenance automation.

- Range: OpenHands/OpenHands main@c83a461affe84c22852783265fc6dfb25c32b9da .. main@c49f1584b0b1f7a5f322ae3533e4d4a2e1ac6dc8 (PRs #20983, #20980, #20981, #20982, #20979, #20966: dependency bumps of vite, posthog-js, @tanstack/react-virtual, eslint plugins, prettier, @types/react, and one e2e test locator).
- Affected: F06 (react-virtual consumers: chat message list and scroll anchoring), F01.telemetry-consent / F16 / F03.feedback (posthog-js), F02 (vite build smoke); F06 known issue OpenHands/software-agent-sdk#4661 (closed for inactivity since BASE); F05 new Enterprise bug #21011 (filed outside the pass).
- Stack: branch cloud/friendly-heisenberg-ymdjgl at b215af0d (includes main@c49f158) plus the map edits, local mode, Agent Server 1.73.1 (also 1.71.1 and 1.72.0 for the timestamp fix proof), automation 2.2.0, Canvas 1.58.0, deepseek-flash.
- Ledgers: two worker runs (F06; F01/F16/F03/F02) and four independent re-verification runs; each rendered `control-openhands evidence report` is under `reports/`.
- Worker totals: F06 59 checks (46 pass, 5 fail, 5 blocked, 2 not-run, 1 xfail); shell/telemetry 77 checks (59 pass, 8 fail, 8 blocked, 2 not-run). Every fail is an existing known failure or a map-text deviation corrected in this pass.
- Screenshots: `<feature id>-<what>.png`; `-fail-<issue>` marks a reproduced known bug.
