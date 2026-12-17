# Daily feature-map pass, 2026-12-17 (OpenHands/software-agent-sdk)

AI-generated on behalf of Engel Nyst (@enyst) by the daily map-maintenance automation.

- Range: main@9df2299e7174 (BASE, both maps) .. main@c42917b58381 (TARGET). Map edits were driven at TARGET plus the edits (commit 16783ed on `cloud/dreamy-albattani-qm998q`).
- Model: DeepSeek (`deepseek-flash`) for model-backed recipes. No Docker, no code-server on this machine.

## Files

- `agent-server-report.md`: `control-agent-server evidence report` over every agent-server run of the pass. It keeps every attempt: the three `fail` rows (`F32.trajectory-cloud-ahead` in run `...104239-807c`, `F34.conversation-run`/`F34.restart-reload` in run `...113234-5956`) are attempts from before the map fixes; later attempts of the same IDs pass.
- `sdk-report.md`: `sdk-map report` over every SDK run. All 10 fails are bullets already marked `Known failure`.
- `agent-server/<run>/ledger.jsonl`: each run's ledger; `map-run/*.json`: transcripts of the changed bullets and of every failing attempt.
- `sdk/<run>/ledger.jsonl` and `transcripts/`: SDK ledgers, the changed bullets' transcripts (`S05-new`, `S08-rerun`, `verify-S05`, `verify-S08`) and every failing bullet's transcript.
- `base-checks/`: the new SDK programs run with BASE's interpreter: `base-replace.out` (S05.resume-tool-gone fails with the #7441 symptom), `base-s08.out` (host value wins, the pre-#6663 behavior); `t-replace.out` is the same program at TARGET.
- BASE (`--checkout` BASE worktree) agent-server runs: `...104411-6e25-map-f27` and `...104717-4c91-map-f27` (F27.custom-tool-missing-on-resume xfail ×2), `...104944-ac5a-map-f26` (both new F26 bullets fail at the new promise), `...110127-413c-map-f32` (F32.trajectory-webhook-credential fails at the X-Callback-Key check).
- `ui/`: Agent Canvas check (see `ui/notes.md`).

Secrets: keys and session keys are redacted by the CLI; the copied files were scanned for every run key, secret key, JWT key and the model key, with no hits. Launch configs (`run.json`) are not copied.
