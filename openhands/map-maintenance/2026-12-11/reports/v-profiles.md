# Verification ledger — run 2026-12-11T0919-80d552

Revision `b3627e008a2bacd347d402a8916919ecb77e3dcc`, local mode, Agent Server 1.68.0, base http://127.0.0.1:18810.

Checks: 14 — pass 8, fail 5, blocked 1, not-run 0, xfail 0, xpass 0. Families: 3.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F05 | 3 | 5 | 0 | 0 | 0 | 0 |
| F13 | 4 | 0 | 1 | 0 | 0 | 0 |
| F14 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F05.agent-profile-pill | Home phone popover (#20488) | insideViewport true → x 68 width 358 insideViewport false (known bug signature matched) | fail | known #20488 | `evidence/F05.agent-profile-pill/home-combined-picker-phone-2.png` |
| F05.overflow-menu | conversation narrow Model submenu (#18063) | rows insideViewport true → default row x269 w210, Add LLM Profile y726: insideViewport false (known #18063); switching and Escape/focus all as recipe | fail | known #18063 | `evidence/F05.overflow-menu/model-submenu-narrow.png` `evidence/F05.overflow-menu/escape-narrow.gif` |
| F05.overflow-menu | Home narrow Model submenu (#20562) | SWITCH AGENT PROFILE, LLM PROFILE, Manage agents → Model / AVAILABLE PROFILES / deepseek-flash / deepseek/deepseek-flash / Manage agents (matches Known failure text exactly) | fail | known #20562 | `evidence/F05.overflow-menu/home-narrow-model-submenu.png` |
| F05.plus-menu | Home + after conversation (desktop) | Home + menu: Switch agent profile, Macros, Show Available Skills, Add Files and Images → Lists Show Agent Tools & Metadata; clicking opens previous conversation's system message dialog on Home; reload clears it; fresh / correct | fail | #TBD-home-stale-agent-tools; pre-existing at BASE 4d99a94 | `evidence/F05.plus-menu/home-plus-after-conversation.png` `evidence/F05.plus-menu/home-stale-agent-tools-dialog.png` `evidence/F05.plus-menu/home-plus-after-reload.png` `evidence/F05.plus-menu/home-plus-fresh.png` |
| F05.plus-menu | Home + after conversation (phone drawer) | no Show Agent Tools & Metadata on Home → same stale row and dialog at 390x844 | fail | #TBD-home-stale-agent-tools | `evidence/F05.plus-menu/home-plus-after-conversation-phone.png` `evidence/F05.plus-menu/home-stale-agent-tools-dialog-phone.png` `evidence/F05.plus-menu/home-plus-fresh-phone.png` |
| F13.instance-availability | Cloud / self-hosted |  →  | blocked | needs signed-in Cloud session / OpenHands Enterprise instance |  |
| F05.agent-profile-pill | Home pill + popover, Escape, Manage agents, empty conv pill, started conv | D/deepseek-flash; SWITCH AGENT PROFILE/LLM PROFILE 1/Manage agents; empty conv AVAILABLE PROFILES...; started counts 0 → as expected | pass |  | `evidence/F05.agent-profile-pill/home-combined-picker-open.png` `evidence/F05.agent-profile-pill/empty-conversation-pills.png` |
| F05.agent-profile-pill | New Chat after conversation (desktop block + phone drawer) | home-agent-icon count 1, popover has SWITCH AGENT PROFILE → count 1 desktop (after empty No workspace conv) and phone drawer (after started conv); popover reads SWITCH AGENT PROFILE | pass |  | `evidence/F05.agent-profile-pill/new-chat-after-conversation.png` `evidence/F05.agent-profile-pill/new-chat-after-conversation-phone.png` |
| F05.plus-menu | conversation + menu, Home goto /, phone bbox, macros, Escape | recipe testids/text; add-llm insideViewport true; fix-readme fills without sending; focus back on chat-plus-button → as expected (8 rows in conversation; Home 4 rows; bbox x21 w239 inside; user-message 1->1) | pass |  | `evidence/F05.plus-menu/menu-phone.png` `evidence/F05.plus-menu/home-plus-fresh.png` |
| F13.available-llms | Default LLM radio desktop + phone 390/320 | recipe values; radios x242-258 vs names end 230 at 390, x172-188 vs 160 at 320, ellipsis, no overflow, name click toggles switch, default persists → all matched exactly; note: unticking All LLM profiles switched deepseek-pro (the launch LLM) off and moved default to deepseek-flash | pass |  | `evidence/F13.available-llms/two-on-default-radio.png` `evidence/F13.available-llms/default-reopened.png` `evidence/F13.available-llms/phone-default-radio.png` `evidence/F13.available-llms/phone-default-reopened.png` `evidence/F13.available-llms/phone-320-default-radio-2.png` |
| F13.instance-availability | Local backend | agent-profile selection on, submenu lists profiles, no web-client/config request, sidebar-agents-link 1, /agents stays → as expected (chat-input-agent-profile count 1 but hidden); Cloud flags curl: cloud/false/null | pass |  | `evidence/F13.instance-availability/local-switch-submenu.png` |
| F13.llm-pill-precedence | New Chat after conversation (desktop block) | home-agent-icon 1, no Add LLM Profile, SWITCH AGENT PROFILE → 1; 0; popover SWITCH AGENT PROFILE/D default/LLM PROFILE 1/deepseek-flash/Manage agents | pass |  | `evidence/F13.llm-pill-precedence/new-chat-after-conversation.png` |
| F13.project-profiles | Projects on: Home pill (desktop+phone), + submenu, empty conv pill, launch refused, /agents badge+reason (desktop+phone), Projects off | reserved profiles hidden, pill keeps PC, toast + no conversation + draft kept, badge 2, Set as active disabled with reason; off: badge 0 and both listed → all as expected; toast 'project-coordinator is kept for Projects. Choose another agent profile to start a chat.'; conv count 5->5; reason bbox inside 390 | pass |  | `evidence/F13.project-profiles/home-reserved-hidden.png` `evidence/F13.project-profiles/home-reserved-hidden-phone.png` `evidence/F13.project-profiles/launch-refused.png` `evidence/F13.project-profiles/set-active-disabled.png` `evidence/F13.project-profiles/set-active-disabled-phone.png` `evidence/F13.project-profiles/empty-conversation-reserved-hidden.png` `evidence/F13.project-profiles/projects-off.png` |
| F14.phone | Agent card at 390 + long secret name | form x37 w306 inside; long name bbox inside, scrollWidth ~479 vs clientWidth 222, page scrollWidth 390; full name at desktop → x37 w306 inside, no overflow; long name x85 w222 scrollWidth 479 > 222, page 390; OPENHANDS_AUTOMATION_API_KEY 235>222; desktop width 479 full | pass |  | `evidence/F14.phone/agent-card.png` `evidence/F14.phone/agent-card-long-name.png` `evidence/F14.phone/agent-card-long-name-desktop.png` |
