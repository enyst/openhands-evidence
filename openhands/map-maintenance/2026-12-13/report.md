# verify-openhands delta pass 2026-12-13

OpenHands/OpenHands BASE main@4efdeeda1c39 → TARGET main@720355c9b4ba (Agent Server 1.69.0, automation 1.40.0 unless noted). Every run is a fresh `control-openhands launch --new`. Rows the first workers left not-run were run by the continuation workers.

| Run | Scope | checks | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|---|---|
| [2026-12-13T0859-19baa4](reports/2026-12-13T0859-19baa4.md) | Worker C: F07, F27, F05, F06, F08 | 184 | 93 | 3 | 7 | 79 | 2 | 0 |
| [2026-12-13T0859-7e3b8c](reports/2026-12-13T0859-7e3b8c.md) | Worker E: F17, F18, F20, F22, F25, F26 | 212 | 79 | 2 | 38 | 93 | 0 | 0 |
| [2026-12-13T0859-c9c3e5](reports/2026-12-13T0859-c9c3e5.md) | Worker A: F15, F09, F02 (+F32 menus) | 87 | 68 | 6 | 13 | 0 | 0 | 0 |
| [2026-12-13T0859-d38bfb](reports/2026-12-13T0859-d38bfb.md) | Worker D: F03, F04, F32, F14, F16 | 151 | 133 | 4 | 12 | 2 | 0 | 0 |
| [2026-12-13T0900-099f0c](reports/2026-12-13T0900-099f0c.md) | Worker B: F29, F13, F01, F10, F12 | 119 | 69 | 7 | 13 | 30 | 0 | 0 |
| [2026-12-13T0902-b45ca5](reports/2026-12-13T0902-b45ca5.md) | Worker E, Agent Server 1.62.0 (version gate) | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| [2026-12-13T0926-18494c](reports/2026-12-13T0926-18494c.md) | Worker A, no-LLM banner | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| [2026-12-13T0928-b670ce](reports/2026-12-13T0928-b670ce.md) | Independent re-run of F15/F09/F02 edits | 13 | 11 | 2 | 0 | 0 | 0 | 0 |
| [2026-12-13T0929-cd4f33](reports/2026-12-13T0929-cd4f33.md) | Continuation E2: F22, F25, F20, F17, F18, F26 rest | 114 | 100 | 4 | 10 | 0 | 0 | 0 |
| [2026-12-13T0929-ff71a6](reports/2026-12-13T0929-ff71a6.md) | Independent re-run of F17/F25 edits | 4 | 4 | 0 | 0 | 0 | 0 | 0 |
| [2026-12-13T0930-5f7d9f](reports/2026-12-13T0930-5f7d9f.md) | Independent re-run of F07/F05 edits; #20684 repro | 6 | 3 | 2 | 0 | 0 | 1 | 0 |
| [2026-12-13T0930-e0b185](reports/2026-12-13T0930-e0b185.md) | Continuation C2: F06, F27, F07, F05, F08 rest | 91 | 79 | 9 | 2 | 0 | 1 | 0 |
| [2026-12-13T0931-b34b5d](reports/2026-12-13T0931-b34b5d.md) | Independent re-run, Agent Server 1.62.0 (F25.version-gate) | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| [2026-12-13T0934-109290](reports/2026-12-13T0934-109290.md) | Independent re-run of F01/F10/F13/F12 edits; F29 effort check (1.69.0) | 10 | 9 | 1 | 0 | 0 | 0 | 0 |
| [2026-12-13T0935-cd279c](reports/2026-12-13T0935-cd279c.md) | Coordinator re-drive of F15 budget effect | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| [2026-12-13T0937-0283aa](reports/2026-12-13T0937-0283aa.md) | Continuation B5: F13, F12, F10, F01 rest | 34 | 29 | 4 | 1 | 0 | 0 | 0 |
| [2026-12-13T0937-cf774d](reports/2026-12-13T0937-cf774d.md) | #20684 before (main) | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| [2026-12-13T0940-70ec51](reports/2026-12-13T0940-70ec51.md) | #20684 after (fix branch, PR #20685) | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| [2026-12-13T0945-b761f4](reports/2026-12-13T0945-b761f4.md) | Worker D, no-LLM / second backend | 2 | 2 | 0 | 0 | 0 | 0 | 0 |
| [2026-12-13T0948-f9309e](reports/2026-12-13T0948-f9309e.md) | Independent re-run of F16/F04 edits; #20686 repro | 3 | 1 | 2 | 0 | 0 | 0 | 0 |
| [2026-12-13T0952-582261](reports/2026-12-13T0952-582261.md) | F29 effort check on Agent Server 1.68.0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 |
| [2026-12-13T1007-c5c8d8](reports/2026-12-13T1007-c5c8d8.md) | Continuation B5, --public run (F01) | 9 | 7 | 1 | 1 | 0 | 0 | 0 |
| [2026-12-13T1013-d20c3c](reports/2026-12-13T1013-d20c3c.md) | F13.stale-llm-ref on Agent Server 1.68.0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 |
| [2026-12-13T1017-ca1275](reports/2026-12-13T1017-ca1275.md) | Independent re-run of B5 edits; F13.stale-llm-ref | 5 | 4 | 1 | 0 | 0 | 0 | 0 |
| [2026-12-13T1030-74ecde](reports/2026-12-13T1030-74ecde.md) | VS Code app 409 (1.69.0); F26.cross-connect re-run | 3 | 1 | 2 | 0 | 0 | 0 | 0 |
| [2026-12-13T1031-03950c](reports/2026-12-13T1031-03950c.md) | Independent re-run of C2 edits; F32 / #20618; fork race | 5 | 4 | 1 | 0 | 0 | 0 | 0 |
| [2026-12-13T1035-f046c1](reports/2026-12-13T1035-f046c1.md) | VS Code app 409 on Agent Server 1.68.0 | 2 | 0 | 2 | 0 | 0 | 0 | 0 |

