# software-agent-sdk map maintenance, 2026-12-20

Delta pass for main@e677905b39d15d3a112caa5f046aa98a39c72a1a (BASE bd0ca3b994fc672aa272062213d78c5bf0aa3b63, both maps).

- `agent-server-report.md`: `control-agent-server evidence report` over the F34 run, the F36 run and the independent F36 re-run (45 pass, 2 xfail).
- `F34/`: `map run --file F34 --fresh --record` summary (44/44 bullets pass) and its ledger. Range touched only `clients/typescript` dependency bumps (#7653, #7654, #7655).
- `F36/`: new bullet `F36.docker-runtime-coordinator` (known bug #7663). `conversation.json`: plain `POST /api/conversations` on a Docker-mode server without a daemon answers 502 `Could not create conversation container`. `project.json`: `POST /api/projects` with a coordinator on the same server answers 201 (host-local coordinator). `map-run-xfail.json` and `verifier-map-run-xfail.json`: the bullet's xfail on two fresh runs.

Paths in transcripts are scratch paths of the session that ran the pass; API keys shown are stub values.
