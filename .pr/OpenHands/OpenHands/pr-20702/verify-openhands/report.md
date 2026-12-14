# Verification ledger — run 2026-12-14T0901-acb6f6

Revision `65b30f5c4ecadb0fc8a1dd7e4f3d4bc2aba527e2`, local mode, Agent Server 1.69.0, base http://127.0.0.1:18800.

Checks: 2 — pass 2, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 2.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F06 | 1 | 0 | 0 | 0 | 0 | 0 |
| F30 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F06.decision-card | Agents > default > Choose tools: ask_user on (replaces the Experimental switch step); new chat | card with one button per option, Recommended on alpha.txt, own-words field, Send answer disabled; tap sends hidden answer message; Answered after reload; fits phone → as expected: answer message '[Answer to your question: "Which file should I write to?"] Option 1: alpha.txt', user-message count stayed 1, Answered after reload, insideViewport true, no overflow | pass |  | `evidence/F06.decision-card/asked.png` `evidence/F06.decision-card/answered.png` `evidence/F06.decision-card/answered-phone.png` |
| F30.toggle | Settings > Experimental | no Decision cards switch on a server with SDK #7553 → five switches, no Decision cards; GET /api/settings/experimental has no ask_user | pass |  | `evidence/F30.toggle/no-decision-cards-switch.png` |
