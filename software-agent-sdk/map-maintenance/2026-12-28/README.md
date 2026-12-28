# software-agent-sdk map maintenance, 2026-12-28

Daily delta pass over both feature maps (verify-agent-server, verify-sdk).
BASE `4e5990987e4d` (both maps), TARGET `29b3f1b7f596` (main). Checkout under test: TARGET plus this pass's uncommitted map edits.

## PR-intent ledger

| PR | Intent | Families driven | Result |
|---|---|---|---|
| #7782 chore(deps): bump ws from 8.23.3 to 8.23.4 in /clients/typescript | documented (dependabot lockfile bump) | agent-server F34 (whole family, fresh run) | 49/49 bullets pass on ws 8.23.4, including both event-stream reconnect bullets that use the `ws` package |
| #7774 docs(verify): map maintenance 2026-12-27 | the previous pass's map PR (no product change) | none | n/a |

## Open bug issues opened since BASE, re-triaged

- #7798, #7786 (and #7734, filed earlier): RouterLLM routes keep their Fernet-encrypted `api_key` after a conversation is reloaded. Same defect as #7675/#7466 (already `S03.router-cipher-resume`, Known failure). The server surface was unmapped: new `F09.model-router-restart-turn` (known bug #7734), linked to `S03.router-cipher-resume` as twins. Both twins fail the same way, so they agree.
- #7790: critic refinement budget is per conversation, not per request. New `S12.refinement-per-request`, Known failure.
- #7785: token condensation can forget the newest unanswered user message. New `S06.keeps-new-user-message`, Known failure.
- #7795 (rootless Docker UID/GID): blocked, no Docker daemon on this machine.
- #7794 (BYOR key 403 from the hosted LLM proxy policy): not an SDK or Agent Server behavior (hosted proxy service), not mapped.

## Files

- `agent-server-report.md`, `sdk-report.md`: rendered reports over every run of the pass (local paths are from the run machine).
- `agent-server/F34-map-run-summary.json`: `map run --file F34 --fresh --record` summary, 49 bullets pass.
- `agent-server/F09.model-router-restart-turn-xfail-7734*.json`: new `F09.model-router-restart-turn`, xfail (first run and independent re-run): after `control-agent-server restart`, the turn on the pinned `flash` route ends in `error`.
- `agent-server/F09.model-router-restart-turn-errors.json`: saved exchange, the one `ConversationErrorEvent` `LLMAuthenticationError`.
- `sdk/S03.router-cipher-resume*.log`: the SDK twin, still the documented Known failure (reopened routes keep 120-char Fernet keys; `authorization_is_plain` `[true, false]`).
- `sdk/S12.refinement-per-request*.log`: second request gets 0 follow-ups (`second.finish_scores` `[0.2]`, counter still 3).
- `sdk/S06.keeps-new-user-message*.log`: the new message is forgotten (`forgets_new_message` true) and the next agent request carries neither marker.

## UI check

None: no UI-visible change in range. The ws bump only changes `clients/typescript/package-lock.json`; Agent Canvas pins the published `@openhands/typescript-client` 1.73.1 and its own `ws`.
