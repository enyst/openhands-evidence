# Verification ledger — run 2026-12-21T0912-5ded0b

Revision `1c1d84fd99d6b84a45ebad15c2d7c48a44201b72`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18800.

Checks: 13 — pass 8, fail 0, blocked 5, not-run 0, xfail 0, xpass 0. Families: 4.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F06 | 2 | 0 | 0 | 0 | 0 | 0 |
| F23 | 2 | 0 | 2 | 0 | 0 | 0 |
| F25 | 2 | 0 | 2 | 0 | 0 | 0 |
| F28 | 2 | 0 | 1 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F23.all-hands-mode | Cloud org with All Hands Mode | row reads Enabled/Disabled → not reachable | blocked | needs Cloud org with All Hands Mode on + service-account automation; app.all-hands.dev answers 401 from this machine |  |
| F23.keep-alive | Cloud backend kebab | Keep sandbox alive item and PATCH → not reachable | blocked | needs Cloud account; app.all-hands.dev answers 401 from this machine |  |
| F25.all-hands-audit-log | Cloud backend /shared/conversations/<id> | heartbeat 404 once, no toast; beyond: composer/audit log → not driven | blocked | Cloud backend connect blocked: app.all-hands.dev answers 401 from this machine; beyond that needs org with All Hands Mode + service-account automation |  |
| F25.all-hands-follow-up | Cloud backend /shared/conversations/<id> | heartbeat 404 once, no toast; beyond: composer/audit log → not driven | blocked | Cloud backend connect blocked: app.all-hands.dev answers 401 from this machine; beyond that needs org with All Hands Mode + service-account automation |  |
| F28.all-hands-mode | Cloud: curl https://app.all-hands.dev/api/v1/web-client/config | switch with instance+org All Hands Mode on and service account → config 200; feature_flags.enable_all_hands_mode absent (off); Cloud account connection blocked (app.all-hands.dev 401 from this machine) | blocked | needs Cloud account with All Hands Mode on instance+org, service account, owner/admin |  |
| F06.error-events | python3 -I stand-in (scratch dir) 403 text/html Cloudflare block page; profile qa-cf403 openai/test; conversation start + send while open (08080a34), desktop | ConversationErrorEvent code APIError, detail 'litellm.APIError: APIError: OpenAIException - <!DOCTYPE html>', classification transient/retryable/retry; banner raw text, not the API-key message → as expected: code APIError, detail starts with that prefix, classification {kind:transient,retryable:true,user_action:retry}; error-message-banner shows raw HTML text; no 'Your LLM API key' text. Evidence from a stand-in server. | pass |  | `evidence/F06.error-events/cf403-banner.png` |
| F06.error-events | same stand-in answering 401 {"error":{"message":"Invalid API key"}}; profile qa-401 (84985909) | code LLMAuthenticationError, key message, kind auth, user_action settings → code LLMAuthenticationError, detail 'Your LLM API key appears to be invalid or has expired.', classification {kind:auth,retryable:false,user_action:settings}; banner shows that message. Stand-in. | pass |  | `evidence/F06.error-events/auth401-banner.png` |
| F23.all-hands-mode | /automations -> QA_F23 Pong detail, desktop | count automation-all-hands-mode 0; settings section has no All Hands Mode; PATCH all_hands_mode -> 422 extra_forbidden; GET has no all_hands_mode; kebab = keep-alive local items → count 0; settings text 'Settings/Timeout 10m/Created Dec 21, 2026'; PATCH 422 extra_forbidden loc body.all_hands_mode; GET has no all_hands_mode (automation 2.1.0); kebab Export,Tarball,Turn on,View key-value store,Delete | pass |  | `evidence/F23.all-hands-mode/local-settings.png` `evidence/F23.all-hands-mode/local-kebab.png` |
| F23.keep-alive | QA_F23 Pong kebab (local), desktop | snapshot 'role=list >> has-text=Tarball' lists only Export, Tarball, Turn on/off, View key-value store, Delete → list: Export, Tarball, Turn on, View key-value store, Delete | pass |  | `evidence/F23.keep-alive/local-kebab.png` |
| F25.all-hands-audit-log | same local shared page | count all-hands-audit-toggle 0 → 0 | pass |  | `evidence/F25.all-hands-follow-up/local-no-heartbeat.png` |
| F25.all-hands-follow-up | /shared/conversations/<random uuid> (local), desktop, after 'Conversation not found' + ~20 s | network --filter all-hands lists nothing; all-hands-composer/viewers/audit-toggle count 0 → network --filter all-hands total 0; counts 0/0/0; shared API GETs 404, page 'Conversation not found' | pass |  | `evidence/F25.all-hands-follow-up/local-no-heartbeat.png` |
| F28.all-hands-mode | /automations/setup blank + QA_F23 Pong Edit (/automations/setup?automationId=...), desktop 1440x1000 | capabilities features has no allHandsMode; count automation-setup-all-hands-mode 0 and text=All Hands Mode 0 → features list (20 items) has no allHandsMode; both counts 0 on blank form and edit mode | pass |  | `evidence/F28.all-hands-mode/local-blank-desktop.png` `evidence/F28.all-hands-mode/local-edit-desktop.png` |
| F28.all-hands-mode | same pages at browser viewport phone (390x844) | no All Hands Mode switch at phone → both counts 0 on edit and blank form at phone | pass |  | `evidence/F28.all-hands-mode/local-edit-phone.png` `evidence/F28.all-hands-mode/local-blank-phone.png` |
