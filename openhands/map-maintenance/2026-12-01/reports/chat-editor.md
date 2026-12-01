# Verification ledger — run 2026-12-01T0900-ee3e28

Revision `9aa6c2c3643b27ba617797cef9a51527dcef4330`, local mode, Agent Server 1.65.0, base http://127.0.0.1:18810.

Checks: 6 — pass 3, fail 0, blocked 3, not-run 0, xfail 0, xpass 0. Families: 4.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F06 | 2 | 0 | 1 | 0 | 0 | 0 |
| F08 | 0 | 0 | 1 | 0 | 0 | 0 |
| F26 | 1 | 0 | 0 | 0 | 0 | 0 |
| F27 | 0 | 0 | 1 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F06.markdown-file-preview | Conversation > agent-created qa_notes.md preview card > hover > Copy (desktop and phone) | hover-revealed copy button copies the full raw Markdown; label flips to copied state (#18659/#18664) → not driven: no model key | blocked | Prerequisite: DEEPSEEK_API_KEY (empty in this environment); the card needs a real file_editor create event from the agent. |  |
| F08.vscode-link | Conversation > drawer > VSCode button (embedded editor), loopback 127.0.0.1:18810 and $OH_VERIFY_LAN_URL | embedded VS Code opens and its WebSocket connects (no 1006) (#19945/#19950) → drawer-vscode-link count 0 (hidden as designed); /api/vscode/status {running:false, enabled:true}; launcher log: VSCode server binary not found | blocked | Prerequisite: an agent-server with the VS Code (openvscode/code-server) binary so /api/vscode/url is non-null; route attempted: launch (editor port 19811 reserved, nothing listening). Proxy side checked separately under F26.lan-http-origin. | `evidence/F08.vscode-link/drawer-no-editor.png` |
| F27.usage-by-model | Conversation > drawer > Usage, two usage IDs on one model, one zero-cost with tokens (#20179) | missing-price note shows under the priced total → not driven | blocked | Prerequisite: a conversation whose usage_to_metrics has a priced and an unpriced usage ID with the same model_name (e.g. agent on a priced model plus a condenser on the same model name served by a provider that reports no cost) and a model key; no such producer here. Recorded as Known issue #20179 in F27 Gotchas. |  |
| F06.markdown-rendering | Conversation > user message with 8,000-row GFM table (dummy profile), desktop | a long table renders in time that grows in proportion to its rows → 8k rows: last row attached 3.2 s / 2.6 s after reload, longest task 1337 / 1409 ms; 2k rows: 2.0 s / 1.6 s, longest task 417 / 412 ms (4x rows ~3.3x longest task; was ~9x and 7-12 s). #19929 fixed | pass |  | `evidence/F06.markdown-rendering/long-table-8k-desktop.png` |
| F06.markdown-rendering | Conversation > user message with 8,000-row GFM table, phone 390px | table renders promptly; chat fits viewport → after reload last row attached in 1.0 s; insideViewport true, pageHorizontalOverflow false | pass |  | `evidence/F06.markdown-rendering/long-table-8k-phone.png` |
| F26.lan-http-origin | Ingress /vscode/ HTTP + WebSocket upgrade, loopback and $OH_VERIFY_LAN_URL (owned header stand-in on editor port 19811) | proxy forwards the client-facing host so the editor's Origin check matches (#19950) → loopback: Origin http://127.0.0.1:18810, X-Forwarded-Host 127.0.0.1:18810, -Proto http, -Port 18810 on HTTP and WS; LAN: Origin http://lan.openhands.test:18810, X-Forwarded-Host lan.openhands.test:18810, -Proto http, -Port 18810 | pass | Stand-in answers the upgrade with 403, so the browser's close 1006 is the stand-in's, not the product's. Not proof that a real editor connects. | `evidence/F26.lan-http-origin/vscode-forwarded-headers.jsonl` |