## Screenshots of the changed rows

| File | Row | Shows |
|---|---|---|
| F15.conversation-limits-page-saved-budget.png | F15.conversation-limits-page | Conversation limits page with budget 0.2 saved (Max Iterations 500) |
| F15.conversation-limits-page-budget-reached.png | F15.conversation-limits-page | Budget 0.002: the run stops with the `Agent reached maximum budget limit ($0.0020); accumulated cost $0.0021.` banner and Error chip |
| F15.conversation-limits-page-after-reload.png | F15.conversation-limits-page | After reload only the Error chip remains |
| F09.phone-hub.png | F09.phone-hub | Settings hub at phone width with six pages incl. Conversation limits |
| F09.desktop-nav-scrolled-20486.png | F09.desktop-nav | Known failure #20486: the nav scrolls off screen |
| F02.command-menu-items.png | F02.command-menu-items | Command menu with Conversation limits |
| F07.git-control-bar-self-hosted-gitlab.png | F07.git-control-bar | Self-hosted GitLab chips with Pull/Push/Pull Request (links go to gitlab.example.test; #20641 fixed) |
| F05.agent-profile-pill-phone-20488.png | F05.agent-profile-pill | Known failure #20488 (duplicate #20652): chooser past the 390 px viewport |
| F05.profile-identity.png | F05.profile-identity | Conversation keeps qa-zeta after the default changes |
| F01.onboarding-choose-agent.png | F01.onboarding-choose-agent | Eight agent tiles incl. Google Antigravity and Kimi Code |
| F13.acp-form-presets.png | F13.acp-form | ACP preset list with Google Antigravity and Kimi Code |
| F13.stale-llm-ref-multi-llm-422.png | F13.stale-llm-ref | Multi-LLM profile with a missing route: `LLM profile 'QA_gone_llm' not found` |
| F10.subscription-custom-restored.png | F10.subscription | Unlisted subscription model `gpt-qa-unlisted-1` kept after switching auth modes |
| F10.provider-list-complete.png | F10.provider-list-complete | xai picked from the 183-entry provider list |
| F10.model-list-scroll-phone.png | F10.model-list-scroll | Phone: the inline editor modal scrolls the model list |
| F10.create-prefill.png | F10.create-prefill | Reopened from the agent form with temperature 0.3 |
| F12.home-pick-skips-routing.png | F12.home-pick-skips-routing | Next conversation routes: `route: deepseek-flash` |
| F12.route-first-message-sdk7466.png | F12.route-first-message | Known failure software-agent-sdk#7466: router follow-up after restart, invalid API key |
| F25.manage-backends.png | F25.manage-backends | Local backend v1.69.0 |
| F25.version-gate.png | F25.version-gate | Agent Server 1.62.0 gated: requires 1.64.0 or newer |
| F17.library-catalog-light.png | F17.library-catalog | MCP library badges (Light+) after #20632 |
| F17.enable-disable.png | F17.enable-disable | qa_time disabled through the `--hover-first` toggle click |
| F16.title-model-fallback.png | F16.title-model-fallback | Title model back to Automatic after deleting its LLM profile from the agent form |
| F04.folder-reorder.png | F04.folder-reorder | qa-f04-folder moved above qa-f04-repo |
| F26.cross-connect.png | F26.cross-connect | Frontend-only Canvas on the backend-only stack's agent form |
| F27.launch-child.png | F27.launch-child | Child conversation nested under its parent |
| F32.coordinator-20618.png | F32.coordinator | Known failure #20618: Compact context fails with model=router |
| F32.board-20618.png | F32.board | Known failure #20618: a worker that replied `done` sits in Needs you as `Asks: done` |
