# Verification ledger — run indep-main

Revision `4c5d59a7de5ad89fb7e868ce35ab7c98b93ffc94`, local mode, Agent Server 1.69.0, base http://127.0.0.1:18800.

Checks: 5 — pass 3, fail 1, blocked 0, not-run 0, xfail 1, xpass 0. Families: 2.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F06 | 3 | 0 | 0 | 0 | 1 | 0 |
| F17 | 0 | 1 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F17.library-catalog | Agents > Add agent > MCP servers library | Superhuman Mail badge shows a mark (logo or fallback) → empty orange rgb(255,92,40) square: img display:none, naturalWidth 0, 404 from cdn.simpleicons.org/superhuman/FFFFFF, no svg; same at desktop and phone | fail | product bug, logo 404 hides img leaving empty badge | `evidence/F17.library-catalog/superhuman-before.png` |
| F06.branch-from-here | known bug: finish-reply | 1 → 0 | xfail | known bug reproduced at its marked assertion; baseline attempt 2 | `evidence/known-bugs/F06.branch-from-here-finish-reply-1797239835329-2.json` |
| F06.branch-from-here | Conversation > hover agent msg > Branch from here | branch w/ 1 user msg, OK, title (branch) → count 1, OK, title '... (branch)' | pass |  |  |
| F06.branch-from-here | Branch then leave to /conversations | stay on /conversations, toast, Open lands on branch prefilled → as expected | pass |  |  |
| F06.branch-from-here | plain agent reply in same conversation | Branch from here shown → plain OK reply: 1 Branch button; finish reply: 0 | pass |  |  |
