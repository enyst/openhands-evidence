# software-agent-sdk map maintenance, 2026-12-21 (delta pass)

Range for both maps: `e677905b39d15d3a112caa5f046aa98a39c72a1a..63e73d8d4e7512a898eae1ade6e19fb66251e717` (3 commits).
Machine: git, tmux, node 22, uvx, chromium, network, DeepSeek key available; no Docker, no code-server.

## PR-intent ledger
| PR | What | Map effect |
|---|---|---|
| #7672 | previous map-maintenance PR | none (map docs only) |
| #7666 | `@openrouter/sdk` 1.5.214 → 1.5.218 in `clients/typescript/package-lock.json` | unowned lockfile of F34; F34 replayed fresh with 1.5.218 installed: 44/44 bullets pass |
| #7665 | `pytest-xdist` 3.8.0 → 3.9.0 (dev dependency) | none: test runner only, no product path |

`map owners`: no family owns a changed path; one unowned path (`clients/typescript/package-lock.json`, mapped to F34 as its lockfile). `sdk-map owners`: no family; the lockfile is TypeScript, not the Python SDK.

## Second half (issues)
No issue linked from either map closed since BASE. Open bug reports filed since BASE that name mapped SDK features, reproduced and noted as known failures (each reproduced by two agents on fresh runs; fix PRs by others are open):
- #7676 → `S02.timeouts` (fix PR #7677). `S02/S02.timeouts-zero-*.log`: with `timeout=0`, `acompletion` raises "LLM hard timeout after 0 seconds", `completion` "Connection error", and `stream_idle_timeout=0` fails "stream idle timeout after 0 seconds"; `None` succeeds.
- #7675 / #7466 → new `S03.router-cipher-resume` (fix PRs #7680, #7468). `S03/*.log`: after reopening a cipher-backed router conversation both route keys are Fernet tokens and the second turn's bearer is not the plaintext key (`authorization_is_plain: [true, false]`); `Agent.model_validate` with the cipher context leaves them encrypted while a plain-LLM control decrypts.
- #7671 → new `S21.remote-tool-call-merge` (fix PR #7673). `S21/*.log`: `reconcile()` with a 503 on page 2 turns completed/"42" and failed/"boom" into in_progress/null.
The verifier also ran the S02 and S03 recipes against the #7677, #7680 and #7468 patches: all checks pass there.
#7663 was handled by the 2026-12-20 pass (F36).

## Linked pairs
None of the touched bullets has a twin. Closest agent-server neighbour of `S03.router-cipher-resume` is `F09.model-router-restart` (routes survive a restart; keys and a post-restart turn not checked).

## UI
None: Canvas pins the published `@openhands/typescript-client` 1.73.1 and does not use `OpenRouterLLM`, so nothing in range is UI-visible.

## Files
- `agent-server-report.md`, `F34/`: the F34 fresh replay.
- `sdk-report.md`, `*-ledger.jsonl`: S02, S03 and S21 runs (first run and independent verifier). All SDK fail rows are documented known failures (#7676, #7675/#7466, #7671, #7606, #6695, #7480, #5639, #6809).
