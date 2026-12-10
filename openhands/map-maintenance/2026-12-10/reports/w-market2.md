# Verification ledger — run w-market2

Revision `0fe9e21fb998fb11c6fec5192d43d5ad3d4be819`, local mode, Agent Server 1.68.0, base http://127.0.0.1:18840.

Checks: 19 — pass 17, fail 1, blocked 1, not-run 0, xfail 0, xpass 0. Families: 3.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F17 | 2 | 0 | 0 | 0 | 0 | 0 |
| F18 | 1 | 1 | 0 | 0 | 0 | 0 |
| F33 | 14 | 0 | 1 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F18.agent-card | /agents > Add agent profile > Skills card (desktop) | 76 catalog rows; hint describes the card without naming other pages → 76 rows; hint still reads 'New profiles start from the skills selected on the Skills page' (Known failure #20490 reproduced 2026-12-10) | fail | known failure #20490 still open; reproduced | `evidence/F18.agent-card/hint.png` |
| F33.bundled-fallback | /marketplace on Cloud or an Agent Server without /api/marketplaces | bundled catalog without picker → not reachable | blocked | prereq: Cloud backend with enable_marketplace, or an Agent Server with the marketplace switch but no /api/marketplaces; 1.67.0 and 1.68.0 both serve the API (1.67.0 checked with launch --sdk-version 1.67.0) |  |
| F17.customize-redirect | /customize with marketplace switch off (desktop) | /apps → /customize -> /apps; aside Customize, Plugins, Apps | pass |  | `evidence/F17.customize-redirect/switch-off-apps.png` |
| F17.marketplace-nav | sidebar Customize, /customize, command menu, /apps aside, tablet selector, phone back (desktop, tablet, phone) | with marketplace switch on all land on /marketplace; Marketplace row first in Customize menu → all entry points end on /marketplace; aside/selector list Marketplace, Plugins, Apps; /marketplace has no aside; Customize aria-current=page; phone back from /plugins -> /marketplace | pass |  | `evidence/F17.marketplace-nav/phone-back.png` |
| F18.toggle | /agents > default row Edit button (agent-profile-edit) > Skills card (desktop) | kubernetes toggled, saved on Save, kept on reopen, restored → API false -> checked -> Save toast 'Profile "default" updated' -> API true -> reopen checked -> restored false | pass |  | `evidence/F18.toggle/agent-card-saved.png` |
| F33.add-marketplace | /marketplace > Add marketplace, tree URL of OpenHands/OpenHands@4d99a94 .pr/marketplace-added-repos/demo/team-tools (desktop) | source/ref/repo_path split, picker selects new marketplace, entries listed; untrusted skill installs and appears as Your skill → POST 201 with ref and repo_path; qa-team-tools · Personal; All 3 (MCP 1, Skills 1, Plugins 1); release-checklist installed, agent form shows 'Your skill' [checked] | pass |  | `evidence/F33.add-marketplace/added.png` |
| F33.entry-panel | /marketplace (desktop 1440) card pr-review | panel with title, kind, description, pills, source, Cancel/Install; X/Cancel/Escape/backdrop close → as expected; all four close paths leave count 0 | pass |  | `evidence/F33.entry-panel/plugin.png` |
| F33.errors | /marketplace Add marketplace: github:OpenHands/qa-no-such-repo-zz; duplicate name (desktop) | unfetchable repo added with catalog error, disabled tabs; All still lists rest; duplicate 409 toast, modal stays → as expected: '1 entry could not be read'; All 169 + error; 409 toast "A marketplace named 'qa-team-tools' already exists", modal kept values | pass |  | `evidence/F33.errors/bad-repo.png` |
| F33.facets | /marketplace (desktop 1440) | status/content/tag facets combine, counts, zero rows disabled, Clear filters keeps query → 68 -> 26 -> 1; Clear -> 169; github+runs_code 12 -> clear -> 32 with query kept; template tab status rows disabled | pass |  | `evidence/F33.facets/combined.png` |
| F33.gate | Settings > Experimental > Marketplace; /marketplace, /customize (desktop) | switch saves; on: page renders; off: /marketplace -> /agents, /customize -> /apps, no /api/marketplaces request → body.6 marketplace enabled true/false; on renders marketplace-screen; off redirects as expected; 0 /api/marketplaces rows | pass |  | `evidence/F33.gate/off-apps.png` |
| F33.install-mcp | /marketplace > Time > Install (desktop) | panel closes, MCP install form, /api/mcp/test then marketplace install, toast once, card Manage → as expected; mcp_config.time uvx mcp-server-time; Manage -> /agents | pass |  | `evidence/F33.install-mcp/installed.png` |
| F33.install-state | /marketplace panel actions (desktop) | one install POST, Installed toast once, Manage after reload; Manage -> /plugins,/agents,/apps; Set up -> templates?q=; uninstall elsewhere -> Install; dblclick one POST → all as expected (release-notes, add-skill, custom-automation, whiteboard, onboarding dblclick = 1 POST) | pass |  | `evidence/F33.install-state/plugin-installed.png` |
| F33.kind-tabs | /marketplace (desktop 1440) | All 169, MCP 56, Skills 72, Plugins 9, Apps 3, Templates 29; each tab shows its kind → counts and card counts match per tab; counts unchanged by search | pass |  | `evidence/F33.kind-tabs/plugins.png` |
| F33.manage-marketplace | /marketplace picker, Refresh, Remove (desktop) | listbox order; instance read-only; refresh POST; remove confirm, Cancel keeps, DELETE, back to All; All shows same-name entries twice → as expected (superpowers removed via DELETE 204) | pass |  | `evidence/F33.manage-marketplace/remove-confirm.png` |
| F33.page | /marketplace (desktop 1440) | heading, Add marketplace, picker All marketplaces, tabs, search, rail, 169 results, cards; no Customize aside → as expected; add-skill card: Skill · openhands-extensions, Manage, Installed | pass |  | `evidence/F33.page/desktop.png` |
| F33.phone | drawer Customize, /customize, /marketplace at 390x844 | lands on /marketplace (no hub); fits; filters modal; panel/add modal/picker bar fit → as expected; tabs strip 348px wide scrollWidth 735; Filters 1 badge; no page overflow | pass |  | `evidence/F33.phone/page.png` |
| F33.replace | /marketplace city-weather in qa-team-tools (desktop) | Replace label and other-source copy; force:true install; other copy shows Replace → as expected | pass |  | `evidence/F33.replace/panel.png` |
| F33.search | /marketplace (desktop 1440) | filters within tab; no-match copy; not in URL → github: 32 (All), 2 (MCP); zzqx-nothing: 'Nothing here matches your filters.' 0 results; URL unchanged | pass |  | `evidence/F33.search/github.png` |
| F33.trust | /marketplace qa-team-tools picker bar (desktop) | blocked copy + disabled action untrusted; confirm on trust; Cancel keeps; confirm PATCH and unblocks → as expected; PATCH {trusted:true}; Tavily then opens MCP form with API key | pass |  | `evidence/F33.trust/untrusted-panel.png` |
