# verify-openhands map maintenance, 2026-12-15 (delta pass)

Range: BASE main@cfae46fe939e (2026-12-14) → TARGET main@66da9e9463c0 (2026-12-15), 19 first-parent commits. 29 of 33 families were touched by changed paths. The other four (F02, F11, F15, F24) got a smoke row, and F02 also got its weekly rotation pass. So this pass covers all 33 families.

Stacks: fresh `control-openhands launch --new` runs of revisions 50562cdb, 108e4c51 and d573dc3f (TARGET plus map-only commits), Agent Server 1.71.1, automation 1.41.1, deepseek-flash. Eight shard agents each drove whole families on their own stack. Seven independent agents then re-ran every edited row on their own stacks before the edits were accepted.

One ledger per run is in [`reports/`](reports/).

## Totals (17 runs, 535 checks)

| pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|
| 419 | 46 | 27 | 25 | 18 | 0 |

Every fail is either a recorded known failure (open issue, Known failure note in the map) or one of the new defects below. Blocked rows need a Cloud or Enterprise backend or team organization, a Docker daemon, an approved Codex login, or a second stack. Not-run rows are unchanged rows of the touched families that were not re-driven.

| Run | Scope | checks | pass | fail | blocked | not-run | xfail |
|---|---|---|---|---|---|---|---|
| 0900-463713 | F05, F29, F32 | 41 | 24 | 6 | 0 | 10 | 1 |
| 0901-7e911f | F06, F27, F30 | 28 | 18 | 5 | 3 | 0 | 2 |
| 0901-7ed446 | F22, F28 | 70 | 48 | 6 | 6 | 5 | 4 |
| 0900-b980c9 | F21, F23, F31, F24 smoke | 71 | 64 | 4 | 2 | 1 | 0 |
| 0900-d4a2d1 | F10–F15, F18 | 41 | 33 | 4 | 1 | 0 | 3 |
| 0901-406d92 + 0934-8e3c9a | F01–F04 | 79 | 65 | 7 | 4 | 2 | 0 |
| 0900-cb866b | F07, F08, F09, F16 | 70 | 62 | 3 | 3 | 1 | 1 |
| 0900-e563c7 + 0919-1ac6d0 | F17, F19, F20, F25, F26, F33, F26.lan-http-origin | 56 | 41 | 3 | 6 | 6 | 0 |
| 0924-c4eed9 | harness: `workspace open` fix | 1 | 1 | 0 | 0 | 0 | 0 |
| 0931-ed14fc | re-run F05, F06, F27, F29, F30, F32 | 15 | 12 | 0 | 1 | 0 | 2 |
| 0931-9e35b1 | re-run F10–F15 | 15 | 11 | 2 | 0 | 0 | 2 |
| 0936-e5c8ce | re-run F20, F21, F23, F25, F31 + Marketplace repro | 11 | 10 | 1 | 0 | 0 | 0 |
| 0938-5ac007 | re-run F22, F28 + help-card repro | 18 | 13 | 2 | 0 | 0 | 3 |
| 0941-dacf15 | re-run F01–F04 + two phone repros | 16 | 12 | 3 | 1 | 0 | 0 |
| 0955-865bc2 | re-run F08, F09, F16 | 5 | 5 | 0 | 0 | 0 | 0 |

The shard rows include a few superseded rows: a retracted fail, and fails later replaced by xfail from `bug run`.

## New defects (each reproduced on two independent stacks)

- OpenHands/OpenHands#20732: the automation setup help card covers the Name and Timeout fields at phone width. Regression from #20210.
- OpenHands/OpenHands#20733: the Marketplace lists Custom automation, and its Set up opens an empty Templates search. Regression from #20210.
- OpenHands/OpenHands#20734: the Home Environment chip menu runs off the right edge at phone width. Regression from #20435.
- OpenHands/OpenHands#20735: one Escape on a tag popover also closes the phone sidebar drawer. Not a regression in this range.
- OpenHands/software-agent-sdk#7583: after the first turn, the context ring sometimes shows the auto-title call. Seen in 2 of 4 attempts. Origin unconfirmed: current Canvas refuses Agent Server 1.69.0.

## Existing issues re-checked

- Reproduced and now in the map with `known-bug` blocks: #20731 (no Add reaction on 1.71.1), #20721 (template Get help drops answers), #20723 (Run on first message is global).
- Not reproduced at 1.71.1: #20719 (agent profile save 422; the reporter used 1.69.0). Commented on the issue.
- Still reproducing, re-dated in the map: #20688, #20201 (responder half only, commented on the issue), #20703, #19146, #20562, #18063, #20223, #18202, #19933, #17948, #18062, #18263, #20489, #15662, #20490, #19645, #19647, #20486, #19931, #17899, #16792, #20697.
- No longer reproducing: #20449 (closed, fixed by #20452), #20488 and #20652 (the phone picker passes after #20435).
