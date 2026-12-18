# Map maintenance 2026-12-18 (software-agent-sdk)

Daily delta pass over the verify-agent-server and verify-sdk feature maps for
main@c42917b58381..4193e0421bc7 (18 commits). Both baselines move to 4193e0421bc7.

- `agent-server-report.md`: `control-agent-server evidence report` over every `map run` of the pass
  (shards, BASE checks with `--checkout`, and the independent re-runs). Every attempt is kept: fail rows
  are BASE runs (expected), attempts made before the map edits, `F18.ts-client` run with `--only`
  (it depends on earlier bullets), and one model-variance fail of `F36.auto-resolve` that passed on re-run.
- `sdk-report.md`: `sdk-map report` over every SDK run. Fail rows are known failures with open issues,
  plus S13 live_risk (the model's own risk labels; passed on re-run).
- `agent-server/<run>/`: each run's `ledger.jsonl` and `map-run/` transcripts (redacted).
- `sdk/<run>/`: each run's `ledger.jsonl` and `transcripts/`. `sdkD-*`, `sdkE-*` are the shard runs,
  `indep-*` the independent re-runs.
- `base-checks/`: SDK programs run against BASE sources (`sdkE-base-transport.json`: #7520 still fails there;
  `sdkE-base-errors.json`: no startup retry or stage in the message; `sdkE-base-optout.json`: Agent has no opt-out fields).
- `ui/`: Agent Canvas screenshots and `notes.md`.
