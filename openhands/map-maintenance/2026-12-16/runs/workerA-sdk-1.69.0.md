# Verification ledger — run 2026-12-16T0904-31b15c

Revision `899db5ffb2125a7e663ed731e271c4c8aacfeb81`, local mode, Agent Server 1.69.0, base http://127.0.0.1:18850.

Checks: 1 — pass 0, fail 0, blocked 1, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F13 | 0 | 0 | 1 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F13.available-llms | Issue #20719 on --sdk-version 1.69.0: /agents | user on Agent Server 1.69.0 can save an OpenHands profile with available_llm_profile_refs → every page shows the backend gate: Manage backends 'Local v1.69.0 Disconnected - Agent Canvas requires agent-server 1.70.0 or newer; this backend is running 1.69.0. Please upgrade the agent-server backend.' (onboarding first shows 'Check your backend' Disconnected). Arrange-level API POST /api/agent-profiles/QA_169 with available_llm_profile_refs on 1.69.0 answers 201 (field exists in SDK since v1.67.0; absent in v1.66.0) | blocked | UI save unreachable on 1.69.0: UI minimum is 1.70.0. The 422 extra_forbidden in #20719 needs an Agent Server older than 1.67.0 | `evidence/F13.available-llms/sdk-1690-gate-after-skip.png` `evidence/F13.available-llms/sdk-1690-gate.png` |
