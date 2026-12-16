# Map maintenance 2026-12-16 (software-agent-sdk)

AI-generated on behalf of Engel Nyst (@enyst) by the daily feature-map maintenance automation.

- Range: main@df6cba543ebc..9df2299e7174 (10 commits: #7584, #7582, #7581, #7580, #7578, #7589, #7412, #7593, #6523, #7595).
- Maps: verify-agent-server (delta pass, 21 owned families + twin bullets F19/F24/F26) and verify-sdk (full replay: 17 of 21 families affected).
- Reports: `agent-server-report.md` (649 pass, 0 fail, 20 xfail, 6 blocked), `sdk-report.md` (479 pass, 39 fail = known failures, 15 blocked).

## Runs (`agent-server/`)
Final run per family (all with `control-agent-server map run --file Fnn --fresh --record --keep-going`), at TARGET plus the map edits:
- F02 083004-989d, F05 084109-2b2b, F07 082556-78ab, F08 082238-3f67, F09 082238-9432, F10 082600-fb1b, F11 082903-de31,
  F12 084729-8e45, F13 083606-e3e5, F30 083613-553e, F31 085044-0db9, F32 082238-200c, F34 084349-066f, F36 090029-f838,
  F37 090544-0937, F39 084058-2e8a, F40 085134-cc32; twins F19 082944-0a29, F24 083107-c5a5, F26 083136-fc25 (`--only`).
- Edited families, independent re-runs: F04 085258-570b, F06 090026-b311 (TZ=Asia/Kolkata), F21 090352-c99b, F36.usage 090842-a7fb, F18 093655-87c0.
- Edited families, the editing agent's full runs: F04 083542-f448, F06 082842-b412, F21 084156-57b9.
- F18 drift: 082845-91f0 and 092457-90a3 (TARGET, unedited map: `F18.experimental-features` fails), 093549-025a (same on BASE: not a regression), 093655-87c0 (fixed recipe: 41/41).
- F06 082238-b8ae: the unedited F06 at TARGET (passes; text was stale).

## SDK (`sdk/`)
- `full/`: `sdk-map run --all` (ledger + transcripts). Note: a duplicate run wrote to the same directory until 09:3x UTC; `S11.definition-factory` failed there and passes alone in `rerun-S11/`.
- `verify-S02..S21/`: independent re-runs of the edited SDK families. `currency-only/`: the new currency/stream bullets.

## UI (`ui/`)
Agent Canvas (OpenHands main@20ea01a) on this Agent Server checkout with TZ=Asia/Kolkata: message timestamps (Canvas F06.message-timestamp) render the real send time. See `ui/notes.md`.

## race7588/
The concurrent DELETE/rename script used to reproduce #7588 live (8 of 500 trials).
