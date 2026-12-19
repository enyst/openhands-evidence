# Daily map maintenance pass, 2026-12-19 (delta)

Range for both maps: BASE `4193e0421bc7cc2de24375888e46ff2985fbf751` .. TARGET `bd0ca3b994fc672aa272062213d78c5bf0aa3b63` (main).
Machine: git, tmux, node, uvx, chromium, network, DeepSeek key available; no Docker daemon, no code-server.
Model: deepseek-flash for every model-backed recipe.

## PR-intent ledger (BASE..TARGET)

| Commit | PR | Product effect | Families |
|---|---|---|---|
| d397906 | #7410 feat: record tool approvals and rejections in conversation history | new `ConfirmationDecisionEvent`; `respond_to_confirmation` on LocalConversation/RemoteConversation; server records decisions on `events/respond_to_confirmation`; TS client types | F08, F33, F34 (+ every family owning `event_service.py`); S13, S05 |
| db248eb | #7648 docs(verify): map maintenance 2026-12-18 | map only | none |
| 929eff2 | #7643 bump sail 0.23.0 -> 0.24.0 | dev dependency only | none |
| cd3bb2e | #7642 bump peter-evans/create-pull-request | CI workflow only | none |
| c67dc1f, cd7c4d4, bd0ca3b | #7644, #7646, #7645 TS client dev/dependency bumps | TS client lockfile | F34 (replayed) |

Intent of #7410: documented (PR body and docstrings). One documented surface difference: `LocalConversation.reject_pending_actions` records no decision while `RemoteConversation.reject_pending_actions` does (`KNOWN_DIVERGENCES` in `tests/cross/test_conversation_parity.py`); both maps state it and each side's recipe asserts it.

## Unowned product paths (agent-server map)

- `clients/typescript/package-lock.json`: TS client lockfile; covered by replaying F34.
- `openhands-sdk/openhands/sdk/conversation/base.py`, `openhands-sdk/openhands/sdk/conversation/visualizer/default.py`: in-process SDK code owned by S04/S13/S20 in the SDK map; the remote surface of `respond_to_confirmation` is F33.

## Closed-issue and new-bug triage

- No issue linked from either map closed since BASE. (#6990, #6992, #6993, linked from S11/S09 known failures, were closed as not planned on 2026-12-16, before BASE; the behavior still reproduces today.)
- No open `bug` issue was opened since BASE.

## Results

All failing rows are documented known failures whose issues are open (SDK: #7002, #6907, #7598, #7499, #7480, #5639, #7550, #6957, #7489, #7205, #6248, #6992, #6647, #6993, #7302, #6966, #6990, #6766, #7517). No new product bug.
See `agent-server-report.md` and `sdk-report.md`.

## Seam check for #7410

LocalConversation, the agent server (REST, WebSocket, restart) and RemoteConversation agree on approve, reject, duplicate/no-pending answers, ordinary runs and reload. Once (1 of 9 remote runs), `RemoteConversation.state.execution_status` still read `waiting_for_confirmation` right after `reject_pending_actions()` returned, while the decision and rejection events were already in `state.events`; it did not reproduce in 8 later runs, so it is not filed. The recipe polls the status for up to 10 s.

## UI check (Agent Canvas, OpenHands main 4e5ed2c9, Agent Server from this checkout)

Canvas renders approve, reject and reload correctly with the new event (0 page/app errors); it does not show the decision (it drops unknown kinds in `shouldRenderEvent`); it pins Agent Server / TS client 1.73.1, which predates #7410. Screenshots in `ui/`.

## Evidence redaction

One transcript of the unchanged bullet `F34.version-gate-old` contained the local session key of a nested, already-stopped server; it is replaced with `<redacted>`.
