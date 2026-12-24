# Verification ledger — run 2026-12-24T0902-3c1e05

Revision `5a05c3d665d801c4425ad8a1013a714389e9325d`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18830.

Checks: 10 — pass 8, fail 0, blocked 1, not-run 1, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F05 | 8 | 0 | 1 | 1 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F05.queued-message | ACP conversation while running | plain Send labelled 'Send (stops the agent first)' next to the chevron → not driven | blocked | needs an ACP agent installed and authenticated |  |
| F05.queued-message | plan mode (/plan) while planner runs | no Send menu in plan mode; queue held → not driven (time); code path useMessageQueueAvailable excludes plan mode | not-run | not driven this pass |  |
| F05.queued-message | Settings > Experimental > Queue messages on; composer while running: chevron menu 'Send when it finishes' and Alt+Enter (Agent Server from software-agent-sdk main) | chevron only while running; menu queues; Alt+Enter queues; stack above composer; Remove drops; persists over reload; one queued message per turn after finish → send-options-button count 0 idle, visible while running (disabled until text); menu 'Send when it finishes Alt+Enter'; 3 queued (status 'Sends when the agent finishes'); removed #2; reload kept 2; after finish queued-one then queued-three each own turn; queued-two never sent | pass | needs Agent Server listing message_queue (software-agent-sdk#7691, not in released 1.73.1) | `evidence/F05.queued-message/three-queued.png` |
| F05.queued-message | queued stack > Stop while one is queued; Edit with text in composer; Edit with empty composer | held after Stop with Waiting status; Edit needs empty composer (toast); Edit moves text back to composer → status paused; header 'Waiting: the agent stopped before finishing. Send now, or it goes out after the next turn.'; nothing sent; one toast 'Editing a queued message requires an empty, available composer.'; Edit -> composer text, Send enabled, stack gone | pass |  | `evidence/F05.queued-message/held-after-stop.png` |
| F05.queued-message | queued stack > Send now on the 2nd of 2 while running | sent at once into running turn (steer); the other stays queued and goes after the turn → row shows 'Sending...' until the running sleep step ended (~20 s), then arrived; reply 'done3 sendnow-ok'; held-two sent next as its own turn | pass |  | `evidence/F05.queued-message/send-now.png` |
| F05.queued-message | Alt+Enter while agent paused (queue not available) | plain send → message sent immediately, agent resumed and answered held-one; no stack | pass |  | `evidence/F05.queued-message/edit-back-in-composer.png` |
| F05.queued-message | long queued text; Stop; sidebar switch away/back; reload while held; Play | long text one truncated line inside viewport (desktop+phone); held message stays per-conversation across switch and reload; after Play the turn finishes and the held message goes out → row 28 px tall, ellipsis, stack inside 390 px viewport; other conversation shows no stack; back + reload still 1 held (paused, nothing sent); Play -> header 'Sends when the agent finishes', turn done4 then long-ok sent as own turn | pass |  | `evidence/F05.queued-message/long-text-phone.png` |
| F05.queued-message | Queue messages switched off with one queued; Send now; run with switch off | stack stays with switch-off status, nothing sent; Send now sends it; no chevron while running → header 'Queue messages is off, so these are not sent. Send them now, remove them, or turn the switch back on in Settings > Experimental.'; finished turn did not send it; Send now -> off-one answered; send-options-button count 0 while running | pass |  | `evidence/F05.queued-message/switch-off-held.png` |
| F05.queued-message | same conversation open in a second tab when the turn ends | queued message sent exactly once → tab 2 showed the queued row; after done7 exactly one user 'twotab-ok' and one reply | pass |  | `evidence/F05.queued-message/two-tabs-sent-once.png` |
| F05.queued-message | queue, leave for Settings while the turn ends, return | nothing sent while no conversation tab is open; sent when the user returns → 0 away-ok while on /settings/app after finish; on return away-ok sent and answered, stack gone | pass |  | `evidence/F05.queued-message/sent-on-return.png` |
