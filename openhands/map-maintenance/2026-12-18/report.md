# Map maintenance 2026-12-18 — evidence ledgers

AI-generated on behalf of Engel Nyst (@enyst). Delta pass main@600819f..main@2ffc889 (OpenHands/OpenHands), served revision 11e4eabff (src identical to 2ffc889), Agent Server 1.73.1, automation 1.43.1, Canvas 1.55.0. Four fresh stacks; the last one is an independent re-run of the new recipes.

---

## Verification ledger — run 2026-12-18T0858-372cec

Revision `11e4eabffdc91aeb8a9dab728070e955067711a0`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18800.

Checks: 3 — pass 3, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 2.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F21 | 2 | 0 | 0 | 0 | 0 | 0 |
| F30 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F21.pending-count | /automations grid card | status strip shows clock + 'N Pending' while runs are queued → 'Pending · 2 Pending' with status_counts {PENDING:2} | pass |  | `evidence/F21.pending-count/grid2.png` |
| F21.pending-count | /automations list row | row meta adds '· N Pending' while runs are queued; gone when nothing is queued → 'Pending · 3 Pending' with {PENDING:3}; count 0 once all COMPLETED (no reload needed) | pass |  | `evidence/F21.pending-count/list-2.png` |
| F30.open | /settings/experimental | one switch per server feature in server order → Agent Server 1.73.1: Decision cards, Message edits, Factories, Factory dashboards, Projects, Marketplace | pass |  | `evidence/F30.list/experimental.png` |

---

## Verification ledger — run 2026-12-18T0903-72aa97

Revision `11e4eabffdc91aeb8a9dab728070e955067711a0`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18820.

