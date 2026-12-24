# Verification ledger — run 2026-12-24T0900-702f4e

Revision `5a05c3d665d801c4425ad8a1013a714389e9325d`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18820.

Checks: 15 — pass 11, fail 4, blocked 0, not-run 0, xfail 0, xpass 0. Families: 3.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F05 | 8 | 3 | 0 | 0 | 0 | 0 |
| F06 | 1 | 0 | 0 | 0 | 0 | 0 |
| F07 | 2 | 1 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F05.draft-persistence | sidebar switch from conversation with a draft to an empty one (#18202 remainder) | empty composer, Send disabled → 7/7 tries: composer empty but Send enabled; clicking it sends nothing (no request, no user message) and only then disables; reload disables | fail | #18202 closed by #20233, but this half still reproduces | `evidence/F05.draft-persistence/switch-to-empty-send-disabled.png` |
| F05.draft-persistence | new No workspace conversation > suggestion chip Fix README (#18202 recheck) | prompt fills composer, Send enabled at once → desktop 5/5 and phone 3/3: text filled, Send disabled (still false after 3 s) | fail | #18202 closed; #20233 fixed only the draft-restore path; setMessageToSend path still lacks input event | `evidence/F05.draft-persistence/suggestion-chip-send.png` |
| F05.plus-menu | new No workspace conversation > + > Macros > Fix README (#18202 recheck) | prompt fills composer, Send enabled at once → text filled, Send disabled | fail | #18202 closed but symptom remains on the macro path | `evidence/F05.plus-menu/macro-send-disabled.png` |
| F07.git-actions-menu | repo conversation > git actions toggle > first item after load (#18202 recheck) | prompt replaces composer text, Send enabled → first item after a fresh load (Pull, or Commits; 3/3) fills text with Send disabled; the second item enables it | fail | #18202 closed but symptom remains on setMessageToSend path | `evidence/F07.git-actions-menu/first-item-send.png` |
| F05.draft-persistence | /conversations/<id> composer, Settings link + back, reload | draft saved after 500ms, restored after navigation and reload; fast-typed text flushed → draftMessage 'QA draft text'; restored after Settings round trip and reload (Send enabled both times); ' plus fast' flushed | pass |  | `evidence/F05.draft-persistence/nav-reload.png` |
| F05.draft-persistence | sidebar switch from empty conversation to one with a saved draft (#18202 recheck) | restored draft with Send enabled → 7/7 tries: 'QA draft text plus fast' restored, Send enabled | pass |  | `evidence/F05.draft-persistence/switch-to-draft-send-enabled.png` |
| F05.draft-persistence | regression blocks handled-model and handled-new | composer empty after /model or /new handled, round trip → both asserts passed (innerText '') | pass |  | `evidence/F05.draft-persistence/handled-model-proof.png` |
| F05.draft-persistence | regression block: older echo after a newer draft | QA_F05 draft B kept after nav and reload → all asserts passed | pass |  | `evidence/F05.draft-persistence/echo-nav-reload.png` |
| F05.phone | conversation composer at 390x844 | inside viewport, no horizontal overflow, controls on one row → insideViewport true, overflow false; + pill ring mic Send on one row | pass |  | `evidence/F05.phone/composer.png` |
| F05.queued-message | Enter while agent runs (steer), pinned server without message_queue | follow-up accepted and answered; no Send menu without the switch → send-options-button count 0; last reply 'done queued-ok'; user-message queued-ok count 1 | pass |  | `evidence/F05.stop-resume/resumed.png` |
| F05.send-message | /conversations/<id> composer | Send disabled empty, enabled with text; Shift+Enter newline; Enter sends; persists after reload → aria-label Send message; disabled->enabled; innerText 'Reply with only:\nok2'; reply ok2; user-message count 1 after reload | pass |  | `evidence/F05.send-message/sent.png` |
| F05.stop-resume | conversation composer Stop / Play (pinned Agent Server 1.73.1) | Stop -> Stopped, Play aria 'Resume the agent task', status paused; Play resumes → as expected; paused -> running -> finished | pass |  | `evidence/F05.stop-resume/stopped.png` |
| F06.branch-from-here | user message > Branch from here (#18202 recheck) | branch omits message, text prefilled, Send enabled, click Send sends it → composer '' -> 'Reply with only:\nok2' at 231 ms; branch events 2 (pong exchange); Send enabled; click Send -> finished, reply ok2 | pass |  | `evidence/F06.branch-from-here/user-branch-send-enabled.png` |
| F07.branch-from-message | agent and user message > Branch from here | agent branch '<title> (branch)' with 1 user msg; user branch 0 msgs, text back in composer, Send enabled → 'Reply With Only the Word Two (branch)', count 1; user branch count 0, composer 'Reply with only the word two. Do not run any tools.', Send enabled | pass |  | `evidence/F07.branch-from-message/user-branch-send-enabled.png` |
| F07.open-by-url | browser goto /conversations/<id> (smoke) | header, title, history, last conversation remembered → title 'Reply With Only the Word Two', 3 agent messages (3 exchanges), last-conversation {default-local:<id>} | pass |  | `evidence/F07.open-by-url/smoke.png` |
