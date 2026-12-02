# Map maintenance 2026-12-02 (verify-agent-server + verify-sdk)

AI-generated on Engel Nyst's (@enyst) behalf by the daily map-maintenance automation.

- Checkout: OpenHands/software-agent-sdk main@514d7349156db350832a3aa40db3317525690423 (TARGET). Map edits replayed from the PR branch (TARGET + map commits).
- Ranges: agent-server map f57204b8..514d7349 (its baseline did not move yesterday); SDK map 7b954a3e..514d7349.
- Machine: no DEEPSEEK_API_KEY (live recipes went through the eval LiteLLM proxy, `litellm_proxy/deepseek-v4.1-flash`), no Docker, 4 CPUs. Bullets that assert the native `deepseek/deepseek-flash` id or a `deepseek-pro` profile fail here; they are key-gated, not product fails.

Files:
- `agent-server-report.md`: `control-agent-server evidence report --runs` over every agent-server run of the pass (F01 F03 F05 F08 F09 F10 F17 F18 F19 F21 F22 F30 F31 F32 F36 F37 F39 F40, plus the independent re-runs of F18/F31/F32 on the edited map). Evidence paths in it are local to the run machine.
- `sdk-report.md`: `sdk-map report --runs` over S01 S02 S03 S04 S06 S07 S08 S09 S10 S11 S13 S17 S20, plus independent re-runs of S04/S07/S20 on the edited map.
- `agent-server/F18.secret-key-any-value/`: saved exchanges, server launched with OH_SECRET_KEY = 64 `a`s (#7244): writes, Fernet tokens on disk decrypted by the SDK Cipher, plaintext read, reads after restart. Values are test dummies.
- `agent-server/F32.gateway-attribution/`: llm-stub request logs (#7175): `allowlisted.json` carries `x-openhands-root-session-id` and `x-openhands-tag-ticket/team` only; `not-listed.json` and `no-variable.json` carry no `x-openhands-*` header.
- `agent-server/F31.crash-parallel-tool-calls/`: #7221 (known bug, xfail): after `restart --hard` during a two-call batch, one AgentErrorEvent, for the first call only.
- `sdk/S20.gateway-attribution.log`, `sdk/S04.cipher-any-key.log`: passing transcripts. `sdk/S07.disabled-skills.log`: #7205 known failure (plugin skill kept when no project skills load).
- `ui/`: Agent Canvas (OpenHands main@6bb06af, Agent Canvas 1.47.0, pin agent-server 1.65.0) launched on this checkout with OH_SECRET_KEY = 64 `a`s: LLM profile with API key created, still set after reload and after a backend restart.
