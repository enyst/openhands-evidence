# Verification ledger — run 2026-12-09T0925-dbeaed

Revision `930e9feec643ab95868c8ebc5ac8abd2c5bf0f75`, local mode, Agent Server 1.67.0, base http://127.0.0.1:18850.

Checks: 30 — pass 24, fail 4, blocked 2, not-run 0, xfail 0, xpass 0. Families: 5.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F02 | 14 | 1 | 1 | 0 | 0 | 0 |
| F03 | 5 | 1 | 0 | 0 | 0 | 0 |
| F05 | 4 | 1 | 0 | 0 | 0 | 0 |
| F06 | 0 | 1 | 1 | 0 | 0 | 0 |
| F32 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F02.pin-as-home | Hover Agent row, click its pin | either no pin on Agent or pinning makes / redirect to /agents → Agent row shows sidebar-pin-home-toggle-agents (Pin as home page) but click leaves aria-pressed false and / stays home: isPinnableRoute() excludes /agents | fail | reverify; product defect, not an edited row | `evidence/F02.pin-as-home/rv-agent-pin-noop.png` |
| F03.home-model-command | Home: /model deepseek-flash, Enter, Settings gear, New Chat | composer empty after the command and stays empty when the user comes back (command not kept as a draft) → composer clears and profile switches, but sessionStorage oh:home-prompt-draft keeps '/model deepseek-flash' and Home shows it again after navigating away and back (or reload) | fail | reverify; product defect, not part of the edited text | `evidence/F03.home-model-command/rv-draft-returns-after-nav.png` |
| F05.agent-profile-pill | Home combined pill at phone (390px) | popover insideViewport true → bbox x 68 width 358 (right edge 426 > 390), insideViewport false; right column clipped | fail | reverify; recipe says 'should be' with no Known failure | `evidence/F05.agent-profile-pill/rv-home-combined-picker-phone.png` |
| F06.llm-not-configured-banner | no-LLM run: New thread > No workspace | conversation opens with banner, Set up LLM -> /agents → Known failure #18999 still reproduces: no conversation, POST /api/conversations 422, toast LLM profile 'default' not found | fail | reverify; known failure as documented; separate no-LLM run | `../2026-12-09T0935-b85059/evidence/F06.llm-not-configured-banner/rv-no-workspace-422.png` |
| F02.super-admin-setup-guide | Setup guide | Enterprise guide with steps (Connect Git -> /mcp, Add an integration -> /agents) → local: guide count 0 at desktop and phone, setup-state total 0; positive path needs OHE with ENABLE_SUPER_ADMIN | blocked | reverify |  |
| F06.critic-result | /agents Edit > Agent behavior > critic switch | scored critic blocks → UI path reached: agent-behavior-section summary opens the card, critic_enabled switch present, critic_server_url appears once enabled (not saved); scoring needs a proxy-backed profile | blocked | reverify | `evidence/F06.critic-result/rv-critic-on-unsaved.png` |
| F02.checklist | Getting started card | 7 items linking /agents,/agents,/conversations,/automations,/agents,/agents,Slack → exact order and hrefs as listed | pass | reverify | `evidence/F02.checklist/rv-card.png` |
| F02.checklist-all-complete | secret + MCP on agent form + imported automation | card gone at 7/7 and after reload; back at 6 after secret delete; 5 then 4 after cleanup → as expected (4->secret 5? read 6 after MCP, 0 card after automation, 6/5/4 on cleanup) | pass | reverify | `evidence/F02.checklist-all-complete/rv-rail.png` |
| F02.checklist-item-links | click Schedule a task / Add LLM API key rows | /automations, /agents same tab, not completed → as expected, 1 tab, schedule-task not struck | pass | reverify |  |
| F02.checklist-preview | hover Connect an MCP integration | preview text, docs href, Connect -> /agents → as expected | pass | reverify; edited part only (action route); position/wordBreak known failures not re-judged | `evidence/F02.checklist-preview/rv-connect-mcp.png` |
| F02.checklist-progress | subscription item via agent form secret; customize-agent per origin | click -> /agents leaves undone; CODEX_AUTH_JSON secret completes (3 complete here), survives reload; delete undoes; /agents visit marks Customize your agent per origin → as expected; delete dialog warns shared config; LAN origin had customize-agent undone until it visited /agents | pass | reverify; count was 3 not 5 because no conversation/Slack in this run | `evidence/F02.checklist-progress/rv-subscription-done.png` |
| F02.command-menu-items | Ctrl+K menu, local backend | 11 options as listed; condenser/model router 0; each item routes → 11 options in listed order; condenser/model router 0; all 10 routes reached incl. Agent settings -> /agents, menu closed after each | pass | reverify | `evidence/F02.command-menu-items/rv-all-items.aria.txt` |
| F02.command-menu-new-tab | middle/Ctrl click Agent settings | href /agents, tab 1 /agents, menu stays → as expected | pass | reverify |  |
| F02.command-menu-phone | drawer Search commands at 390px | 10 options, search focused, typed text reaches field, Escape keeps drawer, Ctrl+K from drawer focused, Enter on agent settings -> /agents and drawer closes → all as expected (value agent typed in both open paths) | pass | reverify | `evidence/F02.command-menu-phone/rv-open.png` |
| F02.command-menu-search | Ctrl+K search terms | theme/secret/mcp/llm/settings secret 1; secret automations and model 0; clear back to 11; hover agent-settings → as expected | pass | reverify | `evidence/F02.command-menu-search/rv-no-results.png` |
| F02.command-menu-toggle-sidebar | Ctrl+K at phone width | 10 options, toggle -> No commands found → 10 options; No commands found | pass | reverify |  |
| F02.mobile-top-bar | phone Back chevron | /settings/app->/settings; /plugins,/apps -> /customize hub (Plugins, Apps); /agents (and /skills,/mcp,/settings/llm landing there), /customize, /settings no Back → as expected; hub text Customize/Plugins/Apps | pass | reverify | `evidence/F02.mobile-top-bar/rv-agents-phone.png` |
| F02.nav-links | Sidebar Agent/Customize/Automate/New Chat/logo | Agent row between New Chat and Customize opens /agents with aria-current=page; /skills,/mcp -> /agents; Customize -> /apps, current on /apps,/plugins → as expected; /skills and /mcp land on /agents with Agent current, Customize null | pass | reverify | `evidence/F02.nav-links/rv-agent-item-active.png` |
| F02.settings-link | collapsed Settings icon and backend gear | /settings -> /settings/app, same tab → both land on /settings/app; target null | pass | reverify | `evidence/F02.settings-link/rv-settings-app.png` |
| F02.super-admin-setup-tour | local ?setup_tour at desktop and phone | no popover/guide, home stays with param; /mcp?setup_tour=connect-git -> /agents without param; GitHub dialog on agent form opens with no popover; no setup-state requests → as expected at both viewports | pass | reverify; positive Enterprise tour blocked | `evidence/F02.super-admin-setup-tour/rv-connect-git-dialog-local-phone.png` |
| F03.composer-blocked-without-llm | no-LLM Home composer | Send disabled, Enter creates nothing → submit disabled, URL stays /, search items [] | pass | reverify; separate no-LLM run |  |
| F03.feedback | / on local build | no Feedback button (exact) on a build without VITE_POSTHOG_SURVEY_ID → exact count 0 (non-exact 1 = automation card) | pass | reverify; dialog itself blocked: needs build with survey ID | `evidence/F03.feedback/rv-no-feedback-local-build.png` |
| F03.home-entry-points | command menu New chat / sidebar New Chat from /settings/app | /conversations with launcher → as expected; single New chat option selected | pass | reverify |  |
| F03.home-model-command | /model deepseek-pro on home | URL stays /, input empty, pill D deepseek-pro, active_profile and default agent llm_profile_ref deepseek-pro, no new conversation → as expected | pass | reverify | `evidence/F03.home-model-command/rv-pro-pill.png` |
| F03.llm-not-configured-banner | fresh no-LLM run (2026-12-09T0935-b85059), Home | banner text, inside viewport at phone, Set up LLM -> /agents, no profile pill → as expected; pill count 0; phone bbox inside | pass | reverify; separate no-LLM run | `../2026-12-09T0935-b85059/evidence/F03.llm-not-configured-banner/rv-banner.png` |
| F05.agent-profile-pill | Home combined pill (desktop), empty and started conversation | no agent pill on Home; combined D/deepseek-flash pill with SWITCH AGENT PROFILE, LLM PROFILE 1, Manage agents -> /agents; Escape/outside click close, focus back; narrow -> More input actions; empty conversation agent pill with Selecting starts a new conversation and /agents link; started conversation no pill → as expected; extra qa-p1 profile not listed on Home for default agent | pass | reverify | `evidence/F05.agent-profile-pill/rv-home-combined-picker-open.png` |
| F05.agent-profile-switch | Home + > Switch agent profile | AVAILABLE PROFILES/default/Manage agent profiles -> /agents; absent in started conversation → as expected | pass | reverify |  |
| F05.draft-persistence | Settings gear from composer | click backend-selector-settings-link lands /settings/app → lands /settings/app | pass | reverify; only the changed --expect-url checked |  |
| F05.llm-profile-picker | Home pill list | Home lists only LLM profiles the active agent may use; combined menu ending Manage agents → deepseek-pro and qa-p1 not listed for default agent | pass | reverify; conversation switching part unchanged, not rerun |  |
| F32.turn-into-project | phone 390px, conversation page, drawer > Search commands, type project, Enter | typed text reaches the field, Enter runs Turn into project and lands on coordinator (#20033 fixed by #20176) → focus on command-menu-search, value project, one selected option, Enter -> /conversations/e0c3a8bf..., toast Starting project..., drawer and menu closed, project created with that coordinator (paused right away) | pass | reverify; map sentence rewritten, #20033 note removed | `evidence/F32.turn-into-project/rv-phone-drawer-typed.png` |
