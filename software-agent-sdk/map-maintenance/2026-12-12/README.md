# Map maintenance pass, 2026-12-12 (delta)

Range: main@943ad3798485..e23ef9f7418e (12 commits). Both maps of OpenHands/software-agent-sdk.

- `agent-server-report.md`: `control-agent-server evidence report` over every run of the pass (26 families replayed with `map run --fresh --record`, the independent re-runs of the 7 edited families, and the F16 fix proof: 2 xfail runs on BASE, 2 xpass runs on TARGET).
- `sdk-report.md`: `sdk-map report` over the SDK runs (S02, S03, S11, S18, S20 replays, independent re-runs of S01, S02, S03, S06, S13, S18, S20).
- `agent-server/<run>/`: the ledger of each run. The edited families' independent runs and the F16 proof runs also include the saved exchanges and `map-run/` transcripts.
- `sdk/<run>/`: the ledger and transcripts of each SDK run (`lane-*` are the daily replays, `verify-*` the independent re-runs).

Secrets were redacted before publishing: session keys of nested loopback runs that the server sends to the webhook and trajectory sinks.
