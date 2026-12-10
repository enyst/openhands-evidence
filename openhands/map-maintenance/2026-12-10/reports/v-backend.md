# Verification ledger — run v-backend

Revision `68a75df3d050918a9b13c9d633c4f9ea0be82629`, local mode, Agent Server 1.68.0, base http://127.0.0.1:18800.

Checks: 7 — pass 7, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 6.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F15 | 1 | 0 | 0 | 0 | 0 | 0 |
| F19 | 2 | 0 | 0 | 0 | 0 | 0 |
| F22 | 1 | 0 | 0 | 0 | 0 | 0 |
| F25 | 1 | 0 | 0 | 0 | 0 | 0 |
| F26 | 1 | 0 | 0 | 0 | 0 | 0 |
| F30 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F15.profile-behavior | Sidebar Agents -> row Edit button (agent-profile-edit) | Row Edit button aria-label 'Edit QA_f15'; reopen shows max_size 120, critic on, save disabled → aria-label 'Edit QA_f15'; 10/10 reload+Edit reopens: max_size 120, critic_enabled true, save disabled (#18810 not seen in 10, map says 2 of 8) | pass | reviewer v-backend; sidebar label is Agents | `evidence/F15.profile-behavior/reopen-edit-button.png` |
| F19.page | Sidebar Customize -> /apps -> Plugins | sidebar-skills-link lands on /apps; Plugins page, 9 cards → lands on /apps (local backend); /marketplace with Marketplace experimental on; Plugins h2, description, 9 cards | pass | reviewer; /mcp branch (non-local backend) not driven | `evidence/F19.page/catalog.png` `evidence/F19.page/customize-marketplace-on.png` |
| F19.page | Command menu Plugins -> Customize -> /apps -> Plugins | one option Customize..., Enter lands /apps → as expected | pass |  | `evidence/F19.page/cmdk-plugins.png` |
| F22.templates-search | /automations/templates?q=tavily | search box prefilled tavily, 1 card research-brief-writer → value tavily, 1 card research-brief-writer at desktop and 390px; base search/no-match/clear also as written (29 cards) | pass |  | `evidence/F22.templates-search/q-param.png` `evidence/F22.templates-search/q-param-phone.png` |
| F25.manage-backends | Backend selector > Manage backends | version v1.68.0 on a default launch → Local row reads v1.68.0 (doctor: agent-server 1.68.0) | pass | only the version text checked; QA_Second not added | `evidence/F25.manage-backends/list-version.png` |
| F26.runtime-services | Pinned Agent Server version (source) | SDK 1.68.0 pinned; acp_agent start_new_session + SIGTERM/SIGKILL group shutdown → config/defaults.json versions.agentServer 1.68.0 (automation 1.39.2); doctor 1.68.0; v1.68.0 acp_agent.py has start_new_session, _shutdown_runtime SIGTERM then SIGKILL via killpg | pass | source/doctor check; live ACP not driven; docker-image skipped per instructions |  |
| F30.conversation-mentions | Settings > Experimental | seven features on Agent Server 1.68.0, mentions third; toggle persists → server 1.68.0; order reactions, decision cards, mentions, message edits, factories, projects, marketplace; body.2.enabled true, checked after reload; turned off again | pass | F05/F06 mention bullets not re-run (unchanged) | `evidence/F30.conversation-mentions/switch-on.png` |
