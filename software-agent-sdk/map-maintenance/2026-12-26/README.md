# Feature-map maintenance, 2026-12-26 (daily delta pass)

This is an AI-generated record of a pass run on behalf of Engel Nyst (@enyst). The repository is OpenHands/software-agent-sdk, TARGET is main@a0ff958f9174a54133fcf6d9684913f7809cb5cf, and both maps had BASE 124beb3f214c2f249559138079352b855e1ee330 (8 commits).

- Agent-server map: `map owners` listed F34 (TS client, #7762 and the TS dependency bumps), with `openhands-agent-server/pyproject.toml` unowned (uvicorn 0.55.0 to 0.58.0, #7766). That bump changes only opt-in flags and shutdown edge cases (no `zttp`/`zuvloop`/`uvloop`/`httptools` in uv.lock, so `--http auto` stays on h11), so the transport families F01, F02, F06, F07 and F31 were driven as well. Each was replayed in full on its own fresh run.
- SDK map: `sdk-map owners` listed no family. The linked twins of the driven agent-server bullets (S04.run-full-disk, S04.send-message-id, S05.naive-stored-timestamp) were replayed. Open bug #7770 (filed since BASE, condenser) was reproduced and noted in S06.
- An independent agent re-ran each edited family live (F06, S06, S16).

## Files

- `agent-server-report.md`: `control-agent-server evidence report --runs <the pass's map runs and the independent F06 run>`. The one fail row is the first F06.send-message-id-run attempt, before its recipe fix; it passed three times after (two re-runs and the independent run). The xfail rows are known bugs (F06.send-non-user-role, F31.takeover-keeps-metadata). The blocked row is F31.storage-retention (needs Docker).
- `sdk-report.md`: `sdk-map report` over the twins, S06 (three runs) and S16. The 4 fails are S06 `Known failure` notes (#7550, #6957, #7489, #7770), each observed as documented.
- `agent-server/F06.send-message-id-run-first-fail*.json`: deepseek answered the refused-then-resent message with a `finish` action ("OK") instead of a `MessageEvent`, so the old check (three `MessageEvent`s) failed. No second run started: the promise held. The recipe now counts the agent's answer as one event of either kind.
- `agent-server/F06.send-message-id-run-rerun1.json`, `-independent.json`: the fixed recipe passing.
- `agent-server/F34.call-cancel-get-body-setup.json`: #7762's fix. The GET-with-body call rejects with the caller's reason.
- `sdk/S06.manual-condense-short-view-7770.log`: the new S06 bullet. `conversation.condense()` on an 8-event view with keep_first=4 records `summary_offset` 1 and leaves `[SystemPromptEvent, CondensationSummaryEvent]` (#7770).
- `sdk/S04.send-message-id.log`: the SDK twin of F06.send-message-id passing.
- `ui/target-F06.user-and-agent-messages.png`: Agent Canvas (OpenHands main 14d2b52) on this checkout's Agent Server (uvicorn 0.58.0). A conversation runs to `finished` over REST and WebSocket, and its user and agent bubbles render.

## PR-intent ledger (BASE..TARGET)

| PR | Kind | Maps | Intent | Runtime result |
|---|---|---|---|---|
| #7762 | TS client: abort during GET-with-body setup | F34 | documented (fixes #7761) | F34.call-cancel-get-body-setup passes; F34 49/49 |
| #7766 | uvicorn 0.55.0 to 0.58.0 | F01, F02, F06, F07, F31 | dependency | F01 13, F02 31, F07 28 pass; F06 and F31 pass except known bugs, the Docker-blocked row and one recipe fix |
| #7757, #7758, #7767 | TS client deps (ws, @openrouter/sdk) | F34 | dependency | F34 49/49 |
| #7755 | sail (dev only) | none | dependency | not product |
| #7554, #7763 | map docs | maps | documented | map-only |
