# Verification ledger — run 2026-12-16T0918-870577

Revision `899db5ffb2125a7e663ed731e271c4c8aacfeb81`, local mode, Agent Server 1.71.1, base http://127.0.0.1:18860.

Checks: 3 — pass 3, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F03 | 3 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F03.composer-blocked-without-llm | Home composer without LLM | Send disabled, Enter creates nothing → submit enabled=false; Enter kept / ; conversations search items [] | pass |  | `evidence/F03.composer-blocked-without-llm/blocked.png` |
| F03.draft-persistence | Home draft reload (no-LLM run) | draft survives reload in sessionStorage oh:home-prompt-draft → 'QA no llm' after reload; session key present | pass |  | `evidence/F03.composer-blocked-without-llm/blocked.png` |
| F03.llm-not-configured-banner | fresh run Home, no LLM | alert banner copy + Set up LLM -> /agents; gone once LLM set → copy exact; action -> /agents; phone inside viewport; picker 'Agent Profile: default', no effort label; after llm preset banner count 0 | pass |  | `evidence/F03.llm-not-configured-banner/banner.png` |
