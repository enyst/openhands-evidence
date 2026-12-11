# Verification ledger — run 2026-12-11T0900-286fff

Revision `b3627e008a2bacd347d402a8916919ecb77e3dcc`, local mode, Agent Server 1.68.0, base http://127.0.0.1:18820.

Checks: 24 — pass 22, fail 0, blocked 1, not-run 1, xfail 0, xpass 0. Families: 11.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F02 | 2 | 0 | 0 | 0 | 0 | 0 |
| F03 | 2 | 0 | 1 | 0 | 0 | 0 |
| F16 | 2 | 0 | 0 | 0 | 0 | 0 |
| F17 | 3 | 0 | 0 | 0 | 0 | 0 |
| F18 | 1 | 0 | 0 | 0 | 0 | 0 |
| F20 | 1 | 0 | 0 | 0 | 0 | 0 |
| F26 | 3 | 0 | 0 | 1 | 0 | 0 |
| F30 | 1 | 0 | 0 | 0 | 0 | 0 |
| F31 | 2 | 0 | 0 | 0 | 0 | 0 |
| F32 | 1 | 0 | 0 | 0 | 0 | 0 |
| F33 | 4 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F03.gitlab-relay-opt-in | Home > Open repository on a Cloud backend, private GitLab repo (#20362) | unchecked relay opt-in after availability probe, Allow push, gitlab_broker in start body → not reachable | blocked | needs a Cloud backend whose Enterprise organization has the GitLab relay enabled and a private GitLab repository; no Cloud account in this pass |  |
| F26.remote-backend | Cloud VS Code button (#20553) | Cloud editor opens with the runtime's own token → not driven | not-run | Cloud-only change; needs a Cloud backend with a sandbox on agent-server >=1.67.0. No F26 bullet describes how the Cloud editor opens; the local agent-server has no editor binary (F26 Gotchas), so no local VS Code open path to re-drive |  |
| F02.command-menu-items | Command menu (Control+k) on /agents, desktop, local backend | Navigation/Settings/Actions items incl. Agent settings -> /agents; 11 items on desktop → 11 options incl. 'Agent settings' href /agents; click landed on /agents | pass |  | `evidence/F02.command-menu/agent-settings-item-local.png` |
| F02.nav-links | Sidebar Agents link from /conversations; direct URLs /skills and /mcp (local backend) | sidebar-agents-link opens /agents with aria-current=page; /skills and /mcp redirect to /agents (#20579 local behavior unchanged) → click landed on /agents, aria-current page; /skills and /mcp each wait-url /agents; no app errors | pass |  | `evidence/F02.nav-links/agents-link-local.png` |
| F03.gitlab-relay-opt-in | Home / on local backend (#20362) | no GitLab relay option and no availability request on a local backend → gitlab-relay-opt-in count 0, open-repository-button 0, network filter gitlab-relay total 0 | pass |  | `evidence/F03.home-entry-points/home-local.png` |
| F03.home-entry-points | Direct URL / (local) | home-chat-launcher renders → launcher visible, no app errors | pass |  | `evidence/F03.home-entry-points/home-local.png` |
| F16.recommended-automations | Settings > Application (direct URL /settings/app), 1440x400 and phone | toggling the Show Recommended automations switch low on a scrolled settings page keeps the scroll container's scrollTop (#20561) → desktop container scrollTop 120 before/after click and Space, switch toggled true->false->true; phone main scrollTop 300 before/after two clicks; hidden input sits inside its label (input top 313 vs label 302) | pass |  | `evidence/F16.recommended-automations/switch-toggle-scroll-kept.png` `evidence/F16.recommended-automations/switch-toggle-scroll-kept-phone-2.png` |
| F16.running-versions | Direct URL /settings/app > Running versions (local) | nine rows with versions; pins agent-canvas 1.53.0, agent-server 1.68.0, automation 1.39.3, extensions 0.46.0 (#20549, #20566) → agent-canvas 1.53.0, typescript-client 1.68.0, extensions 0.46.0, agent-server/sdk/tools/workspace 1.68.0, automation 1.39.3, sdk (automation) 1.68.0; Save Changes disabled | pass |  | `evidence/F16.running-versions/versions.png` |
| F17.agent-card | /agents > Add agent profile > MCP servers card (local) | scope selector, empty notice, Installed + Add custom server, Library → card shows 'You have not configured any MCP servers yet.', Installed, Add custom server, Library (GitHub, Slack, Tavily...) | pass |  | `evidence/F17.agent-card/mcp-card-local.png` |
| F17.customize-redirect | Sidebar Customize from /conversations; command menu 'MCP' (local) | Customize -> /apps with canvas-extensions-screen; MCP lists only Agent settings; /mcp -> /agents → landed /apps, canvas-extensions-screen 1; typing MCP lists only Agent settings; /mcp -> /agents (F02 row) | pass |  | `evidence/F17.customize-redirect/apps-local.png` |
| F17.mobile-hub | /customize at phone 390x844 (local) | hub with Plugins and Apps rows and synced-from badge (no MCP/Skills rows locally, #20579) → hub text Customize, Plugins, Apps, synced from Local backend | pass |  | `evidence/F17.mobile-hub/hub-phone.png` |
| F18.agent-card | /agents > Add agent profile > Skills card, search docker (local) | rows filtered by name: docker and kubernetes, hint, Add a skill → docker Catalog, kubernetes Catalog, hint, Add a skill; hint still names the Skills page (#20490 known failure unchanged) | pass |  | `evidence/F18.agent-card/skills-card-local.png` |
| F20.page | Direct URL /apps (local) | title, description, Build an app link, Add app, trust notice, Installed apps, empty text → all present; nav Customize/Plugins/Apps; 'No apps are installed on this backend.'; no app errors | pass |  | `evidence/F20.page/apps-page.png` |
| F26.cli-info | node bin/agent-canvas.mjs --version / --info | package version and pins match config/defaults.json (#20549, #20566) →  | pass |  |  |
| F26.cli-info | node bin/agent-canvas.mjs --version and --info | package version and pins match config/defaults.json (#20549, #20566) → version prints 1.53.0; info lists agent-canvas 1.53.0, agent-server 1.68.0, automation 1.39.3, minimum 1.63.1; helm Chart appVersion 1.53.0; doctor agent-server matches pin 1.68.0 | pass | re-recorded: the previous row's actual text was lost to argument parsing |  |
| F26.lan-http-origin | $OH_VERIFY_LAN_URL (http://lan.openhands.test:18820) Home composer | insecure context works: conversation starts and reply arrives → secure false, randomUUID/clipboard undefined; conversation finished, agent-message pong, appErrors 0, no error toast | pass |  | `evidence/F26.lan-http-origin/conversation.png` |
| F30.open | Direct URL /settings/experimental (local) | one switch per server feature in API order, notice below → 7 switches conversation_reactions, ask_user, conversation_mentions, message_edits, factories, projects, marketplace = GET order; notice text matches; no app errors | pass |  | `evidence/F30.list/experimental-page.png` |
| F31.hidden-when-off | Home rail and direct URL /factories, factories off (local) | no sidebar-factories-link; /factories shows factories-unsupported text → count 0; 'This automation service does not support factories.'; no app errors | pass |  | `evidence/F31.hidden-when-off/direct-url.png` |
| F31.hidden-when-off | api GET /api/automation/v1/capabilities (precondition) | pinned automation lists factories → automation 1.39.3 (sdk 1.68.0) features include factories | pass |  |  |
| F32.create | Rail Projects button (first) and sidebar + (second), desktop and phone drawer; projects switch on (local) | #20552: worker profile select offers 'Project default (project-worker)' then agent profiles, never Projects' own project-coordinator/project-worker; Create makes the project → before: [Project default (project-worker), default]; Create -> /conversations/<coordinator>, project-coordinator profile now exists; reopened (desktop and phone) options still [Project default (project-worker), default]; phone modal x 19.5 w 351 insideViewport true. Project deleted afterwards. | pass |  | `evidence/F32.create/new-project-worker-default.png` `evidence/F32.create/worker-options-reserved-hidden.png` `evidence/F32.create/worker-options-phone.png` |
| F33.gate | Direct URL /marketplace and /customize with marketplace switch off (local) | /marketplace redirects to /agents, no /api/marketplaces request; Customize -> /apps → /marketplace landed /agents, /api/marketplaces total 0; /customize -> /apps, navbar Customize/Plugins/Apps | pass |  | `evidence/F33.gate/gate-off-local.png` |
| F33.install-state | /marketplace > Add skill card > panel Manage | Manage for an installed skill opens /agents (unified Agents UI locally, #20579) → panel action Manage; click landed /agents | pass |  | `evidence/F33.install-state/skill-manage-to-agents.png` |
| F33.page | Direct URL /marketplace with marketplace switch on (local) | page with Add marketplace and kind tabs (extensions 0.46.0: 169,56,72,9,3,29) → tabs All 169, MCP 56, Skills 72, Plugins 9, Apps 3, Templates 29 | pass |  | `evidence/F33.page/page-local.png` |
| F33.phone | Direct URL /customize at phone (390x844), marketplace on | Customize opens /marketplace (no hub) → /customize -> /marketplace | pass |  | `evidence/F33.phone/customize-phone.png` |
