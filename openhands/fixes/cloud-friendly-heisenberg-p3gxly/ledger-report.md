# Verification ledger — run 2027-01-01T0926-a59966

Revision `8f9fd72015924849678586acea748438be74ae1c`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18810.

Checks: 5 — pass 5, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F05 | 5 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F05.failed-send | /launch?plugin_source=<local dir with invalid .plugin/plugin.json> > trust > Start Conversation > chat-input 'hello' > submit-button | server rejects the send with a session error frame; bubble turns 'Failed to send' (Retry/Dismiss) at once, not 'Sending...' for 150 s → send 09:27:04.677Z; toast history 'Sending...' 09:27:04.817Z then 'Failed to send Retry Dismiss' 09:27:04.831Z (14 ms later); chat-message-error 'Failed to send\nRetry\nDismiss', 0 'Sending...'; banner 'Invalid JSON in <run>/workspace/qa-bad-plugin/.plugin/plugin.json: Illegal trailing comma before end of object: line 2 column 26 (char 27)' | pass | fix worktree /home/user/oh-fix 8f9fd720; on main the same steps showed Sending... for 150 s | `evidence/F05.failed-send/rejected-send.png` |
| F05.failed-send | same, browser viewport phone (390x844) | failed state with Retry/Dismiss visible at phone width → 'Failed to send' Retry Dismiss under the bubble; Retry bbox insideViewport true, no horizontal overflow; banner truncated with View More | pass |  | `evidence/F05.failed-send/rejected-send-phone.png` |
| F05.failed-send | click chat-message-retry (plugin JSON still invalid) | the same rejection marks it failed again at once → retry click 09:27:52.048Z; 'Sending...' 09:27:52.182Z; at 09:27:52.38Z the bubble shows 'Failed to send Retry Dismiss' again; one user-message; 0 'Sending...' | pass |  | `evidence/F05.failed-send/retry.png` |
| F05.failed-send | fix plugin.json (no trailing comma, version 0.0.1), dismiss banner, click Retry in the same conversation | retry is accepted (not marked failed) → retry 09:28:08.605Z; 'Sending...' 09:28:08.712Z then 'Thinking' 09:28:09.139Z; chat-message-error 0, banner 0; bubble 'hello' plain; conversation ran against the dummy endpoint (still running after 90 s, later error state) | pass |  | `evidence/F05.failed-send/retry-after-fix.png` |
| F05.failed-send | Home > chat-input 'hello' > submit (dummy loopback profile, no plugin) | normal send is echoed; bubble not marked failed by this change; model failure shows as a different error → send 09:29:51.264Z -> /conversations/5122de98; toasts 'Connecting to agent' then 'Thinking'; chat-message-error count 0 throughout; at 09:31:52Z status error, banner 'litellm.InternalServerError: InternalServerError: OpenAIException - Connection error.', composer 'Error'; bubble stays plain 'hello' | pass |  | `evidence/F05.failed-send/control-model-error.png` |
