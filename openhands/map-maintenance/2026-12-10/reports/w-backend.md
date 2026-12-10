# Verification ledger — run w-backend

Revision `0fe9e21fb998fb11c6fec5192d43d5ad3d4be819`, local mode, Agent Server 1.68.0, base http://127.0.0.1:18800.

Checks: 32 — pass 29, fail 1, blocked 0, not-run 0, xfail 2, xpass 0. Families: 14.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F07 | 1 | 0 | 0 | 0 | 0 | 0 |
| F08 | 1 | 0 | 0 | 0 | 0 | 0 |
| F15 | 2 | 1 | 0 | 0 | 0 | 0 |
| F16 | 1 | 0 | 0 | 0 | 0 | 0 |
| F19 | 1 | 0 | 0 | 0 | 0 | 0 |
| F21 | 6 | 0 | 0 | 0 | 0 | 0 |
| F22 | 6 | 0 | 0 | 0 | 1 | 0 |
| F23 | 1 | 0 | 0 | 0 | 0 | 0 |
| F24 | 1 | 0 | 0 | 0 | 0 | 0 |
| F25 | 1 | 0 | 0 | 0 | 1 | 0 |
| F26 | 5 | 0 | 0 | 0 | 0 | 0 |
| F27 | 1 | 0 | 0 | 0 | 0 | 0 |
| F28 | 1 | 0 | 0 | 0 | 0 | 0 |
| F30 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F15.profile-behavior | Reopen after reload, 8 tries [#18810] | 120 / critic on every reopen → reopens 7 and 8 showed global 240 / critic off while API kept 120/true (Known failure #18810 still reproduces, 2/8) | fail | Known failure #18810 (open) | `evidence/F15.profile-behavior/reopen-stale-240.png` |
| F22.setup-prerequisites | known bug: github-worker | true → false | xfail | known bug reproduced at its marked assertion | `evidence/known-bugs/F22.setup-prerequisites-github-worker-1796909031848-1.json` |
| F25.selector-dropdown | known bug: escape-closed | Local →  | xfail | known bug reproduced at its marked assertion | `evidence/known-bugs/F25.selector-dropdown-escape-closed-1796909782016-1.json` |
| F07.open-by-url | /conversations/<id> (smoke) | header, generated title, 1 agent message, last-conversation key → title 'Reply Pong Without Running Tools', 1 agent-message, default-local -> id; no app errors | pass |  | `evidence/F07.open-by-url/smoke.png` |
| F08.panel-toggle | Conversation header panel toggle (smoke) | aria-pressed false, Show panel; click -> Hide panel, pressed, Files visible → as expected; no app errors | pass |  | `evidence/F08.panel-toggle/smoke.png` |
| F15.agent-context-page | Settings > Agent Context (smoke) | subtitle, no tablist, Persistent Agent Memory, Save disabled; no app errors → as expected | pass |  | `evidence/F15.agent-context-page/smoke.png` |
| F15.profile-behavior | Agents (/agents) > Add agent profile > Agent behavior; reopen with the row's Edit button (agent-profile-edit) | profile saves max_size 120 + critic on, globals unchanged; reopen via row Edit shows 120 / critic on, Save disabled → created; API 120/true, no critic key; globals 240/false; row menu holds Duplicate/Set as active/Delete only, row Edit button (aria-label 'Edit QA_f15') reopens the editor; 6/8 reopens 120/true | pass |  | `evidence/F15.profile-behavior/editor-filled.png` |
| F16.open | Settings gear > Application (smoke) | /settings/app; Language, Color Theme Paper, Title generation model, headings, Save disabled → as expected; no app errors | pass |  | `evidence/F16.open/smoke.png` |
| F19.page | Sidebar Customize (lands /apps) > Plugins; command menu Plugins > Customize | Plugins heading, Add plugin enabled, 9 catalog cards → as expected; Customize and its command-menu entry land on /apps (map said /mcp: drift fixed); no app errors | pass |  | `evidence/F19.page/smoke.png` |
| F21.add-menu | /automations > Add Automation | menu Create Automation / Import automation; Escape and outside click close; Create -> /automations/setup; Import opens modal; inside viewport at 390px → as expected at 1440x1000 and 390x844; menu below trigger, right-aligned; no app errors | pass |  | `evidence/F21.add-menu/open-desktop.png` `evidence/F21.add-menu/open-phone.png` |
| F21.empty-rail | /automations empty > Recommended rail card | custom-automation card opens /automations/new/custom-automation Before you start → as expected; back returns /automations | pass |  | `evidence/F21.empty-rail/before-you-start.png` |
| F21.kebab-menu | /automations card kebab (Automation actions) | Run now [disabled], View, Export, Edit, Turn on, Delete; Escape/outside click close; flips above near viewport bottom → as expected at 1440x1000 (below trigger, fixed z-9999 via CSS vars), 390x844 and 390x500 (flipped above, insideViewport true) | pass |  | `evidence/F21.kebab-menu/open-desktop.png` `evidence/F21.kebab-menu/open-phone.png` `evidence/F21.kebab-menu/open-390x500.png` |
| F21.phone | /automations at 390x844 | no horizontal overflow, tiles 2x2, kebab inside viewport and flipped above → main insideViewport, no overflow, tiles at (16\|196)x(309\|425), first card kebab menu flipped above, insideViewport; no app errors | pass |  | `evidence/F21.phone/dashboard.png` `evidence/F21.phone/kebab.png` |
| F21.subpage-nav | Automate phone strip | Templates and Dashboard links navigate → /automations/templates and back /automations at 390px | pass |  | `evidence/F21.phone/dashboard.png` |
| F21.view-toggle | /automations view toggle | Grid/List menu; Escape closes; list survives reload (localStorage list) → as expected at desktop and phone; menu insideViewport; 2 list rows after reload; back to grid | pass |  | `evidence/F21.view-toggle/menu-desktop.png` `evidence/F21.view-toggle/menu-phone.png` `evidence/F21.view-toggle/list-desktop.png` `evidence/F21.view-toggle/list-phone.png` |
| F22.phone | /automations/templates, setup dialog, import modal at 390x844 | no page overflow; chip rail scrolls (fade right true, drag 250); Slack 3 cards; setup dialog and import modal inside viewport → as expected; no app errors | pass |  | `evidence/F22.phone/templates.png` `evidence/F22.phone/setup.png` `evidence/F22.phone/import-preview.png` |
| F22.template-card | Templates cards | icon titles GitHub, [Jira,Bitbucket], news-digest glyph svg → as expected | pass |  | `evidence/F22.templates-page/grid.png` |
| F22.template-mcp-install-queue | Templates > Linear triage assistant card | Linear install dialog; Cancel closes, URL stays, no conversation, mcp_config empty → as expected | pass |  | `evidence/F22.template-mcp-install-queue/linear-dialog.png` |
| F22.templates-page | Automate > Templates | Templates heading, 29 cards, 22 More templates, chips, Suggested 7 → as expected | pass |  | `evidence/F22.templates-page/grid.png` |
| F22.templates-search | Templates search; /automations/templates?q=tavily | tavily -> research-brief-writer only; no-match empty state; Clear filters restores 29; ?q= pre-fills search → as expected; ?q=tavily pre-fills the box with tavily and shows 1 card | pass |  | `evidence/F22.templates-search/no-match.png` `evidence/F22.templates-search/q-param.png` |
| F22.templates-search | /automations/templates?q=Custom+automation | search pre-filled, one card → value 'Custom automation', only recommended-automation-card-custom-automation | pass |  | `evidence/F22.templates-search/q-param.png` |
| F23.header | Dashboard kebab > View (QA_F21 Alpha) (smoke) | detail header: Back, name heading, Inactive, Run now disabled, Edit, Turn on switch, actions, Add tag, How it runs/Trigger/Action/Settings/Runs → as expected, plus 'Why this is paused' for the imported disabled automation; no app errors | pass |  | `evidence/F23.header/smoke.png` |
| F24.open | Automate > Git Sync (smoke) | Git Sync page, unconfigured Sync Status card, Back to Automations → as expected (Pending changes 2 = the two F21 fixtures); no app errors | pass |  | `evidence/F24.open/smoke.png` |
| F25.manage-backends | Manage Backends, Local row version | v<version> = doctor's Agent Server version (1.68.0 on a default launch) → v1.68.0 | pass |  | `evidence/F25.manage-backends/local-version.png` |
| F26.cli-info | node bin/agent-canvas.mjs --info | pins equal config/defaults.json; pin meets minimum → agent-server 1.68.0, automation 1.39.2, minimum >=1.63.1: match, pin-meets-minimum | pass |  | `evidence/F26.cli-info/info.txt` |
| F26.cli-version | node bin/agent-canvas.mjs --version | equals package.json version → 1.51.0, same | pass |  | `evidence/F26.cli-info/info.txt` |
| F26.docker-image | docker run ghcr.io/openhands/agent-canvas:sha-4d99a94 (CI image of TARGET) -p 127.0.0.1:18991:8000 | /server_info = versions.agentServer; mars-*.mjs bridge modules incl. mars-lock-file.mjs; /canvas/mars/health HTML; EXTENSIONS_PATH; onboarding Add a backend step → 1.68.0; mars-lock-file.mjs, tunnel-client.mjs, tunnel-registry.mjs present and mars-tunnel-bridge.mjs imports in-container; health <!DOCTYPE html>; EXTENSIONS_PATH ok; onboarding-step-check-backend with Next disabled | pass | CI-published image for TARGET pulled, not a local build; LiteLLM cost-map TLS warnings are the sandbox proxy | `evidence/F26.docker-image/onboarding-backend.png` |
| F26.lan-http-origin | $OH_VERIFY_LAN_URL (http://lan.openhands.test:18800) | insecure context; conversation finishes with pong over ws; no app errors or error toasts; copy works → secure false; conversation 8be48714 finished, agent-message pong without reload; appErrors 0; Copied to clipboard, clipboard holds the prompt | pass |  | `evidence/F26.lan-http-origin/conversation.png` `evidence/F26.lan-http-origin/copy.png` |
| F26.python-constraints | launcher children argv |  → openhands-agent-server==1.68.0, openhands-automation==1.39.2 with constraints; doctor: agent-server matches pin server=1.68.0 pin=1.68.0, meets UI minimum 1.63.1 | pass |  | `evidence/F26.cli-info/info.txt` |
| F27.terminal-empty | Conversation drawer Terminal/Browser/Planner on a no-tools conversation (smoke) | No terminal output yet; No URL loaded, no open-external; No page loaded yet; no plan → as expected; app errors only the documented PLAN.md 404 | pass |  | `evidence/F27.terminal-empty/smoke-planner.png` |
| F28.open-blank | Add Automation > Create Automation (smoke) | blank create mode defaults, no conversation → New Automation / Standup digest / empty prompt / Daily 09:00 / Unsaved changes / Test disabled / agent profile None; conversation count unchanged | pass |  | `evidence/F28.open-blank/smoke.png` |
| F30.open | Settings > Experimental (smoke) | server features listed with notice → seven switches on Agent Server 1.68.0 (reactions, ask_user, mentions, message_edits, factories, projects, marketplace); notice; no app errors | pass |  | `evidence/F30.open/smoke.png` |
