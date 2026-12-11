# Verification ledger — run 2026-12-11T0917-3e8ada

Revision `b3627e008a2bacd347d402a8916919ecb77e3dcc`, local mode, Agent Server 1.68.0, base http://127.0.0.1:18820.

Checks: 11 — pass 7, fail 0, blocked 4, not-run 0, xfail 0, xpass 0. Families: 5.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F02 | 2 | 0 | 2 | 0 | 0 | 0 |
| F03 | 1 | 0 | 1 | 0 | 0 | 0 |
| F17 | 1 | 0 | 1 | 0 | 0 | 0 |
| F31 | 1 | 0 | 0 | 0 | 0 | 0 |
| F32 | 2 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F02.command-menu-items | cloud | Agent settings left out on Cloud without consolidated Agents page → not driven | blocked | needs Cloud backend; source: command-menu.tsx uses useUnifiedAgentProfilesAvailability |  |
| F02.nav-links | cloud | Cloud: Agents link only with enable_unified_agent_profiles (self-hosted also enable_agent_profiles_page) → not driven | blocked | needs a Cloud backend whose web-client config toggles enable_unified_agent_profiles; source-checked use-agent-profile-availability.ts |  |
| F03.gitlab-relay-opt-in | cloud | availability probe, unchecked opt-in, Allow push, gitlab_broker read/read_write, reset on scope change → not driven | blocked | needs Enterprise org with GitLab relay set up and a private GitLab repo; source matches row (home-chat-launcher.tsx, gitlab-relay-opt-in.tsx, use-gitlab-relay-availability.ts) |  |
| F17.cloud-nav | cloud | Cloud with consolidated Agents page off: MCP Servers + external Skills link; on: gone → not driven | blocked | needs OpenHands Cloud backend; source extensions-navigation.tsx + use-agent-profile-availability.ts agree with row |  |
| F02.command-menu-items | desktop | local: 11 options incl. Agent settings, no Condenser/Model Router; each item navigates → 11 options as listed; condenser/model router 0; all 10 routes matched, menu closed; click path -> /conversations. Customize description still 'Browse skills, plugins, and integrations.' (known failure #20490 holds) | pass |  | `evidence/F02.command-menu-items/all-items-shot.png` |
| F02.nav-links | desktop | Agents link on local between New Chat and Customize, aria-current on /agents incl. /skills,/mcp redirects; Customize/Automate/logo per recipe; marketplace lands /marketplace → all recipe reads matched (aria-current page, bg-tertiary on /apps and /plugins, redirects to /agents, row count 0->1, /marketplace with aria-current page); experiment turned back off | pass |  | `evidence/F02.nav-links/agent-item-active.png` `evidence/F02.nav-links/customize-marketplace.png` |
| F03.gitlab-relay-opt-in | local | local Home: no gitlab-relay-opt-in, no gitlab-relay request → count 0, network total 0 at desktop and phone | pass |  | `evidence/F03.gitlab-relay-opt-in/home-local-desktop.png` `evidence/F03.gitlab-relay-opt-in/home-local-phone.png` |
| F17.cloud-nav | local-control | local: GitHub card shows only MCP form (no native tab); Customize aside has Plugins/Apps only → mcp-install-tab-native count 0, install modal 1; aside: Customize, Plugins, Apps, synced text | pass |  | `evidence/F17.cloud-nav/local-github-modal.png` |
| F31.turn-on | preconditions | Preconditions pin text: automation 1.39.3 with Agent Server 1.68.0 lists factories; switch starts off → run.json automation 1.39.3, agent-server 1.68.0; capabilities features include factories; experimental factories enabled=false | pass | precondition text check only; recipes unchanged |  |
| F32.create | desktop | worker select defaults to Project default (project-worker); lists profiles except project-coordinator/project-worker; server makes project-coordinator with first project; default -> no worker_agent_profile_id, selecting default -> its id → options [Project default (project-worker), default] before and after first Create; value ''; after first Create agent-profiles = default, project-coordinator; POST body 1 no worker id, project worker_agent_profile_id null; POST body 2 worker_agent_profile_id 56a79fb4-... = default's id; coordinator idle tagged project=<hex>, second coordinator working_dir = fixture | pass |  | `evidence/F32.create/new-dialog-first.png` `evidence/F32.create/second-dialog.png` |
| F32.create | phone | New project from drawer at 390px: x 19.5 w 351 insideViewport, no overflow; Create makes project; select options same → x 19.5 y 71 w 351 h 702 insideViewport true overflow false; options [Project default (project-worker), default]; QA F32 phone created | pass |  | `evidence/F32.create/phone-new-dialog.png` |
