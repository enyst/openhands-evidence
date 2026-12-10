# Verification ledger — run v-composer

Revision `0fe9e21fb998fb11c6fec5192d43d5ad3d4be819`, local mode, Agent Server 1.68.0, base http://127.0.0.1:18830.

Checks: 18 — pass 4, fail 9, blocked 2, not-run 0, xfail 3, xpass 0. Families: 4.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F03 | 2 | 2 | 0 | 0 | 0 | 0 |
| F05 | 2 | 7 | 0 | 0 | 3 | 0 |
| F06 | 0 | 0 | 1 | 0 | 0 | 0 |
| F29 | 0 | 0 | 1 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F03.open-workspace-dialog | fresh tab, workspace dropdown ArrowDown then Tab | focus stays in dialog → row selected (qa-f03-repo), menu hidden, activeElement BODY (#20029 as mapped; 2 fresh-tab runs desktop) | fail |  | `evidence/F03.open-workspace-dialog/tab-from-row-desktop.png` |
| F03.recommended-automations-rail | rail card github-pr-reviewer (local) | setup dialog directly, no responder choice → responder-deployment-modal first; continue-local opens 'Before you start' with Continue disabled (#20201 as mapped); OPENHANDS_URL secret deleted | fail |  | `evidence/F03.recommended-automations-rail/responder-choice.png` `evidence/F03.recommended-automations-rail/before-you-start.png` |
| F05.agent-profile-pill | started conversation -> sidebar New Chat (sidebar-conversations-link) | home-agent-icon count 1 → count 0; popover reads AVAILABLE PROFILES/deepseek-flash/Add LLM Profile; reload restores count 1 (#20509 as mapped) | fail |  | `evidence/F05.agent-profile-pill/sidebar-after-started.png` |
| F05.attach-files | Home upload, remove, re-upload same file | count 1 → count 0 (#17471 as mapped) | fail |  | `evidence/F05.attach-files/home-repick.png` |
| F05.conversation-add-secret | dashless /conversations/<id> + menu | Add secret/MCP/LLM Profile items → menu: Macros..Add Files and Images; add-secret-button count 0 (#20223 as mapped) | fail |  | `evidence/F05.conversation-add-secret/dashless-url-menu.png` |
| F05.overflow-menu | narrow 320x700 More input actions > Model submenu | option-default and add-llm-profile insideViewport true → default row x269 w210 false; add-llm-profile row x269 y726 false (#18063 as mapped; the row is 'Add LLM Profile', prose calls it 'LLM Profiles' link) | fail |  | `evidence/F05.overflow-menu/model-submenu-narrow.png` |
| F05.plus-menu | phone 390 + > Macros submenu (conversation and Home) | insideViewport true → conv x 260.7 w201 false; Home x 218 false; agent-profile-submenu x218 w220 false (#19146 as mapped) | fail |  | `evidence/F05.plus-menu/phone-macros.png` |
| F05.profile-identity | started conversation: + or pill > Add LLM Profile > deepseek-pro, then reload (x2) | pill names a profile (router auto, no route picked) → pill keeps deepseek-flash until conversation refetch; after reload 'Select a model' both times; agent.llm.model='router', router selection auto, last_route_name null; picking route 'default' restores label 'default' across reload | fail |  | `evidence/F05.profile-identity/b1-before-add.png` `evidence/F05.profile-identity/b1-after-add.png` `evidence/F05.profile-identity/b1-after-reload.png` `evidence/F05.profile-identity/b2-after-add.png` `evidence/F05.profile-identity/b2-after-reload.png` `evidence/F05.profile-identity/b2-after-route-pick-reload.png` |
| F05.send-enable | new No workspace conversation, Fix README suggestion chip (x2, desktop) | submit enabled → filled, enabled false 2/2 (#18202 as mapped, Gotchas bullet) | fail |  | `evidence/F05.chat-suggestions/fix-readme-send.png` |
| F06.critic-result | /agents row Edit button > Agent behavior > critic toggle > Save | row Edit opens editor; critic saved on agent profile; global stays false; scored events → UI path works: aria-label 'Edit default', toast 'Profile "default" updated', /api/agent-profiles/default critic_enabled true, /api/settings agent_settings.verification.critic_enabled false (top-level critic_enabled absent); turned off again. Scored-event part not run | blocked | no authorized OpenHands/proxy critic profile in this run | `evidence/F06.critic-result/agent-edit-critic.png` |
| F29.session-start | /agents > add-agent-profile > agent-type-selector-option-acp radio > preset Codex | radio aria-checked true; Codex form; create QA_codex; Edit button lists models → radio (role=radio) aria-checked true, preset Codex chosen, name filled, CODEX_AUTH_JSON field present; row Edit button and menu trigger exist (default row). Not saved | blocked | no ~/.codex/auth.json on this machine | `evidence/F29.session-start/codex-profile-form.png` |
| F05.agent-profile-pill | known bug: new-chat-after-conversation | 1 → 0 | xfail | known bug reproduced at its marked assertion | `evidence/known-bugs/F05.agent-profile-pill-new-chat-after-conversation-1796910222589-2.json` |
| F05.agent-profile-pill | known bug: home-phone | true → false | xfail | known bug reproduced at its marked assertion | `evidence/known-bugs/F05.agent-profile-pill-home-phone-1796910251719-2.json` |
| F05.llm-profile-picker | known bug: switch-before-first-run | /"profile:deepseek-pro":\{.*"prompt_tokens":[1-9]/ → {} | xfail | known bug reproduced at its marked assertion | `evidence/known-bugs/F05.llm-profile-picker-switch-before-first-run-1796910285095-2.json` |
| F03.cancel-in-flight-run | scripted worker.py run, Home row menu Cancel run | toast, CANCELLED/Cancelled by user, worker process gone within 5s → toast 'Automation run cancelled', CANCELLED 'Cancelled by user', pid 22623 (cwd under this run's automation-runs) gone at t+0s | pass |  | `evidence/F03.cancel-in-flight-run/after-cancel.png` |
| F03.home-model-command | /model deepseek-pro on Home, draft null, reload empty; restore flash; Settings > New Chat empty (desktop); phone /model + reload | URL /, empty composer, active deepseek-pro, default agent llm_profile_ref deepseek-pro, no new conversation, draft null, empty after reload → all as expected desktop; at phone /model, draft null and reload-empty hold, but sidebar-conversations-link is not visible on /settings/app at 390px so the Settings -> New Chat step cannot be run as written (click leaves URL /settings/app) | pass |  | `evidence/F03.home-model-command/after-reload.png` `evidence/F03.home-model-command/phone-after-reload.png` `evidence/F03.home-model-command/phone-settings-sidebar.png` |
| F05.conversation-add-secret | + > Add secret > Add a new secret name rule (desktop+phone) | rule text; 1BAD-NAME disables Add secret, rule text-danger; QA_SECRET recovers, text-muted; POST 200 → as expected at 1440 and 390 | pass |  | `evidence/F05.conversation-add-secret/invalid-name.png` `evidence/F05.conversation-add-secret/invalid-name-phone.png` `evidence/F05.conversation-add-secret/added.png` |
| F05.profile-identity | unmatched failed-conversation profile (loopback dummy, model changed to gpt-4o-mini, reload) x2 | status error, model openai/gpt-4o, pill openai/gpt-4o not Select a model → both attempts: pill 'openai/gpt-4o', status error, model openai/gpt-4o (attempt 2 took ~3 min to error) | pass |  | `evidence/F05.profile-identity/unmatched-failed.png` `evidence/F05.profile-identity/unmatched-failed-2-2.png` |
