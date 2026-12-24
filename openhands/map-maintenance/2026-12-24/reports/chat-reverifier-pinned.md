# Verification ledger — run 2026-12-24T0931-49cb5a

Revision `5a05c3d665d801c4425ad8a1013a714389e9325d`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18820.

Checks: 7 — pass 3, fail 4, blocked 0, not-run 0, xfail 0, xpass 0. Families: 3.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F05 | 1 | 3 | 0 | 0 | 0 | 0 |
| F06 | 1 | 0 | 0 | 0 | 0 | 0 |
| F07 | 1 | 1 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F05.draft-persistence | Sidebar switch draft->empty; suggestion chip Fix README (desktop+phone) | Send disabled next to empty composer; chip enables Send → switch draft->empty: Send enabled 7/7, click sends nothing then disables; empty->draft restores with Send enabled 4/4; chip: Send false 4/4 desktop, 3/3 phone, enables after typing or blur | fail | Known failure #ISSUE_SEND_STATE (pre-existing; same on BASE) | `evidence/F05.draft-persistence/rv2-switch-to-empty-try1.png` `evidence/F05.draft-persistence/rv2-switch-to-draft-try1.png` `evidence/F05.draft-persistence/rv-chip-fix-readme-try1.png` `evidence/F05.draft-persistence/rv-phone-chip-try1.png` `evidence/F05.draft-persistence/send-state-gif.gif` |
| F05.plus-menu | + > Macros > Fix README on new No workspace conversation | Send enabled at once → text filled (531 chars), Send false 3/3 | fail | Known failure #ISSUE_SEND_STATE (pre-existing; same on BASE) | `evidence/F05.plus-menu/rv-macro-fix-readme-try1.png` |
| F05.queued-message | Stop and resume bullet: queued follow-up after resume | last agent message 'done queued-ok'; user-message has-text=queued-ok counts 1 → last agent message 'queued-ok' (2/2): the Stop (InterruptEvent) lands before the follow-up and kills sleep (AgentErrorEvent), so 'done' never comes; count 1 (fresh conversation) | fail | recipe drift in pre-existing text of the edited bullet, not a product bug | `evidence/F05.stop-resume/rv-resumed-done.png` `evidence/F05.stop-resume/rv-resumed-done-try2.png` |
| F07.git-actions-menu | Git actions bullet, qa-f07-repo conversation, first item after fresh load | submit-button enabled true without typing → first item after fresh load leaves Send disabled 4/4 (Commits x2, Pull x2); later items (pull, create-new-branch, push, create-pr) enabled; menu ids/labels/prompts, Escape, clear all match | fail | Known failure #ISSUE_SEND_STATE (pre-existing; reproduces on BASE) | `evidence/F07.git-actions-menu/rv-first-commit-after-load.png` `evidence/F07.git-actions-menu/rv-first-pull-try2.png` |
| F05.stop-resume | Stop and resume bullet (pinned 1.73.1) | Stop aria-label, submit false empty, send-options-button 0, Stopped, Resume aria-label, paused, resumes → all as written; send-options-button count 0; paused; resumed to finished (2/2) | pass |  | `evidence/F05.stop-resume/rv-queued-typed.png` `evidence/F05.stop-resume/rv-paused.png` |
| F06.branch-from-here | Branch from here bullet: agent msg, user msg (3x), leaving mid-fork | branch counts/title; prefilled PONG with Send enabled; nothing sent; send -> PONG; Open lands with text → user-message 1, OK, '(branch)'; observed ''->PONG; Send enabled 3/3 + mid-fork Open; events count 2; sent -> finished PONG | pass |  | `evidence/F06.branch-from-here/rv-agent-branch.png` `evidence/F06.branch-from-here/rv-user-branch-prefilled.png` `evidence/F06.branch-from-here/rv-user-branch-sent.png` `evidence/F06.branch-from-here/rv-midfork-open.png` |
| F07.branch-from-message | Branch from a message bullet | QA_F07 renamed (branch), 1 user msg; user branch 0 msgs, chat-input pong prompt, Send true, not sent → as written; Send enabled immediately and after 4 s; events count 0 | pass |  | `evidence/F07.branch-from-message/rv-agent-branch.png` `evidence/F07.branch-from-message/rv-user-branch-prefilled.png` |
