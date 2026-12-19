## Conflicting attempts

- S08.ambient-plugins: fail at 2026-12-19T09:04:26+00:00, pass at 2026-12-19T09:07:06+00:00
- S08.conversation-attach: fail at 2026-12-19T09:04:26+00:00, pass at 2026-12-19T09:07:06+00:00

## Checks

| Feature | Result | Revision | Note | Transcript |
|---|---|---|---|---|
| S01.context-overflow | fail | bd0ca3b994fc | bullet 22: pass; bullet 23: fail (block 1 exited 1); bullet 27: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-23.log |
| S01.malformed-tool-call | fail | bd0ca3b994fc | bullet 3: pass; bullet 4: fail (block 1 exited 1) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-04.log |
| S03.model-router-before-first-run | fail | bd0ca3b994fc | bullet 10: fail (block 1 exited 1) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-10.log |
| S03.registry-stats-wiring | fail | bd0ca3b994fc | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 24: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-02.log |
| S04.goal-asked-branch | fail | bd0ca3b994fc | bullet 27: fail (block 1 exited 1) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-27.log |
| S04.title-prompt | fail | bd0ca3b994fc | bullet 30: fail (block 1 exited 1) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-30.log |
| S06.soft-vs-hard | fail | bd0ca3b994fc | bullet 10: pass; bullet 12: fail (block 1 exited 1); bullet 24: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-12.log |
| S06.summarizing-size | fail | bd0ca3b994fc | bullet 5: pass; bullet 12: fail (block 1 exited 1); bullet 13: fail (block 1 exited 1); bullet 20: pass; bullet 21: pass; bullet 24: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-12.log |
| S06.summary-llm-router | fail | bd0ca3b994fc | bullet 6: fail (block 1 exited 1) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-06.log |
| S07.disabled-skills | fail | bd0ca3b994fc | bullet 5: pass; bullet 6: fail (block 1 exited 1) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-06.log |
| S07.installed-lifecycle | fail | bd0ca3b994fc | bullet 7: pass; bullet 15: fail (block 1 exited 1) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-15.log |
| S09.observation | fail | bd0ca3b994fc | bullet 1: pass; bullet 14: pass; bullet 15: fail (block 1 exited 1); bullet 16: pass; bullet 17: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-15.log |
| S09.session-recovery | fail | bd0ca3b994fc | bullet 12: pass; bullet 13: fail (block 1 exited 1) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-13.log |
| S09.startup-failure-tolerated | fail | bd0ca3b994fc | bullet 3: pass; bullet 4: fail (block 1 exited 1) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-04.log |
| S10.command-exec | fail | bd0ca3b994fc | bullet 1: pass; bullet 5: fail (block 1 exited 1); bullet 6: pass; bullet 10: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S10/transcripts/S10-hooks-05.log |
| S10.user-prompt-block | fail | bd0ca3b994fc | bullet 3: pass; bullet 4: fail (block 1 exited 1) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S10/transcripts/S10-hooks-04.log |
| S10.user-prompt-context | fail | bd0ca3b994fc | bullet 1: pass; bullet 4: fail (block 1 exited 1); bullet 10: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S10/transcripts/S10-hooks-04.log |
| S11.task-persistence | fail | bd0ca3b994fc | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 9: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-02.log |
| S11.task-resume | fail | bd0ca3b994fc | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 13: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-02.log |
| S13.mask-output | fail | bd0ca3b994fc | bullet 5: pass; bullet 6: fail (block 1 exited 1); bullet 7: pass; bullet 13: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-06.log |
| S13.secret-registry | fail | bd0ca3b994fc | bullet 5: pass; bullet 6: fail (block 1 exited 1) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-06.log |
| S17.schema-constraints | fail | bd0ca3b994fc | bullet 5: fail (block 1 exited 1) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-05.log |
| S20.trajectory-export | fail | bd0ca3b994fc | bullet 13: pass; bullet 14: fail (block 1 exited 1) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-14.log |
| S05.token-event | blocked | bd0ca3b994fc | bullet 14: blocked (bullet is labeled blocked) |  |
| S01.ask-agent | pass | bd0ca3b994fc | bullet 20: pass; bullet 24: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-20.log |
| S01.async-step | pass | bd0ca3b994fc | bullet 18: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-18.log |
| S01.content-policy | pass | bd0ca3b994fc | bullet 3: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-03.log |
| S01.empty-reply-nudge | pass | bd0ca3b994fc | bullet 6: pass; bullet 7: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-06.log |
| S01.finish-truncates-batch | pass | bd0ca3b994fc | bullet 14: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-14.log |
| S01.image-input | pass | bd0ca3b994fc | bullet 19: pass; bullet 28: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-19.log |
| S01.image-non-vision | pass | bd0ca3b994fc | bullet 19: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-19.log |
| S01.iterative-refinement | pass | bd0ca3b994fc | bullet 26: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-26.log |
| S01.max-budget | pass | bd0ca3b994fc | bullet 9: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-09.log |
| S01.max-iterations | pass | bd0ca3b994fc | bullet 8: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-08.log |
| S01.message-continues-turn | pass | bd0ca3b994fc | bullet 5: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-05.log |
| S01.message-while-running | pass | bd0ca3b994fc | bullet 17: pass; bullet 18: pass; bullet 25: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-17.log |
| S01.parallel-resource-locks | pass | bd0ca3b994fc | bullet 15: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-15.log |
| S01.parallel-tools | pass | bd0ca3b994fc | bullet 14: pass; bullet 25: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-14.log |
| S01.response-dispatch | pass | bd0ca3b994fc | bullet 1: pass; bullet 2: pass; bullet 5: pass; bullet 24: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-01.log |
| S01.run-to-finish | pass | bd0ca3b994fc | bullet 1: pass; bullet 24: pass; bullet 27: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-01.log |
| S01.structured-output | pass | bd0ca3b994fc | bullet 21: pass; bullet 25: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-21.log |
| S01.stuck-detect | pass | bd0ca3b994fc | bullet 10: pass; bullet 25: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-10.log |
| S01.stuck-nudge | pass | bd0ca3b994fc | bullet 13: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-13.log |
| S01.stuck-recover | pass | bd0ca3b994fc | bullet 10: pass; bullet 11: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-10.log |
| S01.stuck-thresholds | pass | bd0ca3b994fc | bullet 12: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-12.log |
| S01.tool-exception | pass | bd0ca3b994fc | bullet 16: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-16.log |
| S01.unknown-tool | pass | bd0ca3b994fc | bullet 3: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S01/transcripts/S01-agent-loop-03.log |
| S02.error-mapping | pass | bd0ca3b994fc | bullet 12: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S05/transcripts/S05-events-12.log |
| S03.agent-llm-discovery | pass | bd0ca3b994fc | bullet 4: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-04.log |
| S03.fallback-metrics | pass | bd0ca3b994fc | bullet 11: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-11.log |
| S03.fallback-profile-resolution | pass | bd0ca3b994fc | bullet 11: pass; bullet 12: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-11.log |
| S03.fallback-skip | pass | bd0ca3b994fc | bullet 11: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-11.log |
| S03.fallback-transient | pass | bd0ca3b994fc | bullet 11: pass; bullet 25: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-11.log |
| S03.meta-profile-store | pass | bd0ca3b994fc | bullet 22: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-22.log |
| S03.model-router-add-route | pass | bd0ca3b994fc | bullet 8: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-08.log |
| S03.model-router-selection | pass | bd0ca3b994fc | bullet 7: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-07.log |
| S03.model-router-switch-replaces | pass | bd0ca3b994fc | bullet 9: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-09.log |
| S03.multimodal-router-images | pass | bd0ca3b994fc | bullet 5: pass; bullet 26: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-05.log |
| S03.multimodal-router-text | pass | bd0ca3b994fc | bullet 5: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-05.log |
| S03.profile-concurrency-limits | pass | bd0ca3b994fc | bullet 13: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-13.log |
| S03.profile-migration | pass | bd0ca3b994fc | bullet 13: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-13.log |
| S03.profile-save-load | pass | bd0ca3b994fc | bullet 13: pass; bullet 25: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-13.log |
| S03.profile-secrets | pass | bd0ca3b994fc | bullet 12: pass; bullet 13: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-12.log |
| S03.provider-connections | pass | bd0ca3b994fc | bullet 14: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-14.log |
| S03.random-router | pass | bd0ca3b994fc | bullet 6: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-06.log |
| S03.registry-crud | pass | bd0ca3b994fc | bullet 1: pass; bullet 25: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-01.log |
| S03.registry-independent-metrics | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-01.log |
| S03.route-task-to-model | pass | bd0ca3b994fc | bullet 20: pass; bullet 21: pass; bullet 26: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-20.log |
| S03.router-validation | pass | bd0ca3b994fc | bullet 6: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-06.log |
| S03.session-per-conversation | pass | bd0ca3b994fc | bullet 3: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-03.log |
| S03.subscription-login | pass | bd0ca3b994fc | bullet 23: pass; bullet 27: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-23.log |
| S03.subscription-requests | pass | bd0ca3b994fc | bullet 23: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-23.log |
| S03.switch-keeps-usage | pass | bd0ca3b994fc | bullet 17: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-17.log |
| S03.switch-llm-object | pass | bd0ca3b994fc | bullet 16: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-16.log |
| S03.switch-llm-tool | pass | bd0ca3b994fc | bullet 19: pass; bullet 26: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-19.log |
| S03.switch-profile | pass | bd0ca3b994fc | bullet 15: pass; bullet 24: pass; bullet 26: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-15.log |
| S03.switch-reasoning-effort | pass | bd0ca3b994fc | bullet 18: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S03/transcripts/S03-llm-routing-profiles-18.log |
| S04.arun-interrupt | pass | bd0ca3b994fc | bullet 16: pass; bullet 38: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-16.log |
| S04.arun-pause-persisted | pass | bd0ca3b994fc | bullet 17: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-17.log |
| S04.ask-agent-usage-saved | pass | bd0ca3b994fc | bullet 5: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-05.log |
| S04.async-callback | pass | bd0ca3b994fc | bullet 15: pass; bullet 37: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-15.log |
| S04.callbacks | pass | bd0ca3b994fc | bullet 2: pass; bullet 8: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-02.log |
| S04.cancel-token | pass | bd0ca3b994fc | bullet 18: pass; bullet 38: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-18.log |
| S04.cipher-any-key | pass | bd0ca3b994fc | bullet 23: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-23.log |
| S04.close | pass | bd0ca3b994fc | bullet 11: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-11.log |
| S04.conversation-id | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-01.log |
| S04.conversation-sender | pass | bd0ca3b994fc | bullet 32: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-32.log |
| S04.custom-file-store | pass | bd0ca3b994fc | bullet 7: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-07.log |
| S04.factory | pass | bd0ca3b994fc | bullet 1: pass; bullet 36: pass; bullet 40: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-01.log |
| S04.final-response | pass | bd0ca3b994fc | bullet 29: pass; bullet 36: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-29.log |
| S04.fork | pass | bd0ca3b994fc | bullet 21: pass; bullet 38: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-21.log |
| S04.fork-branch | pass | bd0ca3b994fc | bullet 24: pass; bullet 38: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-24.log |
| S04.fork-keeps-secrets | pass | bd0ca3b994fc | bullet 22: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-22.log |
| S04.goal-asked | pass | bd0ca3b994fc | bullet 26: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-26.log |
| S04.goal-loop | pass | bd0ca3b994fc | bullet 25: pass; bullet 38: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-25.log |
| S04.interactive-terminal | pass | bd0ca3b994fc | bullet 28: pass; bullet 39: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-28.log |
| S04.pause | pass | bd0ca3b994fc | bullet 12: pass; bullet 13: pass; bullet 37: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-12.log |
| S04.pause-during-startup | pass | bd0ca3b994fc | bullet 14: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-14.log |
| S04.persist-events | pass | bd0ca3b994fc | bullet 2: pass; bullet 3: pass; bullet 37: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-02.log |
| S04.resolution-judge | pass | bd0ca3b994fc | bullet 35: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-35.log |
| S04.resolution-verdict | pass | bd0ca3b994fc | bullet 34: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-34.log |
| S04.resume | pass | bd0ca3b994fc | bullet 2: pass; bullet 4: pass; bullet 36: pass; bullet 37: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-02.log |
| S04.resume-agent-compat | pass | bd0ca3b994fc | bullet 6: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-06.log |
| S04.run-error | pass | bd0ca3b994fc | bullet 9: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-09.log |
| S04.run-full-disk | pass | bd0ca3b994fc | bullet 10: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-10.log |
| S04.secrets-constructor | pass | bd0ca3b994fc | bullet 19: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-19.log |
| S04.secrets-masking | pass | bd0ca3b994fc | bullet 19: pass; bullet 37: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-19.log |
| S04.secrets-update | pass | bd0ca3b994fc | bullet 19: pass; bullet 37: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-19.log |
| S04.stats | pass | bd0ca3b994fc | bullet 31: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-31.log |
| S04.title-and-tags | pass | bd0ca3b994fc | bullet 29: pass; bullet 38: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-29.log |
| S04.turn-pickup | pass | bd0ca3b994fc | bullet 33: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-33.log |
| S04.visualizer-custom | pass | bd0ca3b994fc | bullet 20: pass; bullet 38: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-20.log |
| S04.visualizer-default | pass | bd0ca3b994fc | bullet 20: pass; bullet 37: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S04/transcripts/S04-local-conversation-20.log |
| S05.completion-log-event | pass | bd0ca3b994fc | bullet 4: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S05/transcripts/S05-events-04.log |
| S05.error-classification | pass | bd0ca3b994fc | bullet 4: pass; bullet 5: pass; bullet 6: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S05/transcripts/S05-events-04.log |
| S05.event-base | pass | bd0ca3b994fc | bullet 1: pass; bullet 3: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S05/transcripts/S05-events-01.log |
| S05.event-cache | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S05/transcripts/S05-events-01.log |
| S05.event-log-append | pass | bd0ca3b994fc | bullet 7: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S05/transcripts/S05-events-07.log |
| S05.event-log-files | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S05/transcripts/S05-events-01.log |
| S05.event-log-recovery | pass | bd0ca3b994fc | bullet 8: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S05/transcripts/S05-events-08.log |
| S05.event-tree | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S05/transcripts/S05-events-01.log |
| S05.events-to-messages | pass | bd0ca3b994fc | bullet 1: pass; bullet 2: pass; bullet 10: pass; bullet 12: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S05/transcripts/S05-events-01.log |
| S05.json-roundtrip | pass | bd0ca3b994fc | bullet 1: pass; bullet 10: pass; bullet 11: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S05/transcripts/S05-events-01.log |
| S05.naive-stored-timestamp | pass | bd0ca3b994fc | bullet 3: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S05/transcripts/S05-events-03.log |
| S05.openai-format | pass | bd0ca3b994fc | bullet 1: pass; bullet 10: pass; bullet 11: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S05/transcripts/S05-events-01.log |
| S05.resume-tool-gone | pass | bd0ca3b994fc | bullet 9: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S05/transcripts/S05-events-09.log |
| S05.resume-transcript | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S05/transcripts/S05-events-01.log |
| S05.streaming-delta | pass | bd0ca3b994fc | bullet 4: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S05/transcripts/S05-events-04.log |
| S05.system-prompt-blocks | pass | bd0ca3b994fc | bullet 13: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S05/transcripts/S05-events-13.log |
| S05.to-llm-message | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S05/transcripts/S05-events-01.log |
| S05.unmatched-actions | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S05/transcripts/S05-events-01.log |
| S05.visualize | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S05/transcripts/S05-events-01.log |
| S06.condense-pending-action | pass | bd0ca3b994fc | bullet 16: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-16.log |
| S06.condenser-resume | pass | bd0ca3b994fc | bullet 18: pass; bullet 21: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-18.log |
| S06.context-datetime | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-01.log |
| S06.context-overflow-request | pass | bd0ca3b994fc | bullet 17: pass; bullet 24: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-17.log |
| S06.context-secrets | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-01.log |
| S06.context-skills | pass | bd0ca3b994fc | bullet 1: pass; bullet 23: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-01.log |
| S06.context-suffixes | pass | bd0ca3b994fc | bullet 1: pass; bullet 23: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-01.log |
| S06.hard-reset | pass | bd0ca3b994fc | bullet 14: pass; bullet 24: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-14.log |
| S06.manual-condense | pass | bd0ca3b994fc | bullet 15: pass; bullet 20: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-15.log |
| S06.memory-load | pass | bd0ca3b994fc | bullet 4: pass; bullet 22: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-04.log |
| S06.memory-write-path | pass | bd0ca3b994fc | bullet 4: pass; bullet 22: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-04.log |
| S06.noop-condenser | pass | bd0ca3b994fc | bullet 8: pass; bullet 19: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-08.log |
| S06.observation-dispositions | pass | bd0ca3b994fc | bullet 9: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-09.log |
| S06.persona-soul | pass | bd0ca3b994fc | bullet 2: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-02.log |
| S06.pipeline-condenser | pass | bd0ca3b994fc | bullet 19: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-19.log |
| S06.project-prompt-edits | pass | bd0ca3b994fc | bullet 3: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-03.log |
| S06.summarizing-reasons | pass | bd0ca3b994fc | bullet 8: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-08.log |
| S06.summarizing-tokens | pass | bd0ca3b994fc | bullet 7: pass; bullet 11: pass; bullet 24: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-07.log |
| S06.summary-llm-streaming | pass | bd0ca3b994fc | bullet 5: pass; bullet 21: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-05.log |
| S06.summary-only-reset | pass | bd0ca3b994fc | bullet 11: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-11.log |
| S06.system-prompt-custom | pass | bd0ca3b994fc | bullet 2: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-02.log |
| S06.system-prompt-model-specific | pass | bd0ca3b994fc | bullet 2: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-02.log |
| S06.system-prompt-registry | pass | bd0ca3b994fc | bullet 2: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-02.log |
| S06.view | pass | bd0ca3b994fc | bullet 5: pass; bullet 8: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S06/transcripts/S06-context-condensers-05.log |
| S06.view-atomicity | pass | bd0ca3b994fc | bullet 2: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S05/transcripts/S05-events-02.log |
| S07.agentskills-load | pass | bd0ca3b994fc | bullet 2: pass; bullet 14: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-02.log |
| S07.agentskills-trigger | pass | bd0ca3b994fc | bullet 2: pass; bullet 14: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-02.log |
| S07.available-skills-prompt | pass | bd0ca3b994fc | bullet 2: pass; bullet 3: pass; bullet 12: pass; bullet 17: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-02.log |
| S07.disable-model-invocation | pass | bd0ca3b994fc | bullet 2: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-02.log |
| S07.inline-commands | pass | bd0ca3b994fc | bullet 2: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-02.log |
| S07.invoke-skill-autoattach | pass | bd0ca3b994fc | bullet 2: pass; bullet 12: pass; bullet 14: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-02.log |
| S07.invoke-skill-run | pass | bd0ca3b994fc | bullet 2: pass; bullet 12: pass; bullet 17: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-02.log |
| S07.keyword-trigger | pass | bd0ca3b994fc | bullet 1: pass; bullet 13: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-01.log |
| S07.load-project-flag | pass | bd0ca3b994fc | bullet 5: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-05.log |
| S07.marketplace-install | pass | bd0ca3b994fc | bullet 7: pass; bullet 8: pass; bullet 16: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-07.log |
| S07.merge-precedence | pass | bd0ca3b994fc | bullet 5: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-05.log |
| S07.message-suffixes | pass | bd0ca3b994fc | bullet 1: pass; bullet 13: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-01.log |
| S07.path-rules | pass | bd0ca3b994fc | bullet 4: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-04.log |
| S07.project-skills | pass | bd0ca3b994fc | bullet 5: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-05.log |
| S07.public-skills | pass | bd0ca3b994fc | bullet 9: pass; bullet 10: pass; bullet 13: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-09.log |
| S07.public-skills-switch | pass | bd0ca3b994fc | bullet 11: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-11.log |
| S07.repo-skill-always-on | pass | bd0ca3b994fc | bullet 1: pass; bullet 13: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-01.log |
| S07.resources | pass | bd0ca3b994fc | bullet 2: pass; bullet 14: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-02.log |
| S07.serialization | pass | bd0ca3b994fc | bullet 1: pass; bullet 2: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-01.log |
| S07.skill-mcp-json | pass | bd0ca3b994fc | bullet 2: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-02.log |
| S07.task-trigger | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-01.log |
| S07.trigger-once | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-01.log |
| S07.user-skills | pass | bd0ca3b994fc | bullet 5: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S07/transcripts/S07-skills-05.log |
| S08.agent-plugins-layout | pass | bd0ca3b994fc | bullet 1: pass; bullet 21: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-01.log |
| S08.agent-plugins-mcp | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-01.log |
| S08.ambient-plugins | pass | bd0ca3b994fc | bullet 2: pass; bullet 7: pass; bullet 8: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-02.log |
| S08.claude-code-layout | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-01.log |
| S08.commands-as-skills | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-01.log |
| S08.conversation-attach | pass | bd0ca3b994fc | bullet 2: pass; bullet 4: pass; bullet 20: pass; bullet 21: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-02.log |
| S08.fetch-cache | pass | bd0ca3b994fc | bullet 4: pass; bullet 5: pass; bullet 6: pass; bullet 20: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-04.log |
| S08.installation-manager | pass | bd0ca3b994fc | bullet 10: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-10.log |
| S08.installed-plugins | pass | bd0ca3b994fc | bullet 7: pass; bullet 9: pass; bullet 20: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-07.log |
| S08.load-plugin-runtime | pass | bd0ca3b994fc | bullet 14: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-14.log |
| S08.marketplace-auto-load | pass | bd0ca3b994fc | bullet 13: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-13.log |
| S08.marketplace-catalog | pass | bd0ca3b994fc | bullet 15: pass; bullet 16: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-15.log |
| S08.marketplace-catalog-kinds | pass | bd0ca3b994fc | bullet 15: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-15.log |
| S08.marketplace-import-path | pass | bd0ca3b994fc | bullet 19: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-19.log |
| S08.marketplace-manifest | pass | bd0ca3b994fc | bullet 11: pass; bullet 22: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-11.log |
| S08.marketplace-registry | pass | bd0ca3b994fc | bullet 12: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-12.log |
| S08.merge-semantics | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-01.log |
| S08.path-containment | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-01.log |
| S08.plugin-agents | pass | bd0ca3b994fc | bullet 2: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-02.log |
| S08.resolved-refs | pass | bd0ca3b994fc | bullet 2: pass; bullet 20: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-02.log |
| S08.secret-expansion | pass | bd0ca3b994fc | bullet 3: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-03.log |
| S08.source-parsing | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-01.log |
| S08.strict-fetch | pass | bd0ca3b994fc | bullet 17: pass; bullet 18: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S08/transcripts/S08-plugins-marketplace-17.log |
| S09.argument-validation | pass | bd0ca3b994fc | bullet 1: pass; bullet 14: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-01.log |
| S09.config-model | pass | bd0ca3b994fc | bullet 14: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-14.log |
| S09.config-secrets | pass | bd0ca3b994fc | bullet 1: pass; bullet 14: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-01.log |
| S09.config-var-expansion | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-01.log |
| S09.enabled-flag | pass | bd0ca3b994fc | bullet 5: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-05.log |
| S09.filter-tools-regex | pass | bd0ca3b994fc | bullet 2: pass; bullet 17: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-02.log |
| S09.http-sse-server | pass | bd0ca3b994fc | bullet 7: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-07.log |
| S09.listing-timeout | pass | bd0ca3b994fc | bullet 6: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-06.log |
| S09.oauth | pass | bd0ca3b994fc | bullet 10: pass; bullet 11: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-10.log |
| S09.protocol-negotiation | pass | bd0ca3b994fc | bullet 8: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-08.log |
| S09.runtime-add-resume | pass | bd0ca3b994fc | bullet 20: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-20.log |
| S09.runtime-add-retry-failed | pass | bd0ca3b994fc | bullet 19: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-19.log |
| S09.runtime-add-servers | pass | bd0ca3b994fc | bullet 18: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-18.log |
| S09.schema-conversion | pass | bd0ca3b994fc | bullet 1: pass; bullet 14: pass; bullet 16: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-01.log |
| S09.secret-refs-in-calls | pass | bd0ca3b994fc | bullet 1: pass; bullet 16: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-01.log |
| S09.session-reuse | pass | bd0ca3b994fc | bullet 1: pass; bullet 8: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-01.log |
| S09.startup-budget | pass | bd0ca3b994fc | bullet 21: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-21.log |
| S09.static-auth | pass | bd0ca3b994fc | bullet 9: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-09.log |
| S09.stdio-server | pass | bd0ca3b994fc | bullet 1: pass; bullet 7: pass; bullet 16: pass; bullet 17: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-01.log |
| S09.tool-serialization | pass | bd0ca3b994fc | bullet 14: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-14.log |
| S09.tools-list-changed | pass | bd0ca3b994fc | bullet 1: pass; bullet 8: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S09/transcripts/S09-mcp-01.log |
| S10.agent-hook | pass | bd0ca3b994fc | bullet 7: pass; bullet 11: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S10/transcripts/S10-hooks-07.log |
| S10.async-hooks | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S10/transcripts/S10-hooks-01.log |
| S10.blocked-state-persistence | pass | bd0ca3b994fc | bullet 3: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S10/transcripts/S10-hooks-03.log |
| S10.config-discovery | pass | bd0ca3b994fc | bullet 1: pass; bullet 6: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S10/transcripts/S10-hooks-01.log |
| S10.config-format | pass | bd0ca3b994fc | bullet 6: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S10/transcripts/S10-hooks-06.log |
| S10.definition-validation | pass | bd0ca3b994fc | bullet 6: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S10/transcripts/S10-hooks-06.log |
| S10.execution-events | pass | bd0ca3b994fc | bullet 1: pass; bullet 11: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S10/transcripts/S10-hooks-01.log |
| S10.exit-codes | pass | bd0ca3b994fc | bullet 1: pass; bullet 6: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S10/transcripts/S10-hooks-01.log |
| S10.llm-follows-switch | pass | bd0ca3b994fc | bullet 7: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S10/transcripts/S10-hooks-07.log |
| S10.matcher | pass | bd0ca3b994fc | bullet 1: pass; bullet 6: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S10/transcripts/S10-hooks-01.log |
| S10.plugin-hooks-merge | pass | bd0ca3b994fc | bullet 8: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S10/transcripts/S10-hooks-08.log |
| S10.plugin-hooks-reload-once | pass | bd0ca3b994fc | bullet 9: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S10/transcripts/S10-hooks-09.log |
| S10.post-tool-use | pass | bd0ca3b994fc | bullet 1: pass; bullet 10: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S10/transcripts/S10-hooks-01.log |
| S10.pre-tool-use-block | pass | bd0ca3b994fc | bullet 1: pass; bullet 10: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S10/transcripts/S10-hooks-01.log |
| S10.prompt-hook | pass | bd0ca3b994fc | bullet 7: pass; bullet 12: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S10/transcripts/S10-hooks-07.log |
| S10.session-end-on-close | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S10/transcripts/S10-hooks-01.log |
| S10.session-start | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S10/transcripts/S10-hooks-01.log |
| S10.stop-hook | pass | bd0ca3b994fc | bullet 1: pass; bullet 2: pass; bullet 10: pass; bullet 11: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S10/transcripts/S10-hooks-01.log |
| S11.builtin-agents | pass | bd0ca3b994fc | bullet 7: pass; bullet 9: pass; bullet 14: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-07.log |
| S11.conversation-autoregister | pass | bd0ca3b994fc | bullet 9: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-09.log |
| S11.definition-factory | pass | bd0ca3b994fc | bullet 6: pass; bullet 15: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-06.log |
| S11.definition-model | pass | bd0ca3b994fc | bullet 6: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-06.log |
| S11.delegation-visualizer | pass | bd0ca3b994fc | bullet 13: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-13.log |
| S11.factory-info | pass | bd0ca3b994fc | bullet 7: pass; bullet 8: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-07.log |
| S11.file-discovery | pass | bd0ca3b994fc | bullet 6: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-06.log |
| S11.file-precedence | pass | bd0ca3b994fc | bullet 6: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-06.log |
| S11.markdown-schema | pass | bd0ca3b994fc | bullet 6: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-06.log |
| S11.plugin-agents | pass | bd0ca3b994fc | bullet 6: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-06.log |
| S11.register-if-absent | pass | bd0ca3b994fc | bullet 6: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-06.log |
| S11.register-programmatic | pass | bd0ca3b994fc | bullet 1: pass; bullet 6: pass; bullet 14: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-01.log |
| S11.sub-agent-scope | pass | bd0ca3b994fc | bullet 12: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-12.log |
| S11.task-confirmation | pass | bd0ca3b994fc | bullet 10: pass; bullet 11: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-10.log |
| S11.task-errors | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-hooks | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-limits | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-metrics | pass | bd0ca3b994fc | bullet 1: pass; bullet 14: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-observability | pass | bd0ca3b994fc | bullet 3: pass; bullet 5: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-03.log |
| S11.task-run | pass | bd0ca3b994fc | bullet 1: pass; bullet 13: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-secrets | pass | bd0ca3b994fc | bullet 4: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S11/transcripts/S11-subagents-delegation-04.log |
| S13.analysis-event | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-01.log |
| S13.confirm-approve-reject | pass | bd0ca3b994fc | bullet 1: pass; bullet 10: pass; bullet 14: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-01.log |
| S13.confirm-decision-approve | pass | bd0ca3b994fc | bullet 2: pass; bullet 3: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-02.log |
| S13.confirm-decision-none | pass | bd0ca3b994fc | bullet 2: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-02.log |
| S13.confirm-decision-reject | pass | bd0ca3b994fc | bullet 2: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-02.log |
| S13.confirm-decision-reload | pass | bd0ca3b994fc | bullet 2: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-02.log |
| S13.confirm-wait | pass | bd0ca3b994fc | bullet 1: pass; bullet 10: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-01.log |
| S13.ensemble | pass | bd0ca3b994fc | bullet 4: pass; bullet 12: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-04.log |
| S13.grayswan | pass | bd0ca3b994fc | bullet 4: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-04.log |
| S13.llm-analyzer | pass | bd0ca3b994fc | bullet 1: pass; bullet 10: pass; bullet 14: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-01.log |
| S13.mask-async | pass | bd0ca3b994fc | bullet 8: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-08.log |
| S13.mask-models | pass | bd0ca3b994fc | bullet 5: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-05.log |
| S13.mask-thinking | pass | bd0ca3b994fc | bullet 9: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-09.log |
| S13.mask-tool-output | pass | bd0ca3b994fc | bullet 5: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-05.log |
| S13.pattern-analyzer | pass | bd0ca3b994fc | bullet 4: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-04.log |
| S13.policies | pass | bd0ca3b994fc | bullet 4: pass; bullet 12: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-04.log |
| S13.policy-rails | pass | bd0ca3b994fc | bullet 4: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-04.log |
| S13.risk-extraction | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-01.log |
| S13.risk-levels | pass | bd0ca3b994fc | bullet 4: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-04.log |
| S13.secret-injection | pass | bd0ca3b994fc | bullet 5: pass; bullet 13: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-05.log |
| S13.secret-sources | pass | bd0ca3b994fc | bullet 5: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-05.log |
| S13.security-policy-prompt | pass | bd0ca3b994fc | bullet 1: pass; bullet 11: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-01.log |
| S13.settings-security | pass | bd0ca3b994fc | bullet 4: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-04.log |
| S13.toolshield | pass | bd0ca3b994fc | bullet 4: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk-verify/S13/transcripts/S13-security-confirmation-04.log |
| S17.agent-tool-init | pass | bd0ca3b994fc | bullet 7: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-07.log |
| S17.annotations-and-resources | pass | bd0ca3b994fc | bullet 1: pass; bullet 3: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.auto-naming | pass | bd0ca3b994fc | bullet 2: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.auto-registration | pass | bd0ca3b994fc | bullet 2: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.catalog | pass | bd0ca3b994fc | bullet 2: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.client-tool-ack | pass | bd0ca3b994fc | bullet 8: pass; bullet 11: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-08.log |
| S17.client-tool-registration | pass | bd0ca3b994fc | bullet 9: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-09.log |
| S17.client-tool-schema | pass | bd0ca3b994fc | bullet 8: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-08.log |
| S17.client-tool-spec | pass | bd0ca3b994fc | bullet 9: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-09.log |
| S17.client-tools-conversation | pass | bd0ca3b994fc | bullet 8: pass; bullet 9: pass; bullet 11: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-08.log |
| S17.custom-tool-definition | pass | bd0ca3b994fc | bullet 1: pass; bullet 3: pass; bullet 10: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.execute-tool | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.injected-fields | pass | bd0ca3b994fc | bullet 3: pass; bullet 4: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.llm-schemas | pass | bd0ca3b994fc | bullet 3: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.module-qualnames | pass | bd0ca3b994fc | bullet 2: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.output-coercion | pass | bd0ca3b994fc | bullet 3: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.py-type | pass | bd0ca3b994fc | bullet 3: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.register-tool | pass | bd0ca3b994fc | bullet 2: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.resolve-tool | pass | bd0ca3b994fc | bullet 1: pass; bullet 2: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.schema-opt-out | pass | bd0ca3b994fc | bullet 4: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-04.log |
| S17.schema-serialization | pass | bd0ca3b994fc | bullet 3: pass; bullet 6: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.tool-set | pass | bd0ca3b994fc | bullet 1: pass; bullet 10: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.tool-spec | pass | bd0ca3b994fc | bullet 1: pass; bullet 2: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.usability | pass | bd0ca3b994fc | bullet 2: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S17/transcripts/S17-custom-and-client-tools-02.log |
| S20.automation-context | pass | bd0ca3b994fc | bullet 8: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-08.log |
| S20.automation-headers | pass | bd0ca3b994fc | bullet 8: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-08.log |
| S20.automation-kwargs | pass | bd0ca3b994fc | bullet 8: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-08.log |
| S20.conversation-args | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-01.log |
| S20.delegate-trace | pass | bd0ca3b994fc | bullet 6: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-06.log |
| S20.enable-gate | pass | bd0ca3b994fc | bullet 1: pass; bullet 3: pass; bullet 7: pass; bullet 8: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-01.log |
| S20.env-conversation-defaults | pass | bd0ca3b994fc | bullet 2: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-02.log |
| S20.external-entry | pass | bd0ca3b994fc | bullet 2: pass; bullet 7: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-02.log |
| S20.gateway-attribution | pass | bd0ca3b994fc | bullet 11: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-11.log |
| S20.get-env | pass | bd0ca3b994fc | bullet 8: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-08.log |
| S20.laminar-init | pass | bd0ca3b994fc | bullet 3: pass; bullet 17: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-03.log |
| S20.lazy-import | pass | bd0ca3b994fc | bullet 7: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-07.log |
| S20.llm-retry-log | pass | bd0ca3b994fc | bullet 10: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-10.log |
| S20.llm-span | pass | bd0ca3b994fc | bullet 4: pass; bullet 12: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-04.log |
| S20.llm-span-content | pass | bd0ca3b994fc | bullet 5: pass; bullet 12: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-05.log |
| S20.logger-config | pass | bd0ca3b994fc | bullet 9: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-09.log |
| S20.logger-quiet-thirdparty | pass | bd0ca3b994fc | bullet 9: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-09.log |
| S20.otel-backend | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-01.log |
| S20.parallel-span-context | pass | bd0ca3b994fc | bullet 1: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-01.log |
| S20.rolling-log-view | pass | bd0ca3b994fc | bullet 9: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-09.log |
| S20.root-span | pass | bd0ca3b994fc | bullet 1: pass; bullet 12: pass; bullet 17: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-01.log |
| S20.step-and-tool-spans | pass | bd0ca3b994fc | bullet 1: pass; bullet 12: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-01.log |
| S20.trajectory-capture | pass | bd0ca3b994fc | bullet 13: pass; bullet 16: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-13.log |
| S20.trajectory-journal-lost | pass | bd0ca3b994fc | bullet 15: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-15.log |
| S20.trajectory-model-calls | pass | bd0ca3b994fc | bullet 16: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-16.log |
| S20.trajectory-resume | pass | bd0ca3b994fc | bullet 13: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-13.log |
| S20.utility-operation-metadata | pass | bd0ca3b994fc | bullet 4: pass | /tmp/claude-0/-home-user/a9af56f9-5ac7-5f85-9a8a-769c5d968afc/scratchpad/sdk/pass/S20/transcripts/S20-observability-04.log |
