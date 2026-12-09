# Verification ledger — run 2026-12-09T0925-ecab48

Revision `930e9feec643ab95868c8ebc5ac8abd2c5bf0f75`, local mode, Agent Server 1.67.0, base http://127.0.0.1:18830.

Checks: 77 — pass 51, fail 1, blocked 17, not-run 8, xfail 0, xpass 0. Families: 9.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F01 | 0 | 0 | 0 | 1 | 0 | 0 |
| F09 | 16 | 1 | 0 | 0 | 0 | 0 |
| F14 | 11 | 0 | 0 | 0 | 0 | 0 |
| F16 | 3 | 0 | 0 | 0 | 0 | 0 |
| F17 | 10 | 0 | 4 | 6 | 0 | 0 |
| F18 | 5 | 0 | 13 | 0 | 0 | 0 |
| F20 | 4 | 0 | 0 | 1 | 0 | 0 |
| F22 | 1 | 0 | 0 | 0 | 0 | 0 |
| F30 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F09.desktop-nav | /settings/app desktop nav | 5 links in order, one aria-current, nav stays on screen while content scrolls (y>=0) → 5 links + version button + synced text, one aria-current each; but after scroll --by 1000 the nav bbox y=-360 (fully off screen): sticky aside is inside a 968px row, so it leaves with the row | fail | reverify | `evidence/F09.desktop-nav/rv-9.png` |
| F17.cloud-nav | Standalone /mcp or Cloud backend | Cloud backend without unified profiles → /mcp redirects to /agents locally; Cloud backend not available | blocked | reverify | `evidence/F09.legacy-redirects/rv-8.png` |
| F17.page-states | Standalone /mcp or Cloud backend | Cloud backend without unified profiles → /mcp redirects to /agents locally; Cloud backend not available | blocked | reverify | `evidence/F09.legacy-redirects/rv-8.png` |
| F17.search | Standalone /mcp or Cloud backend | Cloud backend without unified profiles → /mcp redirects to /agents locally; Cloud backend not available | blocked | reverify | `evidence/F09.legacy-redirects/rv-8.png` |
| F17.section-filter | Standalone /mcp or Cloud backend | Cloud backend without unified profiles → /mcp redirects to /agents locally; Cloud backend not available | blocked | reverify | `evidence/F09.legacy-redirects/rv-8.png` |
| F18.card | Standalone /skills page | Cloud backend without unified agent profiles → /skills redirects to /agents locally; no Cloud backend | blocked | reverify | `evidence/F09.legacy-redirects/rv-8.png` |
| F18.cloud-link | Standalone /skills page | Cloud backend without unified agent profiles → /skills redirects to /agents locally; no Cloud backend | blocked | reverify | `evidence/F09.legacy-redirects/rv-8.png` |
| F18.copy-source | Standalone /skills page | Cloud backend without unified agent profiles → /skills redirects to /agents locally; no Cloud backend | blocked | reverify | `evidence/F09.legacy-redirects/rv-8.png` |
| F18.detail-close | Standalone /skills page | Cloud backend without unified agent profiles → /skills redirects to /agents locally; no Cloud backend | blocked | reverify | `evidence/F09.legacy-redirects/rv-8.png` |
| F18.detail-modal | Standalone /skills page | Cloud backend without unified agent profiles → /skills redirects to /agents locally; no Cloud backend | blocked | reverify | `evidence/F09.legacy-redirects/rv-8.png` |
| F18.detail-pills | Standalone /skills page | Cloud backend without unified agent profiles → /skills redirects to /agents locally; no Cloud backend | blocked | reverify | `evidence/F09.legacy-redirects/rv-8.png` |
| F18.facets | Standalone /skills page | Cloud backend without unified agent profiles → /skills redirects to /agents locally; no Cloud backend | blocked | reverify | `evidence/F09.legacy-redirects/rv-8.png` |
| F18.filters-modal | Standalone /skills page | Cloud backend without unified agent profiles → /skills redirects to /agents locally; no Cloud backend | blocked | reverify | `evidence/F09.legacy-redirects/rv-8.png` |
| F18.page | Standalone /skills page | Cloud backend without unified agent profiles → /skills redirects to /agents locally; no Cloud backend | blocked | reverify | `evidence/F09.legacy-redirects/rv-8.png` |
| F18.search | Standalone /skills page | Cloud backend without unified agent profiles → /skills redirects to /agents locally; no Cloud backend | blocked | reverify | `evidence/F09.legacy-redirects/rv-8.png` |
| F18.search-history | Standalone /skills page | Cloud backend without unified agent profiles → /skills redirects to /agents locally; no Cloud backend | blocked | reverify | `evidence/F09.legacy-redirects/rv-8.png` |
| F18.toggle-error | Standalone /skills page | Cloud backend without unified agent profiles → /skills redirects to /agents locally; no Cloud backend | blocked | reverify | `evidence/F09.legacy-redirects/rv-8.png` |
| F18.use-skill | Standalone /skills page | Cloud backend without unified agent profiles → /skills redirects to /agents locally; no Cloud backend | blocked | reverify | `evidence/F09.legacy-redirects/rv-8.png` |
| F01.onboarding-acp-profile | Onboarding subscription agent then /agents | opencode-2 ACP Active on /agents → not run: needs an ACP subscription-agent onboarding; diff is the /settings/agents -> /agents URL swap, redirect and /agents list proven in F09 | not-run | reverify |  |
| F17.agent-uses-server | Agent form MCP card | per recipe → not run: entry is a mechanical swap of /mcp for the card open steps; card open+add+delete verified in F17.agent-card/delete-server | not-run | reverify |  |
| F17.custom-add-remote | Agent form MCP card | per recipe → not run: entry is a mechanical swap of /mcp for the card open steps; card open+add+delete verified in F17.agent-card/delete-server | not-run | reverify |  |
| F17.custom-edit | Agent form MCP card | per recipe → not run: entry is a mechanical swap of /mcp for the card open steps; card open+add+delete verified in F17.agent-card/delete-server | not-run | reverify |  |
| F17.enable-disable | Agent form MCP card | per recipe → not run: entry is a mechanical swap of /mcp for the card open steps; card open+add+delete verified in F17.agent-card/delete-server | not-run | reverify |  |
| F17.single-request-mutations | Agent form MCP card | per recipe → not run: entry is a mechanical swap of /mcp for the card open steps; card open+add+delete verified in F17.agent-card/delete-server | not-run | reverify |  |
| F17.stored-secret-reuse | Agent form MCP card | per recipe → not run: entry is a mechanical swap of /mcp for the card open steps; card open+add+delete verified in F17.agent-card/delete-server | not-run | reverify |  |
| F20.managed-enable | Managed app trust dialog Secrets settings link | link /settings/secrets lands on /agents → not run: needs Linux amd64 bridge fixture; change is a URL swap, and /settings/secrets -> /agents is proven in F09.legacy-redirects | not-run | reverify |  |
| F09.breakpoint-sweep | /settings at 767..1440 | hub below 1024 (725/426/478/681), main widths 767/468/520/723/424/840 → exact match, no overflow | pass | reverify | `evidence/F09.hub-resize-redirect/rv-11.png` |
| F09.command-menu-coverage | Ctrl+K Agent Context | one option, opens /settings/agent-context, menu closes → as expected | pass | reverify | `evidence/F09.command-menu-coverage/rv-4.png` |
| F09.entry-collapsed-rail | Collapsed rail settings icon | /settings/app, robot icon under New Chat → as expected | pass | reverify | `evidence/F09.entry-collapsed-rail/rv-2.png` |
| F09.entry-command-menu | Ctrl+K Settings group | 7 options, Settings->/settings/app, Agent settings->/agents, Secrets/MCP/LLM find Agent settings → all 7 targets matched; Secrets/MCP/LLM list only Agent settings | pass | reverify | `evidence/F09.entry-command-menu/rv-3.png` |
| F09.entry-deep-links | Composer + > Switch agent profile > Manage agent profiles; profile pill > Manage agents | /agents → both land on /agents. Recipe claimed Home has no LLM pill (count 0): wrong, pill shows deepseek-flash with a Manage agents link (/agents); recipe fixed. Banner/checklist deep links checked on a fresh no-LLM run separately | pass | reverify | `evidence/F09.entry-deep-links/rv-7.png` |
| F09.entry-deep-links | Fresh no-LLM run (2026-12-09T0945-95988c): Home Set up LLM banner; checklist configure-llm, configure-subscription-agent, customize-agent, connect-mcp | /agents with Agent setup has moved here banner → all five land on /agents | pass | reverify | `evidence/F09.entry-deep-links/rv-banner-agents.png` |
| F09.entry-gear | Sidebar gear; direct /settings | gear -> /settings/app, gear active, Back skips /settings → lands on /settings/app, aria-current=page, data-active true/false, back=/ | pass | reverify | `evidence/F09.entry-gear/rv-1.png` |
| F09.hub-resize-redirect | Phone hub then resize | widening -> /settings/app; 820/1023 hub; 1024 desktop → as expected | pass | reverify | `evidence/F09.hub-resize-redirect/rv-11.png` |
| F09.index-redirect | Direct URL /settings (desktop) | replaced by /settings/app → goto /settings -> /settings/app; back from gear entry lands on / | pass | reverify | `evidence/F09.entry-gear/rv-1.png` |
| F09.landmarks | /settings/agent-context, /settings/app, phone /settings | one main → count role=main 1 each | pass | reverify | `evidence/F09.phone-hub/rv-10.png` |
| F09.legacy-agent-redirect | Direct URL /settings/agent | replaced with /agents → goto -> /agents, back -> / | pass | reverify | `evidence/F09.legacy-redirects/rv-8.png` |
| F09.legacy-redirects | Direct URLs /settings/agents,/settings/llm(/),/settings/secrets,/settings/meta-llm,/settings/condenser,/mcp,/skills | each replaced with /agents; desktop and phone → all 8 -> /agents, back -> /, phone /settings/secrets and /mcp -> /agents; /customize -> /apps | pass | reverify | `evidence/F09.legacy-redirects/rv-8.png` |
| F09.page-header | Each settings nav page | H2 title + subline text → all 5 sublines match verbatim | pass | reverify | `evidence/F09.desktop-nav/rv-9.png` |
| F09.phone-back | Phone hub -> Verification -> Back | Back chevron aria-label Settings returns to hub → as expected | pass | reverify | `evidence/F09.phone-hub/rv-10.png` |
| F09.phone-hub | Phone /settings | hub: heading, 5 links, version, synced, no subtitle, no overflow → as expected; drawer gear -> /settings, drawer detached | pass | reverify | `evidence/F09.phone-hub/rv-10.png` |
| F09.tablet-selector | Tablet /settings/app compact nav | 5 links, select Runtime → 5 links; Runtime selected, button text Settings/Runtime | pass | reverify | `evidence/F09.tablet-selector/rv-12.png` |
| F14.agent-access | Secret created in card, new conversation | terminal observation True → True | pass | reverify | `evidence/F14.agent-access/rv-8.png` |
| F14.agent-request | request_secret card in conversation | card fields, save -> listed, saved message → as expected (cancel conversation and phone sub-checks not run) | pass | reverify | `evidence/F14.agent-request/rv-9.png` |
| F14.agent-request-replace | Third conversation requesting saved name | Edit secret disabled, masked required empty value; rename to OPENHANDS_AUTOMATION_API_KEY -> Add secret + Secret already exists; save -> PUT 200 + GET, saved → as expected (cancel and env equality sub-checks not run) | pass | reverify | `evidence/F14.agent-request-replace/rv-11.png` |
| F14.create | Secrets card > Add a Secret | inline form; saves before profile save; Cancel discards → form snapshot matched, QA_TMP_SECRET listed + in API without profile save, survives reload; cancel saved nothing | pass | reverify | `evidence/F14.create/rv-3.png` |
| F14.create | Cipher mismatch block (card add + Application Save) | 500 toast, add form stays open, secrets.json and settings.json unchanged → as expected; restore trap ran, doctor ok | pass | reverify | `evidence/F14.create/cipher-mismatch-2.png` |
| F14.create-validation | Card add form: duplicate, invalid, empty | Secret already exists; pattern message; Add disabled → as expected, nothing created | pass | reverify | `evidence/F14.create-validation/rv-5.png` |
| F14.delete | Card row trash | shared-config warning, red Delete rgb(154,38,22), Cancel keeps, Delete removes → exact warning text, colour match, cancel/confirm as expected | pass | reverify | `evidence/F14.delete/rv-6.png` |
| F14.delete-escape | Card row trash then Escape | modal closes, row stays → as expected | pass | reverify | `evidence/F14.delete/rv-6.png` |
| F14.list | Sidebar Agent > Add agent profile > Secrets card; default profile Edit | combobox No profile restriction, seeded key row with switch+Delete, hint, Add a Secret; default: note, no combobox → exact match; /settings/secrets -> /agents | pass | reverify | `evidence/F14.list/rv-1.png` |
| F14.phone | 390px agent form Secrets card add form | form x37 w306 inside viewport, no overflow → x37 w306 no overflow; insideViewport false until the form is scrolled into view (recipe ran bbox before scroll); recipe fixed to scroll the form first | pass | reverify | `evidence/F14.phone/rv-7.png` |
| F14.value-reveal | Card add form eye button | password/new-password; Show->text, Hide->password, no request, reopen masked → as expected | pass | reverify | `evidence/F14.value-reveal/rv-4.png` |
| F16.entry-points | Sidebar gear | gear opens /settings/app on desktop → as expected | pass | reverify | `evidence/F09.entry-gear/rv-1.png` |
| F16.manage-profiles-link | Application > Manage LLM profiles | href /agents, lands on /agents with >=1 agent-profile-row → href /agents, /agents, 1 row | pass | reverify | `evidence/F16.manage-profiles-link/rv-1.png` |
| F16.unsaved-discard | Application git name then Runtime link and back | stored openhands shown again, no dialog → value openhands, dialogs [] | pass | reverify | `evidence/F16.manage-profiles-link/rv-1.png` |
| F17.agent-card | Agents > Add agent profile > MCP servers card | scope selector, empty copy, Installed+Add custom, 56 tiles, 384px library box, no search/filter; add saved at once → exact; qa_card POST 201, card Reachable, listed in scope list and API without profile save | pass | reverify | `evidence/F17.agent-card/rv-5.png` |
| F17.breakpoint-sweep | /customize and agent MCP card at 767..1440 | hub <1024, /apps >=1024, Add custom visible, no overflow → as expected | pass | reverify | `evidence/F17.phone/rv-7.png` |
| F17.custom-validation | Card Add custom server validation | URL required/invalid/protocol/name messages → all four messages matched | pass | reverify | `evidence/F17.custom-validation/rv-10.png` |
| F17.customize-redirect | Sidebar Customize, /customize, Ctrl+K Customize; /mcp | /apps; /mcp -> /agents → all three land on /apps; /mcp -> /agents | pass | reverify | `evidence/F17.desktop-subnav/rv-1.png` |
| F17.delete-server | Card editor Delete (qa_card used in place of qa_broken) | shared-config warning, red Delete, Cancel keeps editor, Delete -> MCP server removed., gone from card+scope list+API → as expected | pass | reverify | `evidence/F17.delete-server/rv-6.png` |
| F17.desktop-subnav | /apps desktop aside | Customize, Plugins, Apps, synced text; no mcp/skills rows → exact; aria-current follows | pass | reverify | `evidence/F17.desktop-subnav/rv-1.png` |
| F17.mobile-hub | Phone /customize hub, drawer | Plugins, Apps, synced; Back to hub; drawer has Agent; tablet keeps hub; widen -> /apps → as expected | pass | reverify | `evidence/F17.mobile-hub/rv-3.png` |
| F17.phone | 390px MCP card, custom editor, Stripe install modal | fit, no overflow → card w306; editor and modal insideViewport, no overflow | pass | reverify | `evidence/F17.phone/rv-8.png` |
| F17.save-as-secret | Card GitHub tile install modal (Paper desktop only) | Also save as secret checked, row inside viewport → checked, inside, no overflow (themes/phone/Tavily install not run) | pass | reverify | `evidence/F17.save-as-secret/rv-9.png` |
| F17.tablet-selector | 820px /apps compact selector | Plugins + Apps, select navigates, present 768/1023, absent 767/1024 → as expected | pass | reverify | `evidence/F17.tablet-selector/rv-2.png` |
| F18.add-skill-modal | Skills card Add a skill | dialog Add a skill, example /add-skill ...code-review, Copy; Escape closes, card stays open → as expected | pass | reverify | `evidence/F18.add-skill-modal/rv-2.png` |
| F18.agent-card | Agents > Add agent profile > Skills card | 76 rows, add-javadoc/add-skill[checked] first, docker search -> docker+kubernetes, zzqq -> 0, hint + Add a skill → exact match | pass | reverify | `evidence/F18.agent-card/rv-1.png` |
| F18.phone | 390px Skills card, Add a skill modal, /customize hub | x16 w348 no overflow; hub Plugins+Apps only → as expected; modal full-screen no overflow | pass | reverify | `evidence/F18.phone/rv-4.png` |
| F18.toggle | Default profile Skills card: kubernetes switch + Save | not saved until Save, toast Profile "default" updated, public_skills holds it, persists on reopen → as expected; restored | pass | reverify | `evidence/F18.toggle/rv-3.png` |
| F18.toggle-local | Default profile Skills card: personal qa-hello off/on + Save | disabled_skills [qa-hello], activated_skills [] ; back on -> [qa-hello], QA-PONG-7731 → as expected. Row label reads 'Your skill', not 'User' as the map said: fixed in F18 | pass | reverify | `evidence/F18.toggle-local/rv-6.png` |
| F20.entry-points | Sidebar Customize; Ctrl+K Customize; Apps search | /apps; Apps finds nothing → as expected | pass | reverify | `evidence/F20.page/rv-1.png` |
| F20.page | /apps empty | heading, Build an app, Add app, notice, No apps installed → as expected | pass | reverify | `evidence/F20.page/rv-1.png` |
| F20.page-render | Rail app click then Agent link | title Hello from an extension \| OpenHands, then OpenHands on /agents → as expected | pass | reverify | `evidence/F20.rail-entry/rv-2.png` |
| F20.rail-entry | Enabled demo-page app rail | rail testids incl sidebar-agents-link before Customize → exact string match | pass | reverify | `evidence/F20.rail-entry/rv-2.png` |
| F22.setup-prerequisites | Templates > Custom automation card | Before you start, GitHub Optional, Manage integrations href /agents, Continue enabled; click -> /agents → as expected | pass | reverify | `evidence/F22.setup-prerequisites/rv-2.png` |
| F30.conversation-mentions | Gear -> Application -> Experimental | 7 switches on 1.67.0, mentions third, Marketplace last → switches: reactions, ask_user, mentions, message_edits, factories, projects, marketplace (toggle step not run) | pass | reverify | `evidence/F30.experimental-page/rv-1.png` |
