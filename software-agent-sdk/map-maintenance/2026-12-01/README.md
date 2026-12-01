# Daily feature-map pass, 2026-12-01

AI-generated on Engel Nyst's behalf (verify-agent-server and verify-sdk daily delta pass).
Range: main@f57204b8af4e..7b954a3e9f27 (OpenHands/software-agent-sdk), PRs #7161, #6849, #6435, #7143, #7196, #7197.
Environment: no DEEPSEEK_API_KEY (live recipes used the eval LiteLLM proxy), no Docker, 4 CPUs / 16 GB shared by six shards (some first-run fails were load or OOM, and all of them passed on re-run).

- `agent-server-report.md`: `control-agent-server evidence report --runs` over every map run of the pass. It lists every attempt, including first-run failures that a later fresh run superseded.
- `sdk-report.md`: `sdk-map report --runs` over every SDK run of the pass.
- `agent-server/<run>/`: saved exchanges and map-run transcripts for the edited and new bullets, from the independent re-run:
  - `...-map-f05`: F05.pause-during-startup (new)
  - `...-map-f10`: F10.condense-pending-action (#7160 fixed)
  - `...-map-f18`: whole F18 family, 39/39 (corrupted-files, settings-unreadable-vs-missing, secret-key-rotation)
  - `...-map-f21`: F21.corrupt-settings-fail-closed (new)
  - `...-f22-manual`: F22.corrupt-settings-reads (new), with a stand-in deepseek-pro profile
  - `...-map-f30`: F30.corrupt-settings-409 (new)
  - `...-map-f39`: F39.tool
  - `...-map-f09`: F09 preconditions blocked without DEEPSEEK_API_KEY
  - `...-as1-startup-pause` (TARGET) and `...-as1-startup-pause-base` (BASE f57204b8): the probe behind F05.pause-during-startup. On TARGET the pause holds with 0 model calls; on BASE the run finishes after the pause.
- `sdk/verify-S04`, `sdk/verify-S06`: S04.pause-during-startup, S06.condense-pending-action and S06.manual-condense, re-run independently.
- `ui/`: the Agent Canvas UI check (see its README).
