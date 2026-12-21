# Verification ledger — run 2026-12-21T0901-a2782b

Revision `1c1d84fd99d6b84a45ebad15c2d7c48a44201b72`, local mode, Agent Server 1.73.1, base http://127.0.0.1:19320.

Checks: 4 — pass 2, fail 1, blocked 1, not-run 0, xfail 0, xpass 0. Families: 3.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F06 | 2 | 0 | 0 | 0 | 0 | 0 |
| F26 | 0 | 1 | 0 | 0 | 0 | 0 |
| F29 | 0 | 0 | 1 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F26.automation-startup-failure | #20947: run launched with pinned automation 2.1.0 (DB alembic 052), stopped, restarted same state with OH_AUTOMATION_VERSION=1.40.0 (edited run's private launcher-env.json; control-openhands restart) | launcher detects DB revision ahead of resolved automation and fails with an actionable message naming both versions and OH_AUTOMATION_VERSION / DB reset remedies → log: '[automation] Using PyPI (1.40.0)', 'Failed to apply database migrations: Can't locate revision identified by '052'', 'Application startup failed. Exiting.', '[automation] Exited with code 3', '✗ The automation backend exited during startup (code 3). Its [automation] log lines show why.', then all services stopped; restart: 'The launcher exited before the stack became ready.'. During the ~12 s startup window /automations showed 'Automations Unavailable' and /api/automation/v1/health via ingress answered 502; after teardown ingress 19320 and all run ports refuse connections (no leftover 502 listener on Linux). No version/DB mismatch check exists in scripts/dev-with-automation.mjs. | fail |  | `evidence/F26.automation-startup-failure/during-startup-2.png` `evidence/F26.automation-startup-failure/page-after-teardown.png` |
| F29.tool-cards | #20950: ACP (Claude Code or Codex) conversation whose Read tool returns an image content block | image content block in ACPToolCallEvent.content renders as an inline preview with lightbox → Blocked: no ACP credential provided to this pass (CODEX_AUTH_JSON unset, ANTHROPIC_API_KEY/CLAUDE_CODE_OAUTH_TOKEN unset; no ~/.codex/auth.json). Code read: getACPDisplayBlocks (src/components/conversation-events/chat/event-content-helpers/get-acp-tool-call-content.ts:121-147) handles only 'diff' and 'content' blocks whose inner type is 'text' or 'resource'; inner type 'image' yields no block (doc comment :118-119 says non-text media are skipped), so image output cannot render on current main. | blocked |  |  |
| F06.error-events | #20948: LLM profile openai/test, base URL http://127.0.0.1:19391/v1 and :19393/v1 (local server: every request -> HTTP 403 text/html Cloudflare 'Attention Required! \| Cloudflare' / 'Sorry, you have been blocked' page; :19393 body also contains 'Error 1020 - Access denied'); conversation start + second message with conversation open | HTML/403 gateway block is not reported as LLMAuthenticationError / 'invalid or expired key' → Did not reproduce on agent-server/SDK 1.73.1: ConversationErrorEvent code 'APIError', detail 'litellm.APIError: APIError: OpenAIException - <!DOCTYPE html>...', classification {kind: transient, retryable: true, user_action: retry}; banner shows the raw litellm text with View More/Copy/Close; composer 'Error'. (SDK classifier: litellm.APIError is not litellm.exceptions.OpenAIError, so the 'access denied' text pattern is not consulted.) | pass |  | `evidence/F06.error-events/cf403-html-banner-live.png` `evidence/F06.error-events/cf403-html-banner.png` |
| F06.error-events | #20948 control: same profile shape, base URL :19392/v1 answering HTTP 401 application/json {"error":{"message":"Invalid API key"}} | genuine 401 -> LLMAuthenticationError friendly banner → ConversationErrorEvent code LLMAuthenticationError, detail 'Your LLM API key appears to be invalid or has expired.', classification {kind: auth, retryable: false, user_action: settings}; banner text 'Your LLM API key appears to be invalid or has expired.' | pass |  | `evidence/F06.error-events/json401-control-banner.png` |
