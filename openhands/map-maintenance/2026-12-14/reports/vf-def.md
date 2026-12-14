# Verification ledger — run vf-def

Revision `d90a147bba5ee52171b9f40fbc606a2136b0a339`, local mode, Agent Server 1.69.0, base http://127.0.0.1:18820.

Checks: 1 — pass 1, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F25 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F25.add-device | Default run: backend selector | no add-device-menu-item → count 0; marsBridge false | pass |  | `evidence/F25.add-device/default-no-item.png` |
