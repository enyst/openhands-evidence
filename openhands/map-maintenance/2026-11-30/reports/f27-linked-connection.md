# Verification ledger — run 2026-11-30T0955-df4bfa

Revision `a127ca2e402d0b73a9c0ea9375586e7ec5f09c8b`, local mode, Agent Server 1.65.0, base http://127.0.0.1:18800.

Checks: 1 — pass 1, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F27 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F27.launch-child | qa-worker subagent (model: deepseek-flash) on a profile linked to provider connection QA_conn | task observation PONG, reply PONG, no Authentication Fails → task observation PONG, agent reply PONG; deepseek-flash has base_url null and provider_connection_id set, so the eval proxy was reached through QA_conn (litellm_proxy + base URL); task:task_00000001 usage on litellm_proxy/deepseek-v4-flash | pass | connection is litellm_proxy on the eval LLM proxy instead of DeepSeek; qa-worker.md also has a description line | `evidence/F27.launch-child/qa-worker-linked-pong.png` |
