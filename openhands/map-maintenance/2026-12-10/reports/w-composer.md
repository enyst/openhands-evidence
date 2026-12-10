# Verification ledger — run w-composer

Revision `0fe9e21fb998fb11c6fec5192d43d5ad3d4be819`, local mode, Agent Server 1.68.0, base http://127.0.0.1:18830.

Checks: 38 — pass 9, fail 10, blocked 4, not-run 12, xfail 3, xpass 0. Families: 4.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F03 | 3 | 2 | 1 | 4 | 0 | 0 |
| F05 | 5 | 8 | 1 | 1 | 3 | 0 |
| F06 | 1 | 0 | 1 | 7 | 0 | 0 |
| F29 | 0 | 0 | 1 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F03.open-workspace-dialog | fresh tab dropdown ArrowDown then Tab | focus stays in dialog → row selected, activeElement BODY | fail | #20029 still reproduces | `evidence/F03.open-workspace-dialog/arrowdown-tab.png` |
| F03.recommended-automations-rail | github-pr-reviewer card local | setup dialog, no responder choice → responder choice first, then Before you start with Continue disabled | fail | #20201 still reproduces; OPENHANDS_URL secret deleted after | `evidence/F03.recommended-automations-rail/pr-reviewer-click.png` |
| F05.agent-profile-pill | Conversation -> sidebar New Chat (desktop) | combined agent/LLM pill (chat-input-home-agent-icon 1) → icon count 0, LLM-only 'Available profiles' list; reload restores; bug run xfail x2 | fail | #20509 reproduced; known-bug block new-chat-after-conversation added | `evidence/F05.agent-profile-pill/after-nav-new-chat.png` `evidence/F05.agent-profile-pill/after-nav-menu.png` |
| F05.agent-profile-pill | Home pill menu at phone 390 | popover insideViewport true → x 68 width 358 insideViewport false; bug run home-phone xfail x2 | fail | #20488 still reproduces | `evidence/F05.agent-profile-pill/home-combined-picker-phone.png` |
| F05.attach-files | Home re-pick same file | count 1 → count 0 | fail | #17471 still reproduces | `evidence/F05.attach-files/home-repick.png` |
| F05.conversation-add-secret | dashless conversation id + menu | Add secret/MCP/LLM items → missing at dashless URL; present at dashed URL | fail | #20223 still reproduces | `evidence/F05.conversation-add-secret/dashless-plus-menu.png` |
| F05.llm-profile-picker | switch profile before first message (empty No workspace conversation) | stats.usage_to_metrics has profile:deepseek-pro with prompt tokens → usage_to_metrics {} after successful pro-ok turn; bug run xfail | fail | SDK#5639 closed as stale, fix PR #5667 unmerged; still reproduces on Agent Server 1.68.0; known-bug block switch-before-first-run added |  |
| F05.overflow-menu | narrow 320x700 More input actions > Model | submenu rows inside viewport → menu wrapper fixed z 9999, top 608 left 68, translateY(-46), 8px gap, model list max-height 420px overflow auto (PR #20427 placement preserved); default row x 269 insideViewport false | fail | #18063 still reproduces; #20427 measured placement holds | `evidence/F05.overflow-menu/model-submenu-narrow-2.png` |
| F05.plus-menu | + > Macros submenu at phone (Home and conversation) | submenus inside viewport → Home macros x 218 w 201, agent-profile-submenu x 218 w 220; conversation macros x 260.7; insideViewport false | fail | #19146 still reproduces; top-level rows inside viewport (PR #20427 placement unchanged) | `evidence/F05.plus-menu/home-macros-phone.png` `evidence/F05.plus-menu/conv-macros-phone.png` |
| F05.send-message | Macro fill on new No workspace conversation | Send enabled → enabled false | fail | #18202 still reproduces | `evidence/F05.send-message/macro-send-disabled.png` |
| F03.feedback | Feedback tooltip word-break |  →  | blocked | needs a build with VITE_POSTHOG_SURVEY_ID (#19647 not re-driven) |  |
| F05.profile-identity | Cloud conversation pill names launched agent profile's LLM profile (#20459) |  →  | blocked | needs an OpenHands Cloud backend sign-in with two LLM profiles on one model and an agent profile; local behaviour unchanged and passed (pill keeps launched profile in local conversations) |  |
| F06.error-events | encrypted fallback profile (SDK#4558) |  →  | blocked | No Canvas path configures FallbackStrategy: PATCH /api/settings agent_settings_diff llm.fallback_strategy is dropped (reads null). Fix #6612 is in v1.68.0. Gotcha removed (server-map only). |  |
| F29.session-start | /agents Add agent profile, ACP radio, Codex preset | ACP radio + Codex form → agent-type-selector-option-acp aria-checked true, CODEX_AUTH_JSON field shown | blocked | Form reachable and recipe fixed; save/session needs a Codex login (~/.codex/auth.json); SDK#4990 F29.stop not re-driven for the same reason | `evidence/F29.session-start/acp-radio-codex-form.png` |
| F03.composer-blocked-without-llm | #16951 implicit-launch readiness |  →  | not-run | budget: needs pinned agent + refused-loopback profiles |  |
| F03.home-run-outcome-health | #18234 pinned card summary |  →  | not-run | budget: needs F23 Finish-schema fixtures |  |
| F03.selection-after-reload | #16950 two Local backends |  →  | not-run | budget: needs second run-owned backend |  |
| F03.workspace-dropdown-search | #16844 two Local backends |  →  | not-run | budget: needs second run-owned backend |  |
| F05.attach-files | #19234 full load during create |  →  | not-run | budget: needs slow worktree fixture |  |
| F06.conversation-mention-link | #19939 |  →  | not-run | budget |  |
| F06.hook-events | SDK#7302 |  →  | not-run | budget |  |
| F06.llm-not-configured-banner | #18999 |  →  | not-run | budget: needs no-LLM state |  |
| F06.load-older-history | #16947 |  →  | not-run | budget: 16-command run |  |
| F06.message-timestamp | #19543 |  →  | not-run | needs an Agent Server host in a UTC-3 zone |  |
| F06.phone | #20004 |  →  | not-run | budget: needs a tall transcript |  |
| F06.reconnect | SDK#5635 |  →  | not-run | budget |  |
| F05.agent-profile-pill | known bug: new-chat-after-conversation | 1 → 0 | xfail | known bug reproduced at its marked assertion | `evidence/known-bugs/F05.agent-profile-pill-new-chat-after-conversation-1796909442036-2.json` |
| F05.agent-profile-pill | known bug: home-phone | true → false | xfail | known bug reproduced at its marked assertion | `evidence/known-bugs/F05.agent-profile-pill-home-phone-1796909479182-2.json` |
| F05.llm-profile-picker | known bug: switch-before-first-run | /"profile:deepseek-pro":\{.*"prompt_tokens":[1-9]/ → {} | xfail | known bug reproduced at its marked assertion | `evidence/known-bugs/F05.llm-profile-picker-switch-before-first-run-1796909513796-1.json` |
| F03.cancel-in-flight-run | Home row menu Cancel run on script automation | Automation run cancelled; CANCELLED; worker.py gone → toast, CANCELLED 'Cancelled by user', row Cancelled after reload, no worker.py process with run cwd | pass | automation#514 fixed (automation 1.39.2); Known failure removed | `evidence/F03.cancel-in-flight-run/after-cancel.png` |
| F03.home-model-command | Home composer /model, desktop+phone, reload and Settings > New Chat | profile switches, no conversation, composer empty, oh:home-prompt-draft null after reload and after Settings > New Chat (#20494 fix) → active_profile deepseek-pro then deepseek-flash; 0 conversations; chat-input '' after reload and after sidebar New Chat; sessionStorage draft null; pill 'D deepseek-pro' | pass | #20494 fixed by #20495; no known-bug block existed, re-driven manually | `evidence/F03.home-model-command/after-reload.png` `evidence/F03.home-model-command/after-new-chat.png` `evidence/F03.home-model-command/phone-after-reload.png` |
| F03.home-row-menu | row menu placement desktop+phone (#20425) | menu fixed, inside viewport, flips above near bottom → desktop fixed z 100000 top 699 inside; phone flips above trigger, right edge aligned, inside | pass |  | `evidence/F03.home-row-menu/desktop-menu.png` `evidence/F03.home-row-menu/phone-menu.png` |
| F05.agent-profile-pill | Home pill desktop fresh load | D + deepseek-flash → D deepseek-flash, icon count 1 | pass |  | `evidence/F05.agent-profile-pill/home-fresh.png` |
| F05.conversation-add-secret | Add a new secret form name rule, desktop+phone (#20521) | rule text; invalid name red + Add secret disabled; valid name enables → as expected for 1BAD-NAME / QA_SECRET_OK | pass |  | `evidence/F05.conversation-add-secret/invalid-name-desktop.png` `evidence/F05.conversation-add-secret/valid-name-desktop.png` `evidence/F05.conversation-add-secret/invalid-name-phone.png` `evidence/F05.conversation-add-secret/valid-name-phone.png` |
| F05.llm-profile-picker | conversation pill at phone; add+switch route | pill popover inside viewport; switch note → popover x68 w200 inside; 'You switched models to deepseek-pro' | pass | Observation: after Add LLM Profile (router auto) the pill reads 'Select a model' until a route is picked, also after reload (pill-after-add-route.png); unmapped, reported to coordinator | `evidence/F05.llm-profile-picker/conv-pill-phone.png` |
| F05.profile-identity | unmatched failed-conversation profile | pill not 'Select a model' → pill reads openai/gpt-4o (persisted model), status error | pass | #16263 symptom no longer reproduces; Known failure wording removed; issue still open | `evidence/F05.profile-identity/unmatched-failed.png` |
| F05.slash-menu | slash menu desktop+phone (#20427) | menu inside viewport → phone x32 w326 inside; desktop x502 w736 inside | pass |  | `evidence/F05.slash-commands/slash-phone.png` |
| F06.critic-result | /agents row Edit button -> Agent behavior critic toggle | editor opens; critic_enabled switch present → agent-profile-edit opened editor; switch count 1 (not saved) | pass | Recipe fixed for row Edit button; scored critic run not re-driven: needs authorized OpenHands proxy profile; SDK#4554 cause (git_patch=None) still present in v1.68.0 source, fix PR #4585 open | `evidence/F06.critic-result/edit-agent-critic-toggle.png` |
