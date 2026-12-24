# Verification ledger — run 2026-12-24T0931-69718c

Revision `5a05c3d665d801c4425ad8a1013a714389e9325d`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18840.

Checks: 3 — pass 3, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F05 | 3 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F05.queued-delivery | turn end delivery, Play, sidebar switch+reload, second tab, away | oldest sent after turn, held while paused/off/away, once with two tabs → done, queued-one, queued-three (queued-two never); held-two sent after resumed turn; twotab-one sent once; away-one held at /settings/app, sent on return. Note: toggling the switch in a second tab does not affect an already-open conversation tab (it still queued+sent) | pass |  | `evidence/F05.queued-delivery/rv-play-resumed.png` |
| F05.queued-stack | queue three, remove nth=1, reload; hold after Stop; Edit; Send now; switch off; phone | stack/status texts, edit toast, Sending..., off text, 390px fit → 3 rows oldest first; 2 after remove+reload; Waiting text after Stop; one edit toast; edit moved text, Send enabled, stack gone; Sending... until sleep ended then 'done3 sendnow-ok'; off header text; phone insideViewport true, no overflow, nowrap ellipsis | pass |  | `evidence/F05.queued-stack/rv-three-queued.png` |
| F05.send-when-finished | Settings > Experimental Queue messages on; running conversation chevron (launch --new --sdk-ref main) | chevron More ways to send, disabled when empty, menu 'Send when it finishesAlt+Enter', absent idle; Alt+Enter idle sends → aria-label More ways to send; enabled false empty/true typed; menu text matches; count 0 idle; idle Alt+Enter sent idle-alt at once | pass |  | `evidence/F05.send-when-finished/rv-menu-open.png` |
