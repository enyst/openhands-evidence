# Verification ledger — run 2026-11-29T0915-06a6ee

Revision `1e738f701806749233937652d6d7cf8c69cee8ea`, local mode, Agent Server 1.64.1, base http://127.0.0.1:18800.

Checks: 4 — pass 4, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 4.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F05 | 1 | 0 | 0 | 0 | 0 | 0 |
| F07 | 1 | 0 | 0 | 0 | 0 | 0 |
| F26 | 1 | 0 | 0 | 0 | 0 | 0 |
| F27 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F05.send-message | /conversations/<id> composer (send button with --observe) | aria-label Send message, disabled empty, enabled after typing, Shift+Enter newline, field clears on send, stop button while running, after reload user-message ok2 and agent reply starts ok2 → Send message; false->true; innerText 'Reply with only:\nok2'; field empty after send; stop-button observed 234-1258 ms; finished; after reload user-message has-text ok2 count 1, last agent-message 'ok2 / Just now'; errors 0 | pass | Model: deepseek-flash profile = litellm_proxy/deepseek-v4-flash via eval proxy (run 2026-11-29T0915-06a6ee) | `evidence/F05.send-message/model.png` |
| F07.open-by-url | Direct URL /conversations/<id> (finished conversation 44329a5b) | header, generated title, one agent-message, last-conversation slot {default-local:<id>} → chat-pane-header shown; title 'Instruction to say pong' (generated); agent-message count 1 ('pong'); slot {"default-local":"44329a5b-..."}; errors 0 | pass | Model: deepseek-flash = litellm_proxy/deepseek-v4-flash via eval proxy | `evidence/F07.open-by-url/model.png` |
| F26.lan-http-origin | Plain HTTP LAN origin $OH_VERIFY_LAN_URL (http://lan.openhands.test:18800): onboard --skip --stay, conversation start --stay, copy button | insecure context; conversation finished at <lan url>/conversations/<id>; agent-message 'pong' without reload over ws; appErrors 0; no error toast; copy reads 'Copied to clipboard' and clipboard holds the user message → {secure:false, randomUUID:undefined, clipboard:undefined}; conversation 44ff92c5 finished at http://lan.openhands.test:18800/conversations/44ff92c5-...; agent-message 'pong' found without reload; appErrors 0, pageErrors 0; toasts only 'Connecting to agent'/'Thinking'; composer not Disconnected; copy -> 'Copied to clipboard', clipboard 'Reply with the single word: pong' | pass | Model: deepseek-flash = litellm_proxy/deepseek-v4-flash via eval proxy | `evidence/F26.lan-http-origin/conversation.png` `evidence/F26.lan-http-origin/copy.png` |
| F27.terminal-empty | Conversation panel toggle -> Terminal tab on finished quiet conversation bf4a944b | No terminal output yet (also browser/planner empty, no tasklist tab) → 'No terminal output yet'; browser 'No URL loaded'; planner 'There is currently no plan for this repo'; tasklist tab 0; only the expected PLAN.md 404s (map Gotchas) | pass | Model: deepseek-flash = litellm_proxy/deepseek-v4-flash via eval proxy | `evidence/F27.terminal-empty/model.png` |
