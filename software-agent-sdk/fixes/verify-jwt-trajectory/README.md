# verify-agent-server: JWT verbs and a trajectory receiver fixture

AI-generated on behalf of Engel Nyst (@enyst).

Evidence for the OpenHands/software-agent-sdk PR that adds `control-agent-server jwt key|token|public`,
`launch/restart --jwt-key`, `api/ws --jwt` and `fixture trajectory-sink`, and moves the F02, F03, F16, F29,
F30 and F32 recipes onto them. Source: main@9f3f204 plus the PR's commits, 2026-12-11, deepseek-flash.

Each family was replayed in full on a fresh run (`control-agent-server map run --file Fnn --fresh --record --keep-going`):

- `runs/20261211-171912-25fb-map-f02/`: F02, 29 pass, 0 fail, 0 xfail, 0 xpass, 0 blocked.
- `runs/20261211-173458-cd67-map-f03/`: F03, 29 pass, 0 fail, 1 xfail, 0 xpass, 0 blocked.
- `runs/20261211-171912-a1c3-map-f16/`: F16, 24 pass, 0 fail, 1 xfail, 1 xpass, 4 blocked.
- `runs/20261211-172138-b7ce-map-f29/`: F29, 31 pass, 0 fail, 0 xfail, 0 xpass, 0 blocked.
- `runs/20261211-172239-4bcf-map-f30/`: F30, 36 pass, 0 fail, 1 xfail, 0 xpass, 0 blocked.
- `runs/20261211-173458-aadd-map-f32/`: F32, 33 pass, 0 fail, 0 xfail, 0 xpass, 0 blocked.

- `report.md`: `control-agent-server evidence report` over those six runs.

The xfails are existing known bugs (F03.init-delivered-cors-origins, F16.docker-root-cookie, F30.chat-reuse-concurrent).
The one xpass is F16.vscode-resource-empty-tkn: #6803 was fixed on main by #6804, so its known-bug marking is now stale;
the daily map pass drops it. It is unrelated to this change.

Every file was scanned for the DeepSeek key, every run's session and secret keys (child runs included), every minted
JWT and every JWT private key of the pass: none is present.
