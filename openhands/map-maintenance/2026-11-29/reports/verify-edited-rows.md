# Verification ledger — run 2026-11-29T0926-278da8

Revision `557841cf71179d7690fcb9a6774d657e59f0f9d2`, local mode, Agent Server 1.64.1, base http://127.0.0.1:18800.

Checks: 5 — pass 5, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 2.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F08 | 4 | 0 | 0 | 0 | 0 | 0 |
| F22 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F08.files-auto-refresh | conversation reload, desktop drawer + /panel 390px (UI/URL) |  →  | pass | Verify reload-replay bullet: qa-f08-throttle conversation, 15 echo tool calls (finished, not stuck). Desktop reload: 5 execute_bash_command rows, 4 'find ' listings (two runs: 4 and 4; two leading ~0.1s apart then two trailing ~1.1s/2.1s later) - matches '4'. 390px /panel reload: 1 find listing (twice) - within '1 or 2'. Minor: history replay had 15 terminal ObservationEvents, not 'about 19'. Sub-feature throttle sentence consistent (leading+trailing per mounted view). | `evidence/F08.files-auto-refresh/verify-reload-replay-desktop.png` `evidence/F08.files-auto-refresh/verify-reload-replay-panel.png` |
| F08.files-download | /conversations/<id>/panel at 390 and 320 px (URL) |  →  | pass | Verify: #19115 known failure reproduces as written. 390px, tree shown, qa-notes.md: files-tab-content scrollWidth/clientWidth 168/166; open-in-new-window bbox x 365.9 w 26 => right edge 391.9 (text says 'about 390 px'), insideViewport false. 320px: pane 96 px wide (scrollWidth 168); download x 335.9-361.9 and open 365.9-391.9, both entirely off screen. Hiding tree: download x 252, open x 282, both inside. | `evidence/F08.files-download/verify-390-overflow.png` `evidence/F08.files-download/verify-320-offscreen.png` |
| F08.files-open-tabs | conversation drawer, Files (UI) |  →  | pass | Verify: title of qa-page.html item = qa-page.html; with qa-notes.md(selected), qa-page.html, README.md open, closing qa-notes.md selects file-quick-row-item-qa-page.html; after reload strip text 'qa-page.html\nREADME.md\nFile discovery' (same files, qa-page.html selected); other conversation (qa-f08-throttle): quick-row item count 0, strip text 'File discovery'. | `evidence/F08.files-open-tabs/verify-after-reload.png` `evidence/F08.files-open-tabs/verify-other-conversation-empty.png` |
| F08.tabs-pin | drawer overflow menu (UI) |  →  | pass | Verify pass: pin row label Unpin tab from bar -> after click Pin tab to bar, aria-pressed false; usage tab count 0, Planner active; after reload+toggle count 0; restore label Unpin tab from bar, open-files -> usage count 1. | `evidence/F08.tabs-pin/verify-unpinned-after-reload.png` |
| F22.template-card | /automations/templates (URL) |  →  | pass | Verify trigger badges: 29 cards; -cron count 26, -event count 13; 10 cards carry both (github-pr-reviewer, custom-automation, linear-triage-assistant, linear-issue-to-github-pr, gitlab-issue-to-mr, linear-issue-to-gitlab-mr, linear-issue-to-bitbucket-pr, gitlab-mr-reviewer, incident-retrospective-drafter, gitlab-prd-refiner); event-only (no Cron): qa-changes, jira-data-center-issue-to-bitbucket-data-center-pr, bitbucket-data-center-pr-reviewer; custom-automation-event tooltip 'Event driven'. | `evidence/F22.template-card/verify-trigger-badges.png` |
