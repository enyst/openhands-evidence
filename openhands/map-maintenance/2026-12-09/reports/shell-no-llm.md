# Verification ledger — run 2026-12-09T0910-105a12

Revision `930e9feec643ab95868c8ebc5ac8abd2c5bf0f75`, local mode, Agent Server 1.67.0, base http://127.0.0.1:18850.

Checks: 5 — pass 3, fail 1, blocked 1, not-run 0, xfail 0, xpass 0. Families: 2.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F03 | 3 | 0 | 1 | 0 | 0 | 0 |
| F06 | 0 | 1 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F06.llm-not-configured-banner | fresh no-LLM run: New thread -> No workspace | conversation opens with banner (Set up LLM -> /agents) → no conversation: POST /api/conversations 422, toast LLM profile 'default' not found; banner on /conversations, its action -> /agents | fail | Known failure #18999 (open) reproduced 2026-12-09 | `evidence/F06.llm-not-configured-banner/no-workspace-attempt.png` |
| F03.feedback | Feedback dialog positive path | Feedback button and dialog → not shown in this build | blocked | needs a build with VITE_POSTHOG_SURVEY_ID set (restart --rebuild would replace the shared checkout build other workers serve) | `evidence/F03.feedback/no-feedback-local-build.png` |
| F03.composer-blocked-without-llm | Home without LLM | Send disabled, Enter creates nothing; no profile pill → submit enabled false, URL stays /, search returns no items; chat-input-llm-profile count 0 | pass |  | `evidence/F03.llm-not-configured-banner/banner.png` |
| F03.feedback | Home at desktop 1440, local build without VITE_POSTHOG_SURVEY_ID | no Feedback button (shown only on a local, not cloud-locked backend in a build with a survey id) → role=button[name=Feedback][exact] count 0 | pass |  | `evidence/F03.feedback/no-feedback-local-build.png` |
| F03.llm-not-configured-banner | fresh run, onboard --skip, Home | role=alert banner, Set up LLM opens /agents, fits phone → banner text matches; phone bbox insideViewport true; home-llm-not-configured-action -> /agents | pass |  | `evidence/F03.llm-not-configured-banner/banner.png` |
