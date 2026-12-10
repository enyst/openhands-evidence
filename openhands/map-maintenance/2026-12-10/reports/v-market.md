# Verification ledger — run v-market

Revision `0fe9e21fb998fb11c6fec5192d43d5ad3d4be819`, local mode, Agent Server 1.68.0, base http://127.0.0.1:18840.

Checks: 17 — pass 16, fail 1, blocked 0, not-run 0, xfail 0, xpass 0. Families: 3.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F17 | 2 | 0 | 0 | 0 | 0 | 0 |
| F18 | 0 | 1 | 0 | 0 | 0 | 0 |
| F33 | 14 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F18.agent-card | /agents new profile Skills card (opened via add-agent-profile and Edit default button) | hint names no other page → Known failure #20490 still reproduces: hint reads 'This agent loads the skills switched on here. New profiles start from the skills selected on the Skills page. Skills from a repository always load.'; 77 rows (76 + 1 personal skill from qa-team-tools), docker->docker[checked]+kubernetes, zzqq->0; 'Edit default' row button works | fail |  | `evidence/F18.agent-card/card.png` |
| F17.marketplace-nav | Customize with Marketplace switch on, desktop/tablet/phone | sidebar, /customize, command menu -> /marketplace; aria-current page; /apps aside Marketplace first; tablet selector Marketplace/Plugins/Apps; phone back -> /marketplace → as expected | pass |  | `evidence/F17.marketplace-nav/desktop.png` `evidence/F17.marketplace-nav/tablet-selector.png` `evidence/F17.marketplace-nav/phone-back.png` |
| F17.mobile-hub | /customize phone (switch off) | hub Plugins/Apps, back to /customize, drawer lists Agents, tablet keeps hub, desktop -> /apps → as expected | pass |  | `evidence/F17.mobile-hub/hub.png` |
| F33.add-marketplace | /marketplace Add marketplace desktop | modal fields, disabled submit, tree link split into source/ref/repo_path, picker qa-team-tools · Personal, tabs 3/1/1/1, untrusted skill install, Your skill in agent form → as expected (~5 s add) | pass |  | `evidence/F33.add-marketplace/modal.png` `evidence/F33.add-marketplace/added.png` `evidence/F33.add-marketplace/agent-skill.png` |
| F33.entry-panel | /marketplace pr-review panel desktop | heading, kind, desc, pills, Source path, Cancel+Install; X/Cancel/Escape/backdrop close → as expected | pass |  | `evidence/F33.entry-panel/plugin.png` |
| F33.errors | /marketplace Add bad repo + duplicate name desktop | bad repo 201, picker selects, error section+pill, 0 results all tabs disabled, All lists error+169; duplicate 409 toast, modal kept; retry 201 superpowers → as expected | pass |  | `evidence/F33.errors/bad-repo.png` `evidence/F33.errors/duplicate-name.png` |
| F33.facets | /marketplace facet rail desktop | rail counts 72/68/71/98; 68,26 (42/26 checked),1; clear 169; github+runs_code 12 -> clear 32 keeps github; templates status disabled 0 → as expected | pass |  | `evidence/F33.facets/combined.png` |
| F33.gate | Settings > Experimental > Marketplace, off and on | off by default: /marketplace -> /agents, /customize -> /apps, no /api/marketplaces; on: page renders; off again restores → as expected | pass |  | `evidence/F33.gate/off-apps.png` |
| F33.install-mcp | /marketplace Time panel Install desktop | panel closes, MCP form, test + install POST, one toast, config has time, card Manage -> /agents → as expected; install body carries settings_key too | pass |  | `evidence/F33.install-mcp/installed.png` |
| F33.install-state | /marketplace panel action desktop | plugin POST install, one Installed toast, Manage after reload, Manage->/plugins, skill Manage->/agents, template Set up->/automations/templates?q=Custom+automation, App install/manage/uninstall->Install, dblclick one POST → as expected | pass |  | `evidence/F33.install-state/plugin-installed.png` `evidence/F33.install-state/template-setup.png` |
| F33.kind-tabs | /marketplace tabs desktop | All 169, MCP 56, Skills 72, Plugins 9, Apps 3, Templates 29; card counts match → as expected | pass |  | `evidence/F33.kind-tabs/plugins.png` |
| F33.manage-marketplace | /marketplace picker bar desktop | listbox order, instance bar disabled switch/Refresh/path/Default/no Remove, All shows 2 city-weather cards, refresh POST + new time, remove confirm/cancel/DELETE 204 -> All → as expected | pass |  | `evidence/F33.manage-marketplace/remove-confirm.png` |
| F33.page | /marketplace desktop | heading, picker All marketplaces, 169 results, add-skill card Manage/Installed, no Customize aside → as expected | pass |  | `evidence/F33.page/desktop.png` |
| F33.phone | /marketplace phone 390 | drawer Customize and /customize -> /marketplace no hub; no overflow; tabs 348 wide scrollWidth 735; Filters button + modal badge 1; panel, add modal, picker bar fit → as expected | pass |  | `evidence/F33.phone/page.png` `evidence/F33.phone/filters-modal.png` `evidence/F33.phone/panel.png` `evidence/F33.phone/add-modal.png` `evidence/F33.phone/picker-personal.png` |
| F33.replace | /marketplace city-weather from two marketplaces desktop | Replace label, other-source text, force:true POST, Manage, other copy reads Replace → as expected | pass |  | `evidence/F33.replace/panel.png` |
| F33.search | /marketplace search desktop | github 32, tabs unchanged, URL unchanged, MCP 2, no match text, clear 56 → as expected | pass |  | `evidence/F33.search/github.png` |
| F33.trust | /marketplace qa-team-tools Trusted source desktop | blocked text on card and panel, panel action disabled, confirm text, Cancel keeps false, confirm PATCH trusted:true, blocked gone, Tavily form with API key + Also save as secret → as expected; card Install button stays enabled (opens panel only) | pass |  | `evidence/F33.trust/blocked-card.png` `evidence/F33.trust/untrusted-panel.png` `evidence/F33.trust/confirm.png` `evidence/F33.trust/tavily-form.png` |
