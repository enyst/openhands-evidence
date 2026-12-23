# Map maintenance 2026-12-23: daily delta pass

OpenHands/software-agent-sdk, TARGET `main@030faaab061e94cdffc3e9bd3d501580eb1ca156`. BASE for both maps: `63e73d8d4e7512a898eae1ade6e19fb66251e717`.
Run at 2026-12-23 08:20 UTC by an AI agent helping Engel Nyst (@enyst). Model for recipes: DeepSeek flash (`DEEPSEEK_API_KEY`). Machine: Linux, 4 cores, no Docker, no code-server, node 22/24, Chromium, network. Subreaper: a `prctl(PR_SET_CHILD_SUBREAPER)` wrapper equivalent to `tini -s --`.

## PR-intent ledger (BASE..TARGET, resolved through the commits/{sha}/pulls API)

| Commit / PR | Changed product paths | Families | Intent | Runtime |
|---|---|---|---|---|
| 030faaa #7729 claude-agent-acp 0.99.1 → 0.119.2 | `acp_install_catalog.py`, TS `acp-providers.json` | F23 (newly owned), F34, F09; S19, S21 | documented | F23 pass; S21.handshake-live pass on 0.119.2; **F09.acp-model-live-unknown regressed: 500 instead of 400 (#7741)**; Canvas follow-up OpenHands/OpenHands#21023 |
| f766ac4 #7694 tool batch's results stay together when a user message lands inside it | `event/base.py` | F06, F08; S05 | documented | new `F08.confirm-message-while-waiting` passes on TARGET, fails on BASE (roles `[..., assistant, user, tool]`); SDK side not driven (S05 shard blocked) |
| 416932c #4334 ACP close() mid-prompt aborts at once | `acp_agent.py` | F09; S21 | documented | new `S21.close-mid-prompt` passes on TARGET (0.01 s), fails on BASE (3.5 s back-off, AttributeError); server side not observable (conversation is gone) |
| ef93222 #7700 resumed tool call sent with its result after navigating back | `agent.py`, `state.py` | F10; S04, S01 | documented | new `F10.navigate-resume-pending` passes on TARGET, fails on BASE (orphan tool result) |
| 0996aea #7712 /goal status on the conversation state | `event_service.py`, `state.py` | F05–F12, F31, F40; S04, S05 | documented | F11 all pass; new `F11.goal-snapshot`, `F11.goal-legacy-adopt` (v1.73.1 → TARGET upgrade) pass; Canvas F05.slash-goal pass (screenshots in ui/) |
| 92af93a #7682 previous map PR | skills only | n/a | documented | n/a |
| #7696 google-cloud-aiplatform 2.12.0 | `openhands-sdk/pyproject.toml` | none: package metadata (vertex extra pin), no agent-facing behavior | documented | `uv sync --dev` ok |
| #7697/#7699/#7698/#7679 TS dev deps, @openrouter/sdk 1.5.221 | `clients/typescript/package-lock.json` | F34 (now owns the lockfile) | documented | F34 44/44 pass; clean copy: build, lint, format, 695 tests pass |
| #7695 create-github-app-token, #7678 sail | CI / tooling | none | documented | n/a |

## Issue triage
- Closed since BASE and linked from a map: none.
- Open `bug` issues opened since BASE naming mapped features: #7715 (reproduced on both surfaces: S13 program and F08 recipe; pre-existing on BASE; fix PR #7733 open), #7686 (reproduced through the server, pre-existing on BASE; fix PRs #7687, #7689 open).
- New: #7741 (regression from #7729, F09.acp-model-live-unknown).

## Blocked
- SDK families S01, S04, S05, S07, S10: the shard agent was stopped twice by an API safeguard (false "reasoning extraction" flag) before it ran anything; not retried a third time. The SDK baseline does not move.
- Docker: F12.docker-runtime, F12.docker-startup-timeout, F31.storage-retention. Case-insensitive filesystem: S19.profile-store-case-variant, F21.save-case-variant. Codex login: F09.acp-effort-codex. Anthropic key: S21.live-turn.

## Files
- `agent-server-report.md`: `control-agent-server evidence report` over every recorded run of the pass.
- `sdk-report.md`: `sdk-map report` over every SDK run.
- `runs/<run>/evidence/`: the saved exchanges and map-run outputs of each recorded run (no `private/`).
- `ui/`: Agent Canvas screenshots (F05.slash-goal on agent-server main@030faaa).