Checks: 13 — pass 13, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 6.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F09 | 1 | 0 | 0 | 0 | 0 | 0 |
| F21 | 8 | 0 | 0 | 0 | 0 | 0 |
| F23 | 1 | 0 | 0 | 0 | 0 | 0 |
| F25 | 1 | 0 | 0 | 0 | 0 | 0 |
| F26 | 1 | 0 | 0 | 0 | 0 | 0 |
| F32 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F09.landmarks | /settings/app main scroll shell | main has settings-page-scroll-gutter; getComputedStyle(main).scrollbarGutter === 'stable' → MAIN.settings-page-scroll-gutter gutter=stable overflowY=auto (settingsLayoutMainScrollClassName); also /agents (agent profiles, settingsLikeMainScrollClassName) main gutter=stable | pass |  | `evidence/F09.landmarks/settings-app-gutter.png` |
| F21.card-grid | /automations grid after importing Alpha+Beta | names, prompts, pills (pull_request.opened+GitHub; 0 0 1 1 *), No activity yet, Runs 0 / Recent success — / Avg. duration —, Play disabled; JiraDC card 'comment_created Jira Data Center' with Jira logos; list row 'QA_F21 JiraDC / comment_created / Jira Data Center / No activity yet' → as expected; Jira logo x2; list row text QA_F21 JiraDC\ncomment_created\nJira Data Center\nNo activity yet | pass |  | `evidence/F21.card-grid/grid.png` `evidence/F21.card-grid/dc-source-labels.png` |
| F21.card-grid | Settings > Application > Color Theme OpenHands-Neutral (dark) > /automations grid | extension pill (dark:bg-extension-module-pill-overlay) background rgba(255, 255, 255, 0.04) → pills 'Every day at 9:00 AM', '0 0 1 1 *', 'pull_request.opened', 'GitHub' all computed backgroundColor rgba(255, 255, 255, 0.04) | pass |  | `evidence/F21.card-grid/dark-pills.png` |
| F21.list-row | /automations view toggle > List | 2 rows; localStorage 'list'; row 'QA_F21 Alpha / 0 0 1 1 * / <relative time> / <status>'; aria-label 'QA_F21 Alpha <status>'; Escape closes view menu → count 2; 'list'; innerText 'QA_F21 Alpha\n0 0 1 1 *\n·\n2m ago\n·\nSuccessful\nSuccessful' (map text omits the · separators and the repeated status); aria-label 'QA_F21 Alpha Successful'; menu count 1 -> 0 after Escape | pass | Map wording is loose: actual innerText includes '·' separators and the status twice (Queued-runs bullet already shows that shape). | `evidence/F21.list-row/list.png` |
| F21.phone | /automations at 390x844 | main inside viewport, no h-overflow; mobile nav Templates and back; kebab menu inside viewport, flipped above kebab → insideViewport true, pageHorizontalOverflow false; /automations/templates then /automations; menu box y426-662 above kebab y666, insideViewport true | pass |  | `evidence/F21.phone/dashboard.png` `evidence/F21.phone/kebab.png` |
| F21.row-tooltip | /automations list > hover Alpha row / Run now | 'QA_F21 Alpha / Trigger / 0 0 1 1 * / Status / Successful / Last run / <rel> / Task / <summary>'; Run now tooltip 'Run now' → row tooltip 'QA_F21 Alpha\nTrigger\n0 0 1 1 *\nStatus\nSuccessful\nLast run\n2m ago\nTask\nReplied with the requested single word "pong" without running tools.'; Run now tooltip 'Run now' (first read returned stale row tooltip; after hovering heading + 2s it read 'Run now', per Gotcha) | pass |  | `evidence/F21.row-tooltip/runnow-tip-2.png` |
| F21.run-now | /automations grid > Alpha Play | toast Automation dispatched, URL stays, strip Pending -> Running (phase) -> Successful, Total runs 1, conversation 'QA_F21 Alpha — <UTC>' → toast 'Automation dispatched'; strip 'Pending' + clock '1 Pending' (automation-pending-count=1) for ~15s, then 'Running / Installing dependencies' (pending-count 0), then 'Successful / Replied with the requested single word "pong" w… / Just now', Runs 1, Recent success 100%, Avg 19s; run-phase count 0 after success | pass |  | `evidence/F21.run-now/toast.png` `evidence/F21.run-now/successful.png` |
| F21.summary-hovercard | /automations grid > hover truncated summary | full summary → 'Replied with the requested single word "pong" without running tools.' | pass |  | `evidence/F21.summary-hovercard/hovercard.png` |
| F21.view-toggle | /automations view toggle | list view persists across reload → localStorage openhands-automations-view='list' after reload; 2 list rows | pass |  | `evidence/F21.list-row/list.png` |
| F23.run-logs-modal | /automations/<Pong id> > Runs row > View logs | dialog Logs: Run COMPLETED, Task Successful + summary + metadata, System 'No system issues reported.', tabs Output[selected]/Error; stdout starts '[setup] Fetching SDK version...' with '=== EXECUTION MODE ===' and 'mode: LOCAL'; sandbox-id 0; Error tab selects; Escape closes; only /api/bash/bash_events/search. Delta: active tab border-bottom = primary (non-transparent), inactive transparent → all as expected; URL unchanged; metadata { summary: 'Replied with the single word pong', message: 'pong' }; stdout includes 'Installing OpenHands SDK from PyPI (version: 1.73.1)'; sandbox_id null, count 0; active tab class 'border-(--oh-primary) text-contrast' computed border-bottom rgb(36, 28, 23) 2px, inactive 'border-transparent' rgba(0, 0, 0, 0); after click Error: Error sel=true rgb(36, 28, 23), Output rgba(0,0,0,0); Escape -> dialog count 0; network: 2x GET /api/bash/bash_events/search 200 | pass |  | `evidence/F23.run-logs-modal/output.png` `evidence/F23.run-logs-modal/error-tab.png` |
| F25.manage-backends | Sidebar backend selector > Manage Backends | row 'Connected Local v<version> <url> Connected Local' + Edit/Remove, Add Backend, Done; version = doctor's Agent Server version (map says v1.71.1 on a default launch); focus trapped; 4 close paths; focus back on selector → snapshot 'Connected Local v1.73.1 http://127.0.0.1:18820 Connected Local', Edit, Remove, Add Backend, Done; manage-backends-version-Local 'v1.73.1' (doctor: agent-server 1.73.1, pin 1.73.1); focus close->row->edit->remove->add->done->close all inDialog; Escape/backdrop/X/Done each count 0; focus back on selector combobox input | pass | Only the Local row arranged (no QA_Second second stack); map text 'v1.71.1 on a default launch' (and '1.71.1 on a default launch' in the Manage list bullet) is stale: now v1.73.1. | `evidence/F25.manage-backends/list.png` |
| F26.cli-info | node bin/agent-canvas.mjs --info; control-openhands status/doctor | Default stack versions match config/defaults.json (match), pin meets minimum →  | pass | Stale map sentence F26 line 181: 'In the pinned Agent Server (SDK 1.69.0, versions.agentServer in config/defaults.json; ...)' - pin is now 1.73.1. | `evidence/F09.landmarks/settings-app-gutter.png` |
| F32.list | Projects on > sidebar Projects > New project 'QA Gutter' > /projects/<id> | project page main (asideFreeMainScrollClassName) scrollbarGutter stable → MAIN hasUtility=true gutter=stable overflowY=auto on /projects/ca152570dcca42aa9a451d710526f62c; Projects turned off again afterwards (ask_user/message_edits stay on, as F32.entry says) | pass | Bare /projects is not a route (Page not found); only /projects/:projectId exists, so a project was created via the UI to reach it. | `evidence/F32.list/project-page-gutter.png` |

