# Verification ledger — run 2026-12-22T0918-bcd508

Revision `337d35bc2ec284a4ccad06e14fa12874fe88a98f`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18810.

Checks: 34 — pass 19, fail 5, blocked 3, not-run 4, xfail 3, xpass 0. Families: 9.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F02 | 3 | 1 | 0 | 0 | 0 | 0 |
| F06 | 0 | 0 | 0 | 1 | 0 | 0 |
| F07 | 0 | 1 | 0 | 0 | 1 | 0 |
| F08 | 0 | 1 | 0 | 1 | 1 | 0 |
| F09 | 1 | 0 | 0 | 0 | 0 | 0 |
| F11 | 14 | 1 | 3 | 0 | 0 | 0 |
| F13 | 1 | 0 | 0 | 0 | 0 | 0 |
| F25 | 0 | 1 | 0 | 1 | 1 | 0 |
| F26 | 0 | 0 | 0 | 1 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F02.command-menu-search | Control+k search on /conversations | map: secret, mcp, llm, settings secret each leave 1 option (Agent settings); 13 after clear → secret and llm leave 2 (Agent settings + Provider connections); mcp and 'settings secret' leave 1; theme 1; secret automations/model 0; empty state, Enter no-op, Clear -> 13, keyboard wrap and hover as written. Map text stale, not a product bug | fail |  | `evidence/F02.command-menu-search/secret-two-options.png` |
| F07.delete-branch-keeps-source-planner | Branch > Delete, then source plan message | only branch deleted; planner kept → known bug #20972 (bug run xfail) narrative confirmed: DELETE planner (200) before DELETE branch (200); planner [null]; source sub_conversation_ids []; plan message Failed to send, 404 Conversation not found: <planner-id> | fail |  | `evidence/F07.delete-branch-keeps-source-planner/source-plan-failed.png` |
| F08.files-open-before-mount | chat file link after reload, drawer closed | 3 tabs → known bug #20977 (bug run xfail): strip 1; filesTabOpenPaths now ["src/calc.py"]; another reload keeps only that tab; with drawer open the link adds alongside README.md | fail |  | `evidence/F08.files-open-before-mount/chat-link-after-reload.png` |
| F11.row-menu | /agents row ... | menu Bulk add/Edit/Delete; focus moves to Bulk add → known failure #20795 reproduced: focus stays on trigger, ArrowDown no-op; Tab->Bulk add, ArrowDown->Edit, Enter opens Edit; Escape and outside click close | fail |  | `evidence/F11.row-menu/open-focus-on-trigger.png` |
| F25.add-agent-server | Add Backend > Agent-server > Local, own host, empty key | Invalid API key error → known bug #20973 (bug run xfail): probes GET /api/settings 200, /server_info 200; modal closes; QA_Keyless_Self active with red dot; Unauthorized + Request failed with status code 401 toasts; most requests 401 (unauthenticated /server_info, /api/automation/health, sdk-version still 200) | fail |  | `evidence/F25.add-agent-server/keyless-own-host-toasts.png` |
| F11.agent-uses-connection | linked profile conversation | pong via connection key → needs a real DeepSeek key stored in a connection; not allowed by task | blocked |  |  |
| F11.cloud-gating | Cloud backend | gated section → no Cloud account | blocked |  |  |
| F11.create | Router editor > Add connection | recipe fills DEEPSEEK_API_KEY into a connection → blocked by instruction (no real key in connections). With dummy key QA_dummy_key_create: toast created, modal closed, meta-profile-router-connection = 'QA_deepseek (deepseek)', no key in API body | blocked |  | `evidence/F11.create/router-picker-selected.png` |
| F06.error-events | map Gotcha review (issue text only) | Known-issue gotcha matches linked issue → gotcha text matches issue body (#20984/#20974/#20976/#20975); not drivable here as the gotcha states (electron dist absent; standin accepts one placeholder token) | not-run |  |  |
| F08.commit-rows | map Gotcha review (issue text only) | Known-issue gotcha matches linked issue → gotcha text matches issue body (#20984/#20974/#20976/#20975); not drivable here as the gotcha states (electron dist absent; standin accepts one placeholder token) | not-run |  |  |
| F25.digitalocean-agents | map Gotcha review (issue text only) | Known-issue gotcha matches linked issue → gotcha text matches issue body (#20984/#20974/#20976/#20975); not drivable here as the gotcha states (electron dist absent; standin accepts one placeholder token) | not-run |  |  |
| F26.desktop-boot-splash | map Gotcha review (issue text only) | Known-issue gotcha matches linked issue → gotcha text matches issue body (#20984/#20974/#20976/#20975); not drivable here as the gotcha states (electron dist absent; standin accepts one placeholder token) | not-run |  |  |
| F07.delete-branch-keeps-source-planner | known bug: default | ["d59e5087-a422-472e-a5fc-b42838f310fb"] → [] | xfail | known bug reproduced at its marked assertion | `evidence/known-bugs/F07.delete-branch-keeps-source-planner-default-1797931683647-1.json` |
| F08.files-open-before-mount | known bug: chat-link-after-reload | 3 → 1 | xfail | known bug reproduced at its marked assertion | `evidence/known-bugs/F08.files-open-before-mount-chat-link-after-reload-1797931732827-1.json` |
| F25.add-agent-server | known bug: keyless-own-host | 1 → 0 | xfail | known bug reproduced at its marked assertion | `evidence/known-bugs/F25.add-agent-server-keyless-own-host-1797931767184-1.json` |
| F02.command-menu-items | Control+k from /conversations | 13 options in 3 groups incl. Provider connections; condenser/model router 0; each item routes; menu closes → 13 options exactly as listed; all 12 routes reached, menu count 0 (New chat from /conversations is vacuous URL-wise; click path from /settings/app proved it) | pass |  | `evidence/F02.command-menu-items/all-items.aria.txt` |
| F02.command-menu-phone | Phone drawer > command menu trigger | 12 options, focus search, inside viewport, Escape keeps drawer, Ctrl+K works, agent settings -> /agents closes drawer → as written | pass |  | `evidence/F02.command-menu-phone/open.png` |
| F02.command-menu-toggle-sidebar | Control+k > toggle / sidebar; phone | collapsed true then false; phone 12 options, toggle -> No commands found, sidebar 0 → as written | pass |  | `evidence/F02.command-menu-toggle-sidebar/phone-no-toggle.png` |
| F09.entry-command-menu | Control+k from / | 9 Settings options in order, each routes; Secrets/MCP -> Agent settings only; LLM -> + Provider connections; LLM profiles/Model Router/Condenser none → as written (note: lowercase 'secret' matches Provider connections too, 'Secrets' does not) | pass |  | `evidence/F09.entry-command-menu/llm-search.png` |
| F11.add-models | /agents row ... > Bulk add | provider/connection preset, note, 14 checked, Select all -> 0, pick 2 -> Added 2 profiles, row 2 model(s), linked → as written | pass |  | `evidence/F11.add-models/row-2-models.png` |
| F11.command-menu | Command menu (Control+k) > Provider connections | Settings group after Agent settings; terms connection/provider/api key/credential only it; LLM/secret with Agent settings; Enter -> /agents closed; section top 1064 with 16 profiles from / and on /agents → as written (visible label renders GO uppercase via CSS; accessible name 'Go') | pass |  | `evidence/F11.command-menu/lands-on-top-with-16-profiles.png` |
| F11.create-cancel | Router editor > Add connection > Cancel/Escape/backdrop | closes without creating; reopen empty; router keeps values → as written | pass |  | `evidence/F11.create-cancel/after-backdrop.png` |
| F11.create-error | Router editor > Add connection, 130-char name | modal stays open; toast String should have at most 128 characters → as written | pass |  | `evidence/F11.create-error/too-long.png` |
| F11.create-validation | Agent form > Model Router > Custom > Add connection | focus Name; Save disabled until name+picked provider+nonblank key; unpicked text reverts; Enter no submit → as written (revert happens a moment after blur) | pass |  | `evidence/F11.create-validation/filled.png` |
| F11.delete | /agents 2nd row ... > Delete | focus Cancel, Escape keeps, confirm toasts deleted and removes row/API → as written | pass |  | `evidence/F11.delete/deleted.png` |
| F11.delete-in-use | /agents row ... > Delete | confirm copy without links; refusal toast naming deepseek-chat, deepseek-v3; dialog stays; after deleting profiles row 0 model(s) w/o reload and delete succeeds → as written; note: leaving agent form via sidebar also toasts 'No profile changes to save' | pass |  | `evidence/F11.delete-in-use/refused.png` |
| F11.edit | /agents row ... > Edit | prefilled name/provider, blank password key, blank-name disables Save, Escape/Cancel discard, PATCH without api_key, empty base_url -> null → all as written; PATCH body {display_name,provider,base_url} then base_url:null, API null | pass |  | `evidence/F11.edit/renamed-row.png` |
| F11.list | Sidebar Agents (/agents direct URL) | Provider connections section with empty-state copy below Available Profiles; absent in agent form → Exact copy; section after profile rows; count 0 inside form | pass |  | `evidence/F11.list/empty-state-desktop.png` |
| F11.phone | Router editor Add connection at 390px | x 20, 351 wide, inside, no overflow → x 19.5 (map rounds to 20), width 351, insideViewport true | pass |  | `evidence/F11.phone/connection-modal-phone.png` |
| F11.provider-picker | Add provider connection > Provider | Verified Models / Other Models; starts OpenHands\|Anthropic\|OpenAI\|Mistral AI\|Gemini\|deepseek; filters → as written; 'deeps' -> deepseek only | pass |  | `evidence/F11.create-validation/filled.png` |
| F11.rotate | /agents row ... > Edit > API Key | PATCH ends api_key redacted 20 chars; api_key_set true; later updated_at; reopen blank → as written (updated_at 1797931228->1797931235) | pass |  | `evidence/F11.rotate/reopened-blank.png` |
| F11.section-add | /agents > Add connection | modal, focus Name, toast created, row QA_conn_a/deepseek/0 model(s), api_key_set true → as expected; empty state gone; title=QA_conn_a | pass |  | `evidence/F11.section-add/created-row.png` |
| F11.section-phone | /agents at 390px | add dialog x19.5 w351 no overflow; row 346 wide, name truncates with title, provider d…; menu/edit/delete inside viewport; drawer command menu connection -> /agents closes drawer → as written (provider span clientWidth 25 of 65 -> ellipsized) | pass |  | `evidence/F11.section-phone/row.png` |
| F13.list | Sidebar Agents from / | header/banner/profiles then Provider connections section; default row; menu 8px below, right aligned (desktop+phone); redirects; settings nav → all as written; row reads default/deepseek-flash/Active/Edit after preset; trigger bottom 307 menu top 315 right 1245 both (phone 407/415, 351) | pass |  | `evidence/F13.list/agents-page-desktop.png` |
