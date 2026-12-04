# Map maintenance 2026-12-04 (verify-agent-server + verify-sdk)

AI-generated on Engel Nyst's (@enyst) behalf by the daily map-maintenance automation.

- Checkout: OpenHands/software-agent-sdk main@083399c021bb5f50f06d3383b149ed676a71a025 (TARGET); map edits re-run from the PR branch (TARGET + map commits, 8c6bb104).
- Ranges: agent-server map f57204b8..083399c0 (baseline not moved on 12-01/12-02); SDK map 514d7349..083399c0.
- Machine: no DEEPSEEK_API_KEY; the eval LiteLLM proxy answered 503 "no available server" from about 08:28 UTC until at least 09:39 UTC, so every model-backed recipe failed in its Preconditions (`llm preset deepseek` could not validate a profile). Those rows are blocked by the environment, not product results. No Docker.

Files:
- `agent-server-report.md`: `control-agent-server evidence report --runs` over every agent-server run of the pass (F01 F03 F04 F05 F09 F17 F18 F21 F25 F26 F30 F31 F32 F37 F40 F41). Evidence paths in it are local to the run machine (`<scratch>`).
- `sdk-report.md`: `sdk-map report --runs` over S08 and S19 (pre-edit map), the authoring runs of S08/S14/S19 and the independent re-runs on the edited map.
- `agent-server/F41-author/`, `agent-server/F41-rerun/`: new `/api/marketplaces` family (#7225), all 17 bullets, two fresh runs (authoring agent, then independent re-run): saved exchanges per sub-feature and the map-run transcripts. Fixture marketplaces are local git repositories; no real credentials.
- `agent-server/F21-rerun-only/`: `F21.sandbox-grouping-strategy` (#7249) and the adjusted `F21.ts-payload-types`, independent re-run.
- `sdk/rerun-S08/`, `sdk/rerun-S19/`, `sdk/rerun-S14/`: independent re-runs of the new SDK bullets: S08.marketplace-catalog(-kinds) (#7224), S08.strict-fetch (pass) and its #7260 known failure (bullet 18: pinned ref + HTTP 502 -> `ref_not_found`/422), S19.profile-sandbox-grouping (#7249), S14.grep known failure #7257 (bullet 18: file path -> "is not a valid directory"). `sdk/agentB-*`: the authoring runs. `sdk/S08`, `sdk/S19`: full replays of the pre-edit families (live bullets failed on the proxy outage).