---

## Verification ledger — run 2026-12-18T0903-2c7cbd

Revision `11e4eabffdc91aeb8a9dab728070e955067711a0`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18810.

Checks: 10 — pass 7, fail 2, blocked 0, not-run 0, xfail 1, xpass 0. Families: 4.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F06 | 1 | 0 | 0 | 0 | 0 | 0 |
| F07 | 3 | 0 | 0 | 0 | 0 | 0 |
| F27 | 1 | 0 | 0 | 0 | 0 | 0 |
| F30 | 2 | 2 | 0 | 0 | 1 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F30.conversation-mentions | /settings/experimental | Conversation mentions switch (experimental-switch-conversation_mentions) → No conversation_mentions entry in API, no switch; list is Decision cards, Message edits, Factories, Factory dashboards, Projects, Marketplace | fail | Known failure #20697 still reproduces on Agent Server 1.73.1 | `evidence/F30.open/desktop.png` |
| F30.user-reacts | conversation d46ef305 ('Reply with exactly the word READY...'), hover last agent message | Add reaction (testid=add-reaction) count 1 → add-reaction count 0 (Copy to clipboard count 1; fork+copy icons shown); conversation_reactions not in GET /api/settings/experimental on Agent Server 1.73.1. bug run: xfail | fail | Known failure #20731 still reproduces on Agent Server 1.73.1 | `evidence/F30.user-reacts/no-add-reaction.png` |
| F30.user-reacts | known bug: no-add-reaction | 1 → 0 | xfail | known bug reproduced at its marked assertion; daily attempt 1 | `evidence/known-bugs/F30.user-reacts-no-add-reaction-1797584755803-1.json` |
| F06.virtualized-list | /conversations/ff7a4582 (165 user msgs via dummy qa-zeta profile + 5 tall/code msgs + 1 UI send), all pages loaded by scrolling to top | virtualized-message-list renders; height == --virtual-message-list-height; row transform == --virtual-message-row-transform; no overlapping rows; top shows first user msg; desktop + phone → desktop: list computed height 12568px == var 12568px (offsetHeight 12568), mid row idx85 var translateY(6412px) == matrix m42 6412 == top offset 6412; overlaps 0 at top/mid/bottom; top text 'qa virt 1' scrollTop 0; scroll-to-bottom button 1->0 and distance 0. phone 390px: same height/var, row idx84 translateY(6336px)==6336, overlaps 0, top 'qa virt 1', no horizontal overflow (390/390). Variable-height rows (tall/code) after UI send: list 13566px==var, overlaps 0. | pass | No map recipe covers virtualized-message-list (threshold 150 rows); arranged with model-free dummy profile per F06 older-history recipe | `evidence/F06.virtualized-list/desktop-top.png` `evidence/F06.virtualized-list/desktop-mid.png` `evidence/F06.virtualized-list/desktop-bottom.png` `evidence/F06.virtualized-list/phone-top.png` `evidence/F06.virtualized-list/phone-mid.png` `evidence/F06.virtualized-list/desktop-bottom-after-ui-send.png` |
| F07.agent-tools-modal | same conversation > Show Agent Tools & Metadata > System Message tab | system prompt pre (textColor=light) legible light/dark → Pre 'text-text-tertiary p-3', transparent bg over modal DIV. Paper: rgb(81,69,60) on rgb(248,240,225) (8.18). Dark: rgb(220,220,220) on rgb(40,40,40) (10.75). Text starts '<SOUL> You are OpenHands agent...' | pass |  | `evidence/F07.agent-tools-modal/paper-system-message.png` `evidence/F07.agent-tools-modal/dark-system-message.png` |
| F07.hooks-modal | same conversation > Show Available Hooks > expand Pre Tool Use 1 hook | Matcher terminal Commands true Type: command Timeout: 10s; command pre legible light/dark → Matcher terminal, Commands 'true', Type: command, Timeout: 10s. Pre 'bg-canvas-base text-text-tertiary border border-border'. Paper: rgb(81,69,60) on rgb(243,231,211) (7.58). Dark: rgb(220,220,220) on rgb(24,24,24) (12.95). | pass |  | `evidence/F07.hooks-modal/paper-hook-matcher.png` `evidence/F07.hooks-modal/dark-hook-matcher.png` |
| F07.skills-modal-project | conversation e7ab3b86 (qa-f07-repo with qa-f07-skill) > ... > Show Available Skills > expand qa-f07-skill | Project skills 1 + Public skills 15; Content pre (background=dark textColor=light) legible in light and dark → Snapshot: Project skills 1, qa-f07-skill AgentSkills, Public skills 15. Pre classes 'bg-canvas-base text-text-tertiary' (same as before refactor). Paper: color rgb(81,69,60) on rgb(243,231,211), contrast 7.58. OpenHands-Neutral (dark): rgb(220,220,220) on rgb(24,24,24), contrast 12.95. Legible both. | pass |  | `evidence/F07.skills-modal/paper-skill-content.png` `evidence/F07.skills-modal/dark-skill-content.png` |
| F27.info-modals-phone | phone 390px, chat-plus-button > show-skills/hooks/agent-tools | each box 351px wide at x 19.5, insideViewport true, no horizontal overflow → skills/hooks/system-message modal: x 19.5 width 351, insideViewport true, pageHorizontalOverflow false; pre colours as desktop Paper (7.58/7.58/8.18) | pass |  | `evidence/F27.info-modals-phone/skills.png` `evidence/F27.info-modals-phone/hooks.png` `evidence/F27.info-modals-phone/agent-tools.png` |
| F30.factory-dashboards | /settings/experimental: Factories + Factory dashboards on; /factories/<id> | new switch saves; nothing visible changes in Canvas yet (Overview is in open PRs) → both switches saved (API enabled:true). Factory page identical with factory_dashboards on vs off: nav 'QA Factory One / Automations', Dashboard heading + 4 overview-tile-* (these exist regardless of flag), no Overview nav item; /factories/<id>/overview = 'Page not found'. src has no reference to factory_dashboards. Both switches turned back off. | pass |  | `evidence/F30.factory-dashboards/factory-page-on.png` `evidence/F30.factory-dashboards/factory-page-dashboards-off.png` |
| F30.open | /settings/experimental | one switch per GET /api/settings/experimental entry, in order, plus notice → order ask_user, message_edits, factories, factory_dashboards (new: 'Factory dashboards' — 'Shows a factory's Overview: cards with the run totals of its automations. Needs Factories to be on.'), projects, marketplace; all off; notice present; no conversation_reactions/conversation_mentions | pass |  | `evidence/F30.open/desktop.png` |

---

## Verification ledger — run 2026-12-18T0917-bd7085

Revision `11e4eabffdc91aeb8a9dab728070e955067711a0`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18800.

Checks: 3 — pass 3, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 3.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F06 | 1 | 0 | 0 | 0 | 0 | 0 |
| F21 | 1 | 0 | 0 | 0 | 0 | 0 |
| F30 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F06.virtualized-list | /conversations/<id> with 166 refused user messages (dummy qa-zeta profile), scrolled to top 15 times | virtualized-message-list present (count 1); offsetHeight == --virtual-message-list-height; no overlapping rows at top/mid/bottom; top shows first message; scroll-to-bottom returns to newest; same at phone, no horizontal overflow; composer send keeps it virtual → Sends: 165 CLI sends in 211 s, 0 failures; 832 events. Plain list grew 20->140 bubbles over 12 top reaches; scroll 13 switched to virtual; scroll 15 reached 'qa virt 1'. count=1. Desktop: offsetHeight 12644 == style 12644px; top rows idx0-19 (qa virt 1..19), mid idx70-97, bottom idx148-166 (qa virt 166) after clicking scroll-to-bottom; 0 overlaps each; scrollHeight 12708 constant. Phone 390x844: same height 12644, 0 overlaps at top/mid/bottom, pageHorizontalOverflow false. Composer send 'qa virt 167': still virtual, 12720 == 12720px. CLI send while open: page dropped to plain list with 21 user messages (newest page), as the recipe says. | pass |  | `evidence/F06.virtualized-list/desktop-top.png` `evidence/F06.virtualized-list/desktop-mid.png` `evidence/F06.virtualized-list/desktop-bottom.png` `evidence/F06.virtualized-list/phone-top.png` `evidence/F06.virtualized-list/phone-bottom.png` `evidence/F06.virtualized-list/phone-after-composer-send.png` |
| F21.pending-count | Automate > Dashboard (list view, then grid view) after 3x API dispatch of QA_F21 Alpha | List row 'QA_F21 Alpha / 0 0 1 1 * / · / Pending / · / 3 Pending / Pending' while status_counts PENDING 3; grid status strip 'Pending' then '3 Pending'; automation-pending-count gone without reload once no PENDING → List row text exactly 'QA_F21 Alpha\n0 0 1 1 *\n·\nPending\n·\n3 Pending\nPending' (twice). Run 1: status_counts read 0.3 s after reload was already {RUNNING:3} (race); run 2: {COMPLETED:6,PENDING:3}. Grid: card strip 'Pending' '3 Pending', status_counts {COMPLETED:3,PENDING:3}. Indicator count went 1->0 without reload ~12-17 s after reload, while status_counts still said RUNNING 3 (runs left PENDING within ~1-3 s, not ~30 s). | pass |  | `evidence/F21.pending-count/list-run2.png` `evidence/F21.pending-count/grid.png` `evidence/F21.pending-count/list.png` |
| F30.factory-dashboards | Settings > Experimental: Factories + Factory dashboards switches; Factories > New factory; /factories/<id>/overview | Factory dashboards listed with its description, saves like other switches; factory page identical with flag on/off; /factories/<id>/overview Page not found → Switch text 'Factory dashboards / Shows a factory's Overview: cards with the run totals of its automations. Needs Factories to be on.'; API both enabled:true after clicks. QA Factory One page: role=main text byte-identical on vs off (Back to factories, Dashboard, 4 tiles 0/0/0/—, Filters, No automations in this factory yet); nav 'QA Factory One / Automations' both times. /factories/<id>/overview shows 'Page not found' with flag off and on. Factory deleted via kebab > Delete; both switches off. Preconditions keys confirmed: ask_user, message_edits, factories, factory_dashboards, projects, marketplace, all false on fresh run (Agent Server 1.73.1). | pass |  | `evidence/F30.factory-dashboards/factory-page-on.png` `evidence/F30.factory-dashboards/factory-page-off.png` `evidence/F30.factory-dashboards/overview-not-found.png` `evidence/F30.factory-dashboards/switches-on.png` |
