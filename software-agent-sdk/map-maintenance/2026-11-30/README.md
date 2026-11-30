# software-agent-sdk map maintenance, 2026-11-30 (delta pass)

Range for both maps: `main@cf8158bc25f5` (BASE) .. `main@f57204b8af4e` (TARGET, Release v1.65.0 #7194).
Machine: no `DEEPSEEK_API_KEY`, only a LiteLLM proxy serving `deepseek-v4.1-flash` (`LLM_BASE_URL`/`LLM_API_KEY`; its host is redacted as `<llm-proxy-host>`). Recipes that read `$DEEPSEEK_API_KEY` or assert the native `deepseek/deepseek-flash` model fail here for that reason only (F09, F23, F31, F34, the SDK integration-runner blocks, `S02.error-mapping`), as in earlier passes. No Docker (F12 Docker bullets blocked). Scratch paths are shown as `<scratch>`.

## Files

- `agent-server-report.md`: `control-agent-server evidence report` over every agent-server run of the pass (F05, F06, F07, F08, F09, F10, F11, F12, F23, F31, F34, F40, the F07 re-runs, the F08 restart probe).
- `sdk-report.md`: `sdk-map report` over S01 (`--only S01.response-dispatch`), S02, S11, S20.
- `agent-server/fails/`: the map-run transcript of every failing agent-server bullet (all are the key gap above or F07's known #6745).
- `agent-server/F08/`: `F08.secrets-profile-scope` (#7191). `map-run-secrets-profile-scope.json` is the bullet passing on TARGET; `saved-profile-unchanged.json` shows the saved Agent Profile still `["QA_F08_ALLOWED"]` after the runtime grant; `after-restart.json` shows, after a save and a restart, both secrets still `StaticSecret` and the launched-profile snapshot `["QA_F08_ALLOWED", "QA_F08_OTHER"]`.
- `agent-server/F07-base/`: `F07.error-frame` on BASE: an `error` frame arrives before `sync`, the same order as on TARGET (known bug #6745, not a regression).
- `sdk-transcripts/`: S02 bullet 10 (`S02.model-features`, hyphenated `deepseek-v4-1-flash*` ids now vision-capable: #7183 fixed by #7184), S02 known failures (#6695, #6691, #6657) and the proxy-only `S02.error-mapping`, S11 known failures (#6990, #6655, #6999), S01 `response-dispatch`.
- `sdk-s01-dsml/dsml-content-reply.txt`: the S01 Gotcha for #7124 (closed as not planned) re-driven: a DSML tool-call block in `content` finishes the run with 0 `ActionEvent`s and the file is never created.
- `i7193/`: issue #7193's one-shot `save_to_dir` failure script and its output on TARGET (same as the issue reports).
- `ui/`: Agent Canvas (OpenHands main 02f5e03, agent server from the SDK checkout at TARGET, pin 1.65.0), Canvas feature `F14.agent-request` in a conversation launched from an agent profile whose `secret_refs` is `["QA_UI_ALLOWED"]`: `scoped-profile-card.png` the request card for `QA_UI_GRANT`; `scoped-profile-granted-true.png` after Add secret, the command comparing `QA_UI_GRANT` with the entered value prints `True` (#7191). The conversation's launched profile snapshot became `["QA_UI_ALLOWED", "QA_UI_GRANT"]` and the saved profile stayed `["QA_UI_ALLOWED"]`.
- `independent/`: an independent agent's re-run of every edited family with the edited maps (F08 24 pass/3 xfail; F26 28 pass; S01, S02, S08).
