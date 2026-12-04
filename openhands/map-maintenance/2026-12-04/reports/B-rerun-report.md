# Verification ledger — run 2026-12-04T0932-7d6f2d

Revision `2c4f474509b1d9c7ce89f3420dcd33bbf3269396`, local mode, Agent Server 1.66.0, base http://127.0.0.1:18800.

Checks: 6 — pass 6, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 2.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F22 | 1 | 0 | 0 | 0 | 0 | 0 |
| F23 | 5 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F22.assisted-setup-view | Automations > Templates > CVE Remediation Factory (desktop) / Incident Retrospective Drafter (phone), hosted Slack + Linear stored config | Desktop: side-by-side chat/form, /cve-remediation-factory message, tag automationsetup draft. Phone: with hosted Slack entry Before you start lists only optional Notion; Form view aria-pressed true, [390,390]; conversation shows /incident-retro:setup; name kept across view switch. STDIO Slack opens the Slack install dialog; PATCH onto existing slack merges fields → All as expected: chat 300-870 / form 871-1440; one user message; tags automationsetup draft; phone prereq only Notion (optional); aria-pressed true; [390,390]; user message starts /incident-retro:setup; name 'QA_F22 Phone keep' kept. STDIO slack entry -> mcp-install-modal 'Slack'; hosted PATCH onto STDIO entry yields merged url+command+env+headers | pass | Model reply blocked: no LLM key (dummy key); runs ended status error, not MaxIterationsReached. Other shots: cve-desktop.png, incident-phone-prereq.png, incident-phone-conversation.png, stdio-slack.png | `evidence/F22.assisted-setup-view/incident-phone-form.png` |
| F23.configuration-event | Automation detail Trigger card (QA_F23 Event, QA_EventDest after multi-event and * saves) | GitHub · pull_request.opened; several: GitHub · issues.opened, pull_request.opened, qa.unknown_event; all: GitHub · *; Filter truncated with Show more → Trigger/Event/GitHub · pull_request.opened/Filter/...re…/Show more; 'GitHub · issues.opened, pull_request.opened, qa.unknown_event'; 'GitHub · *' | pass | also single.png, all-events.png | `evidence/F23.configuration-event/three-events.png` |
| F23.edit-event-readonly | Automation detail > Edit (QA_F23 Event; QA_EventDest), desktop and phone | Event selected; testids source/toggle/notice/automation-event-picker/event-key/filter/filter-remove; no weekly; chip+Remove, combobox Events (placeholder 'Search or add events…'), Browse events, hint; list All events *; typed-only adds nothing; Use custom key option; Enter w/o highlight adds nothing; PATCH on list; reload chips; All events replaces, hint, on '*'; custom key replaces *; empty -> aria-invalid, red hint, Save disabled no request, Test enabled; source switch keeps chip; on 'issues.closed'; phone inside viewport → All observed as written: PATCH 200 on ["issues.opened","pull_request.opened","qa.unknown_event"] with destination continue_conversation; on "*"; on "issues.closed" source github; hint class text-danger rgb(154,38,22); Save enabled false, 0 PATCH on forced click; Test POST /dispatch 201; capabilities has no eventOptionsBySource (eventTypesBySource {}); phone picker+listbox insideViewport, no overflow | pass | also event.png, three-events.png, all-events.png, phone-list.png | `evidence/F23.edit-event-readonly/empty-selection.png` |
| F23.edit-save | QA_EventDest > Edit > Save (no change, rename + filter, remove filter) | one PATCH 200 with destination continue_conversation beside wake_agent/subject_key_expr/turn_text_expr; API keeps continue_conversation after rename/filter add/remove → as expected | pass | run as arrange for the Event trigger in Edit recipe; dashboard kebab Edit and cold goto variants not re-run | `evidence/F23.edit-save/event-destination.png` |
| F23.export | QA_F23 Pong > kebab > Export | qa-f23-pong.automation.json version 1, kind automation, spec name/trigger/enabled/prompt/model null/timeout 600/timezone → as expected (344 bytes) | pass | unchanged bullet text; run as part of the Export and Tarball recipe | `evidence/F23.export/pong-export.png` |
| F23.tarball | QA_F23 Pong > kebab > Tarball | QA_F23_Pong.tar about 14 KB, no toast, gzip; tar -tzf lists main.py, outcome_prompt.py, finish_tool_hook.py, prompt.txt, setup.sh → QA_F23_Pong.tar 14002 bytes, toasts [], gzip compressed data; lists main.py outcome_prompt.py finish_tool_hook.py prompt.txt setup.sh (that order) | pass |  | `evidence/F23.tarball/tarball.png` |
