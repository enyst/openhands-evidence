# Verification ledger — run 2026-12-04T0944-899451

Revision `2c4f474509b1d9c7ce89f3420dcd33bbf3269396`, local mode, Agent Server 1.66.0, base http://127.0.0.1:18820.

Checks: 6 — pass 3, fail 0, blocked 2, not-run 0, xfail 0, xpass 1. Families: 3.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F03 | 2 | 0 | 0 | 0 | 0 | 0 |
| F06 | 1 | 0 | 1 | 0 | 0 | 1 |
| F26 | 0 | 0 | 1 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F06.tool-visualizers | known bug: planner-batch-100 | 200 → 200 | xpass | known bug no longer reproduces: review the map note | `evidence/known-bugs/F06.tool-visualizers-planner-batch-100-1796377574469-2.json` |
| F06.session-sandbox-origin | Home composer submit with --observe on Local (dummy qa-zeta profile) | Cloud start task with sandbox_from_warm_pool true/false shows Allocating warm sandbox/Starting new sandbox (Warm sandbox allocation/New sandbox startup) → Cloud part blocked: needs an OpenHands Cloud backend whose start-tasks report sandbox_from_warm_pool. Local: no start-tasks request (total 0); observed Starting, Connecting to agent, Thinking, Initialized session; expanded group Initialized session, Agent connection at desktop and phone (inside viewport). Source session-activity.tsx + translation.json match the Cloud labels | blocked | phone: /tmp/claude-0/ohv/2026-12-04T0944-899451/evidence/F06.session-sandbox-origin/local-phone.png | `evidence/F06.session-sandbox-origin/local-desktop.png` |
| F26.runtime-services | source check of pinned SDK 1.66.0 acp_agent.py | pinned Agent Server SDK 1.66.0; ACP adapter start_new_session, _shutdown_runtime SIGTERM then SIGKILL of group → config/defaults.json versions.agentServer 1.66.0; doctor agent-server 1.66.0; openhands_sdk-1.66.0 acp_agent.py has start_new_session=True, _shutdown_runtime SIGTERM/wait/SIGKILL via killpg. Live check blocked: no authorized ACP provider | blocked |  | `evidence/F26.runtime-services/pinned-versions.png` |
| F03.pinned-reorder-drag | / pinned grid, desktop 1440x1000 | after scroll into view, drag Beta handle by -522,0 reorders to Beta,Pong; settings Beta id first; survives reload → unscrolled handle y=984-1032 insideViewport false and the same drag leaves Pong,Beta; after browser scroll handle y=735, Pong card x 486-864; drag -> QA_F03 Beta,QA_F03 Pong, home_pinned_automations Beta id first, kept after reload; Pong drag restored | pass |  | `evidence/F03.pinned-reorder-drag/beta-first-after-reload.png` |
| F03.recommended-rail-dismiss | / rail X: mouse, keyboard from first card, empty /automations, phone | first card cve-remediation-factory; focus reveals X, Shift+Tab focuses it, Enter removes rail; rail has 16 cards → first card testid cve-remediation-factory (16 cards listed); focus -> opacity 0.969 then 1 (0.15s fade); Shift+Tab activeElement 'Hide Recommended automations'; Enter -> rail count 0; mouse path, settings switch false, empty dashboard keeps rail without X, phone X insideViewport true and dismisses; restored via switch | pass | also x-hover.png, phone-x-hover.png, empty-dashboard-dismissed.png | `evidence/F03.recommended-rail-dismiss/keyboard-x-focused.png` |
| F06.tool-visualizers | /conversations/<parent> with 100 API-created children (proposed normal recipe) | planner lookup GET /api/conversations?ids=<planner> answers 200; no validation toast; planner socket opens → assert recent.0.status=200 held; ids requests split 99 + 1 (both 200); toasts []; websocket /sockets/session/<planner> opened; typescript-client 1.66.0 getConversations batchSize 99. bug run on current known-bug block: 2x --attempts 2 = 4/4 xpass | pass |  | `evidence/F06.tool-visualizers/planner-batch-100-5.png` |
