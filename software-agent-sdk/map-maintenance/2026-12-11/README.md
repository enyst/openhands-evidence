# software-agent-sdk feature-map maintenance, 2026-12-11

AI-generated on behalf of Engel Nyst (@enyst) by the daily map-maintenance automation.

Daily pass over both feature maps of OpenHands/software-agent-sdk on the same commits:
BASE main@9bab95ec68656eb0601771cb2aad18df17ad46c9 (2026-12-09) for both maps,
TARGET main@943ad3798485fcea4b45de93c39a170717a0f4b5 (PR #7460). Model: deepseek-flash (DeepSeek key).

34 of 40 agent-server families and 16 of 21 SDK families were affected, so both maps got a full replay
(every family, sharded by family across agents, each family on its own fresh run), followed by an
independent re-run of every edited family.

- `agent-server-report.md`: `control-agent-server evidence report` over every `map run` of the pass
  (fail rows include the failures from before each edit; the run directories below hold the runs after it).
  Paths in it are local to the pass machine.
- `sdk-report.md`: `sdk-map report` over every SDK run of the pass (including BASE-worktree comparison runs and
  scratch runs; "Conflicting attempts" are explained in the PR).
- `runs/<run>/evidence/`: saved exchanges, WebSocket captures and `map-run` transcripts (with `ledger.jsonl`) for
  every edited agent-server family (shard run and independent re-run), every failing run, and the BASE comparison
  for F36.summaries (`20261211-093341-a846-map-f36`).
- `sdk/pass-s1`, `sdk/pass-s2`: SDK ledgers and transcripts of the full replay (S01-S10, S11-S21) with post-edit
  re-runs; `sdk/verify-rerun`: the independent re-run of S02, S03, S04, S10, S19, S20.
- `ui/`: Agent Canvas (OpenHands/OpenHands b3627e008a2b) on this SDK checkout, `F06.stop-resume` at desktop width:
  `running.png` (sleep 25 action in flight), `after-stop.png` (Stopped, Agent error row, play button),
  `resumed-finished.png` (rerun, reply `qa-slept`).

Keys: the CLI redacts each run's own keys and the DeepSeek key. Session keys of nested runs that recipes started
(already stopped, loopback-only) appeared in 16 files and were replaced with `<redacted>`. Every file was then scanned
for the pass's session keys, secret keys and the DeepSeek key; the only key-like values left are fixed QA values
(`qa-f…`) that the public map recipes write literally, and JWTs signed by throwaway test keys that expired during the pass.
