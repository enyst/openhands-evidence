# Verification ledger — run 2026-12-16T0859-d4fb30

Revision `899db5ffb2125a7e663ed731e271c4c8aacfeb81`, local mode, Agent Server 1.71.1, base http://127.0.0.1:18810.

Checks: 21 — pass 20, fail 0, blocked 1, not-run 0, xfail 0, xpass 0. Families: 19.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F01 | 1 | 0 | 0 | 0 | 0 | 0 |
| F02 | 1 | 0 | 0 | 0 | 0 | 0 |
| F04 | 1 | 0 | 0 | 0 | 0 | 0 |
| F05 | 1 | 0 | 0 | 0 | 0 | 0 |
| F07 | 1 | 0 | 0 | 0 | 0 | 0 |
| F08 | 1 | 0 | 0 | 0 | 0 | 0 |
| F11 | 1 | 0 | 0 | 0 | 0 | 0 |
| F15 | 1 | 0 | 0 | 0 | 0 | 0 |
| F16 | 1 | 0 | 0 | 0 | 0 | 0 |
| F19 | 1 | 0 | 0 | 0 | 0 | 0 |
| F20 | 1 | 0 | 0 | 0 | 0 | 0 |
| F21 | 1 | 0 | 0 | 0 | 0 | 0 |
| F22 | 1 | 0 | 0 | 0 | 0 | 0 |
| F26 | 2 | 0 | 1 | 0 | 0 | 0 |
| F27 | 1 | 0 | 0 | 0 | 0 | 0 |
| F28 | 1 | 0 | 0 | 0 | 0 | 0 |
| F29 | 1 | 0 | 0 | 0 | 0 | 0 |
| F30 | 1 | 0 | 0 | 0 | 0 | 0 |
| F33 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F26.docker-conversation-runtime | OH_CONVERSATION_RUNTIME=docker / SELECTABLE=1 via launcher-env.json + Home Docker launch (issue #20762: 'Conversation runtime rejected the request', 422 on POST /api/conversations) | Docker conversation starts in its own agent-server-conversation-<uuid> container → not driven: docker info -> cannot connect to /var/run/docker.sock (no daemon running); dockerd binary exists at /usr/bin/dockerd but per coordinator brief the daemon was not started | blocked | Prerequisite: a running Docker daemon plus the agent-server image (ghcr.io/openhands/agent-server:1.71.1-python-minimal + proxy-CA layer). #20762 (open, bug, 2026-12-15, Canvas 1.54.0, image latest-python, OH_CONVERSATION_RUNTIME=docker + SELECTABLE=1) not reproduced or refuted. |  |
| F01.first-run-gate | /conversations in a fresh browser profile (browser reset; consent already answered on backend) | only first-run screens: first-run-onboarding-screen + onboarding-modal, no root-layout, one dialog → first-run-onboarding-screen and onboarding-modal 'Choose your agent' visible, root-layout count 0, role=dialog count 1; errors --app-only 0/0 | pass | tier-3 smoke | `evidence/F01.first-run-gate/smoke.png` |
| F02.nav-links | Sidebar: /conversations > Agents, Customize | Agents → /agents with aria-current=page; Customize → /apps with aria-current=page → Agents landed /agents (aria-current page); Customize landed /apps (aria-current page); errors --app-only 0/0 | pass | tier-3 smoke | `evidence/F02.nav-links/smoke.png` |
| F04.view-menu | Sidebar Conversations header > View | presets By workspace/By tag/Recent[checked]/Active/Compact, Filter by tags, More options, Delete all disabled with no conversations; Escape closes → snapshot matches exactly; empty state 'No conversations found'; Delete all disabled; Escape -> menu count 0; errors --app-only 0/0 | pass | tier-3 smoke | `evidence/F04.view-menu/smoke.png` |
| F05.send-message | Conversation composer | Send disabled when empty, enabled with text; Shift+Enter newline; Enter/Send clears field, Stop appears while running, message persists after reload → aria-label 'Send message', disabled->enabled, innerText 'Reply with only:\nok2', stop-button observed at 90 ms then gone ~1 s, field empty, user-message ok2 count 1 after reload, agent reply 'ok2'; errors --app-only 0/0 | pass | tier-3 smoke | `evidence/F05.send-message/smoke.png` |
| F07.open-by-url | /conversations/<id> by URL | header, generated title, 1 agent message, last-conversation key stored → title 'Single-word pong reply request', agent-message count 1, openhands-last-conversation-by-backend={default-local:<id>}; errors --app-only 0/0 | pass | tier-3 smoke | `evidence/F07.open-by-url/smoke.png` |
| F08.panel-toggle | Conversation header > Show panel | aria-pressed false + tooltip Show panel; click -> Hide panel, pressed true, Files visible with path and tree → as expected; Files shows Workspace path and 'No files in workspace'; errors --app-only 0/0 | pass | tier-3 smoke | `evidence/F08.panel-toggle/smoke.png` |
| F11.create-validation | /agents > Add agent profile > Model Router > Add Model Router > Custom > Add connection | Add provider connection modal (Name, Provider, API Key, Base URL Optional); focus on Name; Save disabled with only Name → modal text matches; activeElement provider-connection-name-input; Save disabled after filling QA_deepseek; errors --app-only 0/0 | pass | tier-3 smoke; cancelled, nothing created | `evidence/F11.create-validation/smoke.png` |
| F15.agent-context-page | Settings sidebar > Agent Context | subtitle, no tab bar, Persistent Agent Memory switch + .openhands/memory/ paragraph, Save Changes disabled → subtitle 'Let the agent keep notes and recall them in new conversations.', tablist 0, snapshot matches; errors --app-only 0/0 | pass | tier-3 smoke | `evidence/F15.agent-context-page/smoke.png` |
| F16.open | Sidebar gear > Settings > Application | /settings/app with Language English, Color Theme Paper, Title generation model Automatic, headings Conversation titles/Voice input/Git Settings/Running versions, Save Changes disabled → all present as expected; errors --app-only 0/0 | pass | tier-3 smoke | `evidence/F16.open/smoke.png` |
| F19.page | Sidebar Customize > Plugins | Plugins heading, description, Add plugin enabled, catalog cards (9) → heading Plugins, description matches, Add plugin enabled, 9 plugin cards; errors --app-only 0/0 | pass | tier-3 smoke | `evidence/F19.page/smoke.png` |
| F20.page | Sidebar Customize (/apps) | heading Apps for Agent Canvas, description, Build an app link (_blank), Add app enabled, trust notice, Installed apps empty state → snapshot matches; Add app enabled; link target _blank; 'No apps are installed on this backend.'; errors --app-only 0/0 | pass | tier-3 smoke | `evidence/F20.page/smoke.png` |
| F21.sidebar-entry | Sidebar Automate | /automations, main heading Dashboard, automations-navigation-list and -templates listed → URL /automations, heading Dashboard, nav testids list, events, templates; errors --app-only 0/0 | pass | tier-3 smoke | `evidence/F21.sidebar-entry/smoke.png` |
| F22.templates-page | Automate > Templates | h1 Templates, 28 cards (22 in More templates, no custom card), Create Automation, filter group All..Event driven, Suggested 6 → all matched: 28/22/0, filter chips exact, Suggested 6 with GitHub CVE Remediation Factory first; errors --app-only 0/0 | pass | tier-3 smoke | `evidence/F22.templates-page/smoke.png` |
| F26.cli-info | node bin/agent-canvas.mjs --info / --version | version flag equals package.json version; info versions match config/defaults.json → version 1.54.0 equals package.json (same); info agent-server 1.71.1, automation 1.41.1, minimum >=1.70.0 match config/defaults.json (match) | pass | re-record: first row lost expected/actual because the text began with '--' | `../../workerD/f26-cli-info.txt` |
| F26.lan-http-origin | $OH_VERIFY_LAN_URL (http://lan.openhands.test:18810) Home composer | insecure context (no randomUUID/clipboard); conversation starts, pong streams in without reload; no app errors or error toasts; Copy works → isSecureContext false, randomUUID/clipboard undefined; conversation 3aacdb96 finished at lan URL, agent-message 'pong' without reload; errors 0/0; toast history only status (Connecting/Thinking); copy aria-label 'Copied to clipboard', clipboard 'Reply with the single word: pong' | pass | daily row | `evidence/F26.lan-http-origin/conversation.png` `evidence/F26.lan-http-origin/copy.png` |
| F27.terminal-empty | Conversation drawer > Terminal tab (conversation with no tool calls) | No terminal output yet. Commands run by the agent will appear here. → text 'No terminal output yet' shown; errors --app-only 0/0 | pass | tier-3 smoke; reused the F05/F07 conversation (no tools run) | `evidence/F27.terminal-empty/smoke.png` |
| F28.open-blank | Automate > Add Automation > Create Automation | /automations/setup, Name New Automation, empty Prompt, Daily 09:00, Unsaved changes, Test disabled, help card → all matched; errors --app-only 0/0 | pass | tier-3 smoke; not saved | `evidence/F28.open-blank/smoke.png` |
| F29.session-start | Agents: ACP profile QA_codex (Codex preset, DeepSeek Responses fallback) set active > Home composer | conversation runs codex-acp; model pill shows profile model; turn finishes with reply → acp_agent_name @agentclientprotocol/codex-acp, status finished, model deepseek-flash, picker 'deepseek-flash', reply 'pong' after Codex's model-metadata warning line (as mapped); errors --app-only 0/0 | pass | tier-3 smoke; no ChatGPT login, so the mapped DeepSeek fallback was used (config.toml in run HOME, key via --value-file) | `evidence/F29.session-start/smoke.png` |
| F30.open | /settings/experimental | heading Experimental, one switch per server feature (ask_user, message_edits, factories, projects, marketplace) with label+description, notice → 5 switches in API order with labels/descriptions, notice text present; errors --app-only 0/0 | pass | tier-3 smoke | `evidence/F30.open/smoke.png` |
| F33.page | Experimental: Marketplace on > /marketplace | marketplace-screen, picker All marketplaces, 169 results, add-skill card Installed → marketplace-screen count 1, picker 'All marketplaces', '169 results', add-skill 'Skill · openhands-extensions', Manage, Installed; errors --app-only 0/0. Switch turned off again (body.4.enabled false) | pass | tier-3 smoke; on Agent Server 1.71.1 marketplace is body.4 of /api/settings/experimental (map said body.6/seventh on 1.68.0; body.6 returns nothing) — F33 recipe index corrected | `evidence/F33.page/smoke.png` |
