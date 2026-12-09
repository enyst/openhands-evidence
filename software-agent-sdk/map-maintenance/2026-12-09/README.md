# software-agent-sdk feature-map maintenance, 2026-12-09

Daily pass over both feature maps at TARGET main@9bab95ec68656eb0601771cb2aad18df17ad46c9.
- Agent-server map (verify-agent-server): BASE f57204b8af4e (2026-11-30).
- SDK map (verify-sdk): BASE 514d7349156d (2026-12-02).

Nearly every family was affected (38 of 40 agent-server families, 20 of 21 SDK families), so this pass is a full replay with a DeepSeek key (deepseek-flash).

- `agent-server-report.md`: `control-agent-server evidence report` over every run of the pass. It keeps each run's own row, so failures from before an edit stay listed next to the passing run after it. Paths in it are local to the pass machine; the run directories below hold the copied evidence.
- `sdk-report.md`: `sdk-map report` over every SDK run of the pass.
- `runs/<run>/evidence/`: saved exchanges, WebSocket captures and `map-run` transcripts (with `ledger.jsonl`) from the final runs of the agent-server families this pass edited:
  - the independent re-run of every edited family: F02, F04, F05, F06, F07, F18, F20, F21, F27, F31, F34, F36;
  - targeted re-runs: F02 default-bind and keys, F06 send-during-tool-call, F07 error-non-json, F31 restart recovery and tmux sockets.
- `sdk/<dir>/`: SDK ledgers and transcripts.
  - `pass*`: the full replay of S01 to S21.
  - `newbullets/*`: the new and edited bullets, each run twice.
  - `verify-rerun`: the independent re-run of S03, S04, S06 and S19.
  - `rerun-s06`, `rerun-s21-3`: targeted re-runs.
- `ui/`: the Agent Canvas UI check (see `ui/README.md`).

Keys: the CLI redacts the run keys and `$DEEPSEEK_API_KEY`. Every file here was scanned for the pass's session keys, secret keys and the DeepSeek key; the only key-like values are fixed QA keys (`qa-f…`) that the public map recipes write literally.
