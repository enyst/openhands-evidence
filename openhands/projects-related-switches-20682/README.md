# Turning on Projects turns on its related experimental switches

Evidence for OpenHands/OpenHands issue #20682 and its PR. Canvas commit `79f3dbf` (branch `claude/project-thread-6ocrs8`, off main `720355c`), driven live on 2026-12-13 with `control-openhands` (verify-openhands skill), Paper theme. The agent server was the one Canvas main pins.

| Step | Server state (`GET /api/settings/experimental`) |
|---|---|
| 1 all off | all `false` |
| 2 Decision cards on by hand | `ask_user` on |
| 3 Projects on | `projects`, `conversation_reactions`, `ask_user`, `conversation_mentions`, `message_edits` on; `factories`, `marketplace` off |
| 4 after reload | same |
| 5 Message edits off by hand | `message_edits` off, `projects` stays on |
| 6 Projects off | only `projects` changes |
| 7 Projects on again | `message_edits` on again (it was off) |

_AI-generated (Claude) on behalf of Engel Nyst._
