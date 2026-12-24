# Verification ledger — run 2026-12-24T0943-f04a40

Revision `c49f1584b0b1f7a5f322ae3533e4d4a2e1ac6dc8`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18810.

Checks: 3 — pass 0, fail 3, blocked 0, not-run 0, xfail 0, xpass 0. Families: 2.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F05 | 0 | 2 | 0 | 0 | 0 | 0 |
| F07 | 0 | 1 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F05.draft-persistence | BASE c49f158: chip Fix README; sidebar switch draft->empty and empty->draft | chip enables Send; Send disabled next to empty composer; restored draft enables Send → chip: Send false 3/3; draft->empty: Send enabled 4/4, click sends nothing; empty->draft: draft restored with Send DISABLED 4/4 (fixed on TARGET by #20233) | fail |  | `evidence/F05.draft-persistence/base-chip-fix-readme-try1.png` `evidence/F05.draft-persistence/base-switch-to-empty-try1.png` `evidence/F05.draft-persistence/base-switch-to-draft-try1.png` |
| F05.plus-menu | BASE c49f158: + > Macros > Fix README | Send enabled at once → Send false 3/3 | fail |  | `evidence/F05.plus-menu/base-macro-fix-readme-try1.png` |
| F07.branch-from-message | BASE c49f158: user-message branch prefill | Send enabled with prefilled text → Send disabled 3/3 (old #18202, fixed on TARGET) | fail |  | `evidence/F07.branch-from-message/base-user-branch-try1.png` |
