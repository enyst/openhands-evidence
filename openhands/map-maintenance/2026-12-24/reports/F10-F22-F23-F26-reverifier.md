# Verification ledger — run 2026-12-24T0946-f1476f

Revision `5a05c3d665d801c4425ad8a1013a714389e9325d`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18800.

Checks: 7 — pass 5, fail 2, blocked 0, not-run 0, xfail 0, xpass 0. Families: 4.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F10 | 1 | 0 | 0 | 0 | 0 | 0 |
| F22 | 1 | 1 | 0 | 0 | 0 | 0 |
| F23 | 1 | 0 | 0 | 0 | 0 | 0 |
| F26 | 2 | 1 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F22.agent-assisted-setup | Add Automation > Create > Get help from an agent > one-tool automation_form_update prompt > Save draft / Create right after the update (desktop + phone) | Save draft/Create persist the agent's fields (0 0 1 1 *, UTC, full prompt, model deepseek-flash) or are disabled until the stream ends → 6/6 saves + 1/1 Create persisted stale/partial values: schedule 0 9 * * * every time, timezone America/New_York or 'U' (half-streamed UTC -> draft validation 'Invalid timezone: U'), prompt missing/truncated in 3, no model ever; Save draft and Create enabled=true while data-streaming-active field visible; Create made an ENABLED daily 09:00 America/New_York automation with model null | fail |  | `evidence/F22.agent-assisted-setup/streaming-d3.png` `evidence/F22.agent-assisted-setup/after-save-d2.png` `evidence/F22.agent-assisted-setup/streaming-p3.png` `evidence/F22.agent-assisted-setup/after-save-p1.png` `evidence/F22.agent-assisted-setup/stream-save-d3.gif` `evidence/F22.agent-assisted-setup/stream-save-p3.gif` |
| F26.automation-startup-failure | fresh run (automation 2.3.0, alembic 054) > OH_AUTOMATION_VERSION=1.40.0 in launcher-env.json > timeout 400 restart --timeout 300 | launcher refuses with message naming both versions and recovery → known failure #20947 reproduced exactly: Using PyPI (1.40.0); Can't locate revision identified by '054'; Exited with code 3; generic ✗ message; restart exit 3; health 502 for ~4.5 s -> /automations shows Automations Unavailable; afterwards ports 18800-18803 refuse (curl exit 7); launcher-env restored | fail |  | `evidence/F26.automation-startup-failure/unavailable.png` `evidence/F26.automation-startup-failure/older-automation-log.txt` |
| F10.edit | Agents > Add agent profile > Edit QA_LOOPBACK > All > max_input_tokens 16000 > Save (x11) | one error toast with server reason; validate 500 + save 500; editor stays; max_input_tokens null → 8 desktop + 3 phone attempts: every one validate 500 then save 500 (total 2), 0 x 502; toast history exactly the context-window reason; editor open; GET keeps max_input_tokens null; deleted via trash + Delete dialog | pass |  | `evidence/F10.edit/server-reason-desktop.png` `evidence/F10.edit/server-reason-phone.png` |
| F22.cleanup | Slack channel monitor > Continue with local setup (creates OPENHANDS_URL) > api DELETE /api/settings/secrets/OPENHANDS_URL --write | secret deleted; empty dashboard create opens /automations/setup → OPENHANDS_URL created by Continue local; DELETE 200 {deleted:true}; secrets list back to OPENHANDS_AUTOMATION_API_KEY only; /settings/secrets redirects to /agents; with 0 automations empty-state Create -> /automations/setup | pass |  |  |
| F23.all-hands-mode | QA_F23 Pong detail (local) | no All Hands Mode row; kebab = keep-alive local list; capabilities list allHandsMode; PATCH all_hands_mode 422 'Only an automation that runs as a service account...'; GET false → count 0; Settings text 'Timeout 10m Created'; kebab Export/Tarball/Turn on/View key-value store/Delete; allHandsMode in features; PATCH 422 exact message; GET all_hands_mode false (automation 2.3.0). Cloud half not run (blocked) | pass |  | `evidence/F23.all-hands-mode/local-no-row.png` |
| F26.lan-http-origin | LAN origin http://lan.openhands.test:18800 > conversation start --stay > copy user message | insecure context; pong; 0 errors; Copied to clipboard; clipboard = full prompt incl. 'Do not run any tools.' → secure false/randomUUID undefined/clipboard undefined; finished, pong in agent-message; appErrors 0; aria-label Copied to clipboard; pageErrors 0; no error toast; clipboard 'Reply with the single word: pong. Do not run any tools.' | pass |  | `evidence/F26.lan-http-origin/conversation.png` `evidence/F26.lan-http-origin/copy.png` |
| F26.runtime-services | 20 sequential keep-alive GET /api/conversations/search?limit=1 via ingress 18800 (node http.Agent keepAlive maxSockets 1) | all 200, connection: close, 20 different local sockets, no MaxListenersExceededWarning → 20x200, every response connection: close, 20 distinct local ports, 0 MaxListeners lines in stack.log/agent-canvas log | pass |  |  |
