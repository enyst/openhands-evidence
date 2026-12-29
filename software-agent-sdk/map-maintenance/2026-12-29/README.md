# Map maintenance 2026-12-29 (main@de083aa)

Daily delta pass over both feature maps, BASE `29b3f1b`..TARGET `de083aa`. The range holds only #7802 (the previous map PR, map files only): `map owners` / `sdk-map owners` list no family and no unowned product path (`agent-server/owners.json`, `sdk/owners.json`). The work of this pass is the re-triage of the bug issues opened since the last pass: #7804, #7809, #7810, #7811, #7812.

## Files

- `sdk-report.md`: `sdk-map report` over the independent re-run of the two edited families, S11 and S14 (live blocks on, DeepSeek flash). Known failures count as `fail` (the report has no xfail column).
- `sdk/S11/`, `sdk/S14/`: that re-run's ledgers, run summaries and transcripts.
  - `sdk/S14/transcripts/S14-core-tools-13.log`: new bullet "Tabs in a command" (`S14.terminal-input-encoding`, #7804). tmux: `one_line_count` 10, recipe `only-file @echo made`, `make` exits 2 `missing separator`.
  - `sdk/S14/transcripts/S14-core-tools-14.log`: new bullet "`interrupt()` stops the running command" (`S14.terminal-interrupt`, #7812). tmux passes; subprocess: `worker_got_sigint` false, `worker_finished_anyway` true.
  - `sdk/S11/transcripts/S11-subagents-delegation-02.log`: new bullet "A resumed task that stops at its iteration limit" (`S11.task-errors`, #7811). Resumed text `Agent reached maximum iterations limit (1).\nPartial result:\nARCHIVE_ALPHA`; the fresh task reports the limit alone.
  - Every other fail matches its bullet's Known failure note (#7312, #6652, #6991, #6972, #7052, #7375, #6990).
- `sdk/S14-own-run/`: the first author's run of every `S14.terminal-input-encoding` bullet (`S14-core-tools-13.log` shows the subprocess half of the tabs bullet failing as the note says, since the independent run stops after tmux).
- `sdk/S11-examples-rerun/`: bullets 14 (example 41) and 16 (example 42) timed out at 600 s in the independent run. Re-run: 42 passes (474 s, provider HTTP 500 retries in the log), 41 times out again, and a third run of 41 (`example-41-third-run.json`) passes in 38 s. Live-model stalls, not product behavior; no map change.
- `agent-server/`: `map check`, `map coverage` (255 routes, all owned and driven) and owners output. No agent-server family was affected; nothing driven.

## Triage

- #7804 (tabs): reproduced on both backends; fix PR #7803 already open. New S14 bullet, Known failure.
- #7809: duplicate of #7675 (RouterLLM keys stay encrypted), already carried by `S03.router-cipher-resume` / `F09.model-router-restart-turn`; comment posted.
- #7810 (agent-server teardown on cancellation / write failure): not reachable by an HTTP consumer without fault injection (asyncio cancellation inside startup, a failing `atomic_write_text`; this machine runs as root, so permission faults cannot be staged). Not mapped.
- #7811 (resumed task partial result): reproduced; fix PR #7814. New S11 bullet, Known failure.
- #7812 (interrupt on subprocess backend): reproduced on Linux too (the issue says macOS); fix PR #7815. New sub-feature `S14.terminal-interrupt`, Known failure.
