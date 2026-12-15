# Feature-map maintenance, 2026-12-15 (main@512d977..df6cba5)

Delta pass over both maps (15 commits, #7504 .. #7542). Checkout: OpenHands/software-agent-sdk main@df6cba543ebc.

- `agent-server-report.md`: `control-agent-server evidence report` over the final run of every driven family
  (24 owned families, plus the twin bullets F18.conversation-budget, F19.conversation-mcp-add-retry-failed,
  F24.custom-model-profile, F26.fetch-source): **705 pass, 0 fail, 20 xfail (known bugs), 0 xpass, 12 blocked**.
- `sdk-report.md`: `sdk-map report` over the full SDK replay (all 21 families, live blocks with DeepSeek),
  the S03 fix run and two S13 re-runs: **474 pass, 39 fail, 14 blocked**. 34 fails are the bullets with open
  `Known failure` notes (same set as 2026-12-14); S02.error-mapping, S08.ambient-plugins and
  S08.conversation-attach are IDs that those known-failure bullets also name; S13 bullet 8 (live risk analyzer:
  S13.llm-analyzer, S13.confirm-wait, S13.confirm-approve-reject) passed 1 of 3 runs because the live model rated
  `rm -rf scratch` LOW/MEDIUM instead of HIGH (no security code changed in the range).
- `agent-server/<run>/`: each run's redacted evidence (ledger, saved exchanges, map-run transcripts). Superseded
  runs are kept for the record:
  - `20261215-082746-e9e8-map-f09`: first F09 run. F09.reasoning-effort-clear-persisted xpass (#7572 fixed by #7576);
    F09.acp-effort-live-timeout and F09.reasoning-effort-acp fail with 200 instead of 504 because the now-unblocked
    `control-agent-server restart` in the clear-persisted bullet unloaded `TOID` (server log: "Resumed conversation
    ... from persistent storage" right before the switch). Same in `20261215-090447-dfa4-map-f09` (independent agent).
    `20261215-084003-d5a0` / `20261215-084054-a8c4`: the timeout bullet alone passes twice.
  - `20261215-095516-6c6f-map-f09`: independent full F09 run after the bullet moved after F09.restart-persist:
    54 pass, 0 fail, 4 xfail, 1 blocked.
  - `20261215-084042-35b4-map-f32`: first F32 run. F32.trajectory-upload fails (the always-409 sink now gets only
    GETs: #7538 backs off on a GET that is not 200) and F32.trajectory-refused-rows fails (the gap row now carries
    `event_index`/`event_seq`). `20261215-085310-339d-map-f32`: both pass with the corrected recipe.
    `20261215-085615-0ad6-map-f32` (independent agent, longer run path): both pass; F32.trajectory-journal-lost and
    F32.trajectory-cloud-ahead fail only because the server's Rich log wrapped the grepped phrase across lines.
    `20261215-100213-d175-map-f32`: final clean run, 36 pass.
  - `20261215-090359-0bea-map-f37`: independent F37 run, 11 pass.
- `sdk/<run>/`: ledgers and bullet transcripts (`full` = the whole map; `fix-S03` and `verify-S03` = the edited
  S03.switch-reasoning-effort; `part2-*` = a parallel worker stopped early, kept for the record).
- `ui/`: Agent Canvas (OpenHands main@acdce69, pins agent-server 1.71.1) on this Agent Server: reactions after
  #7526 (filed OpenHands/OpenHands#20731) and the native effort clear after #7576.
