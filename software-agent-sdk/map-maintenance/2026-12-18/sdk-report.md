## Conflicting attempts

- S02.error-mapping: fail at 2026-12-18T08:42:06+00:00, pass at 2026-12-18T08:55:14+00:00, fail at 2026-12-18T09:19:19+00:00
- S08.ambient-plugins: fail at 2026-12-18T09:02:47+00:00, pass at 2026-12-18T09:05:00+00:00
- S08.conversation-attach: fail at 2026-12-18T09:02:47+00:00, pass at 2026-12-18T09:05:00+00:00
- S13.llm-analyzer: fail at 2026-12-18T08:27:20+00:00, fail at 2026-12-18T08:33:29+00:00, fail at 2026-12-18T09:00:40+00:00, pass at 2026-12-18T09:25:15+00:00

## Checks

| Feature | Result | Revision | Note | Transcript |
|---|---|---|---|---|
| S01.context-overflow | fail | 4193e0421bc7 | bullet 22: pass; bullet 23: fail (block 1 exited 1); bullet 27: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-23.log |
| S01.malformed-tool-call | fail | 4193e0421bc7 | bullet 3: pass; bullet 4: fail (block 1 exited 1) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-04.log |
| S02.error-mapping | fail | eeb260640751 | bullet 16: pass; bullet 17: fail (block 1 exited 1); bullet 32: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-17.log |
| S02.responses-reasoning | fail | eeb260640751 | bullet 2: pass; bullet 6: fail (block 1 exited 1); bullet 33: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-06.log |
| S02.stream-sync-iterable | fail | eeb260640751 | bullet 5: fail (block 1 exited 1) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-05.log |
| S02.streaming | fail | eeb260640751 | bullet 3: pass; bullet 6: fail (block 1 exited 1); bullet 30: pass; bullet 31: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-06.log |
| S03.model-router-before-first-run | fail | 4193e0421bc7 | bullet 10: fail (block 1 exited 1) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-10.log |
| S03.registry-stats-wiring | fail | 4193e0421bc7 | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 24: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-02.log |
| S04.goal-asked-branch | fail | 4193e0421bc7 | bullet 27: fail (block 1 exited 1) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-27.log |
| S04.title-prompt | fail | 4193e0421bc7 | bullet 30: fail (block 1 exited 1) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-30.log |
| S06.soft-vs-hard | fail | 4193e0421bc7 | bullet 10: pass; bullet 12: fail (block 1 exited 1); bullet 24: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-12.log |
| S06.summarizing-size | fail | 4193e0421bc7 | bullet 5: pass; bullet 12: fail (block 1 exited 1); bullet 13: fail (block 1 exited 1); bullet 20: pass; bullet 21: pass; bullet 24: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-12.log |
| S06.summary-llm-router | fail | 4193e0421bc7 | bullet 6: fail (block 1 exited 1) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-06.log |
| S07.disabled-skills | fail | eeb260640751 | bullet 5: pass; bullet 6: fail (block 1 exited 1) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-06.log |
| S07.installed-lifecycle | fail | eeb260640751 | bullet 7: pass; bullet 15: fail (block 1 exited 1) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-15.log |
| S09.observation | fail | 5c26fdcb32fd | bullet 1: pass; bullet 14: pass; bullet 15: fail (block 1 exited 1); bullet 16: pass; bullet 17: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-15.log |
| S09.session-recovery | fail | 5c26fdcb32fd | bullet 12: pass; bullet 13: fail (block 1 exited 1) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-13.log |
| S09.startup-failure-tolerated | fail | 5c26fdcb32fd | bullet 3: pass; bullet 4: fail (block 1 exited 1) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-04.log |
| S10.command-exec | fail | eeb260640751 | bullet 1: pass; bullet 5: fail (block 1 exited 1); bullet 6: pass; bullet 10: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S10/transcripts/S10-hooks-05.log |
| S10.user-prompt-block | fail | eeb260640751 | bullet 3: pass; bullet 4: fail (block 1 exited 1) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S10/transcripts/S10-hooks-04.log |
| S10.user-prompt-context | fail | eeb260640751 | bullet 1: pass; bullet 4: fail (block 1 exited 1); bullet 10: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S10/transcripts/S10-hooks-04.log |
| S11.task-persistence | fail | 5c26fdcb32fd | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 9: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-02.log |
| S11.task-resume | fail | 5c26fdcb32fd | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 13: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-02.log |
| S13.confirm-approve-reject | fail | 4193e0421bc7 | bullet 1: pass; bullet 8: fail (block 1 exited 1); bullet 12: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S13/transcripts/S13-security-confirmation-08.log |
| S13.confirm-wait | fail | 4193e0421bc7 | bullet 1: pass; bullet 8: fail (block 1 exited 1) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S13/transcripts/S13-security-confirmation-08.log |
| S13.mask-output | fail | 4193e0421bc7 | bullet 3: pass; bullet 4: fail (block 1 exited 1); bullet 5: pass; bullet 11: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S13/transcripts/S13-security-confirmation-04.log |
| S13.secret-registry | fail | 4193e0421bc7 | bullet 3: pass; bullet 4: fail (block 1 exited 1) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S13/transcripts/S13-security-confirmation-04.log |
| S14.apply-patch | fail | eeb260640751 | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 3: pass; bullet 17: pass; bullet 21: pass; bullet 24: pass; bullet 25: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-02.log |
| S14.gemini-file-tools | fail | eeb260640751 | bullet 21: pass; bullet 22: fail (block 1 exited 1); bullet 24: pass; bullet 25: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-22.log |
| S14.glob | fail | eeb260640751 | bullet 1: pass; bullet 17: pass; bullet 18: pass; bullet 19: fail (block 1 exited 1) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-19.log |
| S14.terminal-exec | fail | eeb260640751 | bullet 1: pass; bullet 4: pass; bullet 5: pass; bullet 10: fail (block 1 exited 1); bullet 12: pass; bullet 23: pass; bullet 25: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-10.log |
| S14.terminal-input-encoding | fail | eeb260640751 | bullet 4: pass; bullet 5: pass; bullet 7: fail (block 1 exited 1); bullet 11: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-07.log |
| S14.terminal-timeout | fail | eeb260640751 | bullet 4: pass; bullet 5: pass; bullet 9: fail (block 1 exited 1) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-09.log |
| S17.schema-constraints | fail | eeb260640751 | bullet 5: fail (block 1 exited 1) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-05.log |
| S20.trajectory-export | fail | 4193e0421bc7 | bullet 13: pass; bullet 14: fail (block 1 exited 1) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-14.log |
| S21.npx-cache-warm | fail | eeb260640751 | bullet 7: fail (block 1 exited 1) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-07.log |
| S05.token-event | blocked | 4193e0421bc7 | bullet 14: blocked (bullet is labeled blocked) |  |
| S14.terminal-windows | blocked | eeb260640751 | bullet 15: blocked (bullet is labeled blocked) |  |
| S19.profile-store-case-variant | blocked | eeb260640751 | bullet 10: blocked (block 1 is blocked (exit 3: a missing prerequisite)) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-10.log |
| S21.live-turn | blocked | eeb260640751 | bullet 19: blocked (bullet is labeled blocked) |  |
| S01.ask-agent | pass | 4193e0421bc7 | bullet 20: pass; bullet 24: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-20.log |
| S01.async-step | pass | 4193e0421bc7 | bullet 18: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-18.log |
| S01.content-policy | pass | 4193e0421bc7 | bullet 3: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-03.log |
| S01.empty-reply-nudge | pass | 4193e0421bc7 | bullet 6: pass; bullet 7: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-06.log |
| S01.finish-truncates-batch | pass | 4193e0421bc7 | bullet 14: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-14.log |
| S01.image-input | pass | 4193e0421bc7 | bullet 19: pass; bullet 28: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-19.log |
| S01.image-non-vision | pass | 4193e0421bc7 | bullet 19: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-19.log |
| S01.iterative-refinement | pass | 4193e0421bc7 | bullet 26: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-26.log |
| S01.max-budget | pass | 4193e0421bc7 | bullet 9: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-09.log |
| S01.max-iterations | pass | 4193e0421bc7 | bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-08.log |
| S01.message-continues-turn | pass | 4193e0421bc7 | bullet 5: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-05.log |
| S01.message-while-running | pass | 4193e0421bc7 | bullet 17: pass; bullet 18: pass; bullet 25: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-17.log |
| S01.parallel-resource-locks | pass | 4193e0421bc7 | bullet 15: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-15.log |
| S01.parallel-tools | pass | 4193e0421bc7 | bullet 14: pass; bullet 25: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-14.log |
| S01.response-dispatch | pass | 4193e0421bc7 | bullet 1: pass; bullet 2: pass; bullet 5: pass; bullet 24: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-01.log |
| S01.run-to-finish | pass | 4193e0421bc7 | bullet 1: pass; bullet 24: pass; bullet 27: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-01.log |
| S01.structured-output | pass | 4193e0421bc7 | bullet 21: pass; bullet 25: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-21.log |
| S01.stuck-detect | pass | 4193e0421bc7 | bullet 10: pass; bullet 25: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-10.log |
| S01.stuck-nudge | pass | 4193e0421bc7 | bullet 13: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-13.log |
| S01.stuck-recover | pass | 4193e0421bc7 | bullet 10: pass; bullet 11: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-10.log |
| S01.stuck-thresholds | pass | 4193e0421bc7 | bullet 12: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-12.log |
| S01.tool-exception | pass | 4193e0421bc7 | bullet 16: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-16.log |
| S01.unknown-tool | pass | 4193e0421bc7 | bullet 3: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S01/transcripts/S01-agent-loop-03.log |
| S02.anthropic-thinking | pass | eeb260640751 | bullet 9: pass; bullet 33: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-09.log |
| S02.api-mode | pass | eeb260640751 | bullet 1: pass; bullet 2: pass; bullet 30: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-01.log |
| S02.chat-replay-route | pass | eeb260640751 | bullet 4: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-04.log |
| S02.combined-metrics-model | pass | eeb260640751 | bullet 29: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-29.log |
| S02.completion | pass | eeb260640751 | bullet 1: pass; bullet 30: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-01.log |
| S02.context-window-guard | pass | eeb260640751 | bullet 20: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-20.log |
| S02.conversation-stats | pass | eeb260640751 | bullet 27: pass; bullet 28: pass; bullet 31: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-27.log |
| S02.cost-currency | pass | eeb260640751 | bullet 28: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-28.log |
| S02.image-adapter-loss | pass | eeb260640751 | bullet 24: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-24.log |
| S02.image-inline | pass | eeb260640751 | bullet 22: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-22.log |
| S02.image-request-guard | pass | eeb260640751 | bullet 23: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-23.log |
| S02.log-completions | pass | eeb260640751 | bullet 1: pass; bullet 25: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-01.log |
| S02.message-formatting | pass | eeb260640751 | bullet 21: pass; bullet 31: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-21.log |
| S02.metrics | pass | eeb260640751 | bullet 1: pass; bullet 7: pass; bullet 27: pass; bullet 28: pass; bullet 30: pass; bullet 31: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-01.log |
| S02.model-features | pass | eeb260640751 | bullet 11: pass; bullet 12: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-11.log |
| S02.native-tool-calling | pass | eeb260640751 | bullet 1: pass; bullet 13: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-01.log |
| S02.no-response-retry | pass | eeb260640751 | bullet 15: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-15.log |
| S02.pricing-override | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-01.log |
| S02.prompt-caching | pass | eeb260640751 | bullet 9: pass; bullet 18: pass; bullet 19: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-09.log |
| S02.prompted-tool-calling | pass | eeb260640751 | bullet 13: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-13.log |
| S02.reasoning-content | pass | eeb260640751 | bullet 1: pass; bullet 3: pass; bullet 4: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-01.log |
| S02.reasoning-options | pass | eeb260640751 | bullet 11: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-11.log |
| S02.retries | pass | eeb260640751 | bullet 14: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-14.log |
| S02.serialization | pass | eeb260640751 | bullet 26: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-26.log |
| S02.stream-no-callback | pass | eeb260640751 | bullet 3: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-03.log |
| S02.thinking-text-reply | pass | eeb260640751 | bullet 10: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-10.log |
| S02.timeouts | pass | eeb260640751 | bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-08.log |
| S02.token-count | pass | eeb260640751 | bullet 20: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S02/transcripts/S02-llm-core-20.log |
| S03.agent-llm-discovery | pass | 4193e0421bc7 | bullet 4: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-04.log |
| S03.fallback-metrics | pass | 4193e0421bc7 | bullet 11: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-11.log |
| S03.fallback-profile-resolution | pass | 4193e0421bc7 | bullet 11: pass; bullet 12: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-11.log |
| S03.fallback-skip | pass | 4193e0421bc7 | bullet 11: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-11.log |
| S03.fallback-transient | pass | 4193e0421bc7 | bullet 11: pass; bullet 25: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-11.log |
| S03.meta-profile-store | pass | 4193e0421bc7 | bullet 22: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-22.log |
| S03.model-router-add-route | pass | 4193e0421bc7 | bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-08.log |
| S03.model-router-selection | pass | 4193e0421bc7 | bullet 7: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-07.log |
| S03.model-router-switch-replaces | pass | 4193e0421bc7 | bullet 9: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-09.log |
| S03.multimodal-router-images | pass | 4193e0421bc7 | bullet 5: pass; bullet 26: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-05.log |
| S03.multimodal-router-text | pass | 4193e0421bc7 | bullet 5: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-05.log |
| S03.profile-concurrency-limits | pass | 4193e0421bc7 | bullet 13: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-13.log |
| S03.profile-migration | pass | 4193e0421bc7 | bullet 13: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-13.log |
| S03.profile-save-load | pass | 4193e0421bc7 | bullet 13: pass; bullet 25: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-13.log |
| S03.profile-secrets | pass | 4193e0421bc7 | bullet 12: pass; bullet 13: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-12.log |
| S03.provider-connections | pass | 4193e0421bc7 | bullet 14: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-14.log |
| S03.random-router | pass | 4193e0421bc7 | bullet 6: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-06.log |
| S03.registry-crud | pass | 4193e0421bc7 | bullet 1: pass; bullet 25: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-01.log |
| S03.registry-independent-metrics | pass | 4193e0421bc7 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-01.log |
| S03.route-task-to-model | pass | 4193e0421bc7 | bullet 20: pass; bullet 21: pass; bullet 26: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-20.log |
| S03.router-validation | pass | 4193e0421bc7 | bullet 6: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-06.log |
| S03.session-per-conversation | pass | 4193e0421bc7 | bullet 3: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-03.log |
| S03.subscription-login | pass | 4193e0421bc7 | bullet 23: pass; bullet 27: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-23.log |
| S03.subscription-requests | pass | 4193e0421bc7 | bullet 23: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-23.log |
| S03.switch-keeps-usage | pass | 4193e0421bc7 | bullet 17: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-17.log |
| S03.switch-llm-object | pass | 4193e0421bc7 | bullet 16: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-16.log |
| S03.switch-llm-tool | pass | 4193e0421bc7 | bullet 19: pass; bullet 26: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-19.log |
| S03.switch-profile | pass | 4193e0421bc7 | bullet 15: pass; bullet 24: pass; bullet 26: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-15.log |
| S03.switch-reasoning-effort | pass | 4193e0421bc7 | bullet 18: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S03/transcripts/S03-llm-routing-profiles-18.log |
| S04.arun-interrupt | pass | 4193e0421bc7 | bullet 16: pass; bullet 38: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-16.log |
| S04.arun-pause-persisted | pass | 4193e0421bc7 | bullet 17: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-17.log |
| S04.ask-agent-usage-saved | pass | 4193e0421bc7 | bullet 5: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-05.log |
| S04.async-callback | pass | 4193e0421bc7 | bullet 15: pass; bullet 37: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-15.log |
| S04.callbacks | pass | 4193e0421bc7 | bullet 2: pass; bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-02.log |
| S04.cancel-token | pass | 4193e0421bc7 | bullet 18: pass; bullet 38: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-18.log |
| S04.cipher-any-key | pass | 4193e0421bc7 | bullet 23: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-23.log |
| S04.close | pass | 4193e0421bc7 | bullet 11: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-11.log |
| S04.conversation-id | pass | 4193e0421bc7 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-01.log |
| S04.conversation-sender | pass | 4193e0421bc7 | bullet 32: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-32.log |
| S04.custom-file-store | pass | 4193e0421bc7 | bullet 7: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-07.log |
| S04.factory | pass | 4193e0421bc7 | bullet 1: pass; bullet 36: pass; bullet 40: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-01.log |
| S04.final-response | pass | 4193e0421bc7 | bullet 29: pass; bullet 36: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-29.log |
| S04.fork | pass | 4193e0421bc7 | bullet 21: pass; bullet 38: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-21.log |
| S04.fork-branch | pass | 4193e0421bc7 | bullet 24: pass; bullet 38: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-24.log |
| S04.fork-keeps-secrets | pass | 4193e0421bc7 | bullet 22: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-22.log |
| S04.goal-asked | pass | 4193e0421bc7 | bullet 26: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-26.log |
| S04.goal-loop | pass | 4193e0421bc7 | bullet 25: pass; bullet 38: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-25.log |
| S04.interactive-terminal | pass | 4193e0421bc7 | bullet 28: pass; bullet 39: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-28.log |
| S04.pause | pass | 4193e0421bc7 | bullet 12: pass; bullet 13: pass; bullet 37: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-12.log |
| S04.pause-during-startup | pass | 4193e0421bc7 | bullet 14: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-14.log |
| S04.persist-events | pass | 4193e0421bc7 | bullet 2: pass; bullet 3: pass; bullet 37: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-02.log |
| S04.resolution-judge | pass | 4193e0421bc7 | bullet 35: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-35.log |
| S04.resolution-verdict | pass | 4193e0421bc7 | bullet 34: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-34.log |
| S04.resume | pass | 4193e0421bc7 | bullet 2: pass; bullet 4: pass; bullet 36: pass; bullet 37: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-02.log |
| S04.resume-agent-compat | pass | 4193e0421bc7 | bullet 6: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-06.log |
| S04.run-error | pass | 4193e0421bc7 | bullet 9: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-09.log |
| S04.run-full-disk | pass | 4193e0421bc7 | bullet 10: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-10.log |
| S04.secrets-constructor | pass | 4193e0421bc7 | bullet 19: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-19.log |
| S04.secrets-masking | pass | 4193e0421bc7 | bullet 19: pass; bullet 37: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-19.log |
| S04.secrets-update | pass | 4193e0421bc7 | bullet 19: pass; bullet 37: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-19.log |
| S04.stats | pass | 4193e0421bc7 | bullet 31: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-31.log |
| S04.title-and-tags | pass | 4193e0421bc7 | bullet 29: pass; bullet 38: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-29.log |
| S04.turn-pickup | pass | 4193e0421bc7 | bullet 33: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-33.log |
| S04.visualizer-custom | pass | 4193e0421bc7 | bullet 20: pass; bullet 38: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-20.log |
| S04.visualizer-default | pass | 4193e0421bc7 | bullet 20: pass; bullet 37: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S04/transcripts/S04-local-conversation-20.log |
| S05.completion-log-event | pass | 4193e0421bc7 | bullet 4: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S05/transcripts/S05-events-04.log |
| S05.error-classification | pass | 4193e0421bc7 | bullet 4: pass; bullet 5: pass; bullet 6: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S05/transcripts/S05-events-04.log |
| S05.event-base | pass | 4193e0421bc7 | bullet 1: pass; bullet 3: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S05/transcripts/S05-events-01.log |
| S05.event-cache | pass | 4193e0421bc7 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S05/transcripts/S05-events-01.log |
| S05.event-log-append | pass | 4193e0421bc7 | bullet 7: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S05/transcripts/S05-events-07.log |
| S05.event-log-files | pass | 4193e0421bc7 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S05/transcripts/S05-events-01.log |
| S05.event-log-recovery | pass | 4193e0421bc7 | bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S05/transcripts/S05-events-08.log |
| S05.event-tree | pass | 4193e0421bc7 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S05/transcripts/S05-events-01.log |
| S05.events-to-messages | pass | 4193e0421bc7 | bullet 1: pass; bullet 2: pass; bullet 10: pass; bullet 12: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S05/transcripts/S05-events-01.log |
| S05.json-roundtrip | pass | 4193e0421bc7 | bullet 1: pass; bullet 10: pass; bullet 11: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S05/transcripts/S05-events-01.log |
| S05.naive-stored-timestamp | pass | 4193e0421bc7 | bullet 3: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S05/transcripts/S05-events-03.log |
| S05.openai-format | pass | 4193e0421bc7 | bullet 1: pass; bullet 10: pass; bullet 11: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S05/transcripts/S05-events-01.log |
| S05.resume-tool-gone | pass | 4193e0421bc7 | bullet 9: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S05/transcripts/S05-events-09.log |
| S05.resume-transcript | pass | 4193e0421bc7 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S05/transcripts/S05-events-01.log |
| S05.streaming-delta | pass | 4193e0421bc7 | bullet 4: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S05/transcripts/S05-events-04.log |
| S05.system-prompt-blocks | pass | 4193e0421bc7 | bullet 13: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S05/transcripts/S05-events-13.log |
| S05.to-llm-message | pass | 4193e0421bc7 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S05/transcripts/S05-events-01.log |
| S05.unmatched-actions | pass | 4193e0421bc7 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S05/transcripts/S05-events-01.log |
| S05.visualize | pass | 4193e0421bc7 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S05/transcripts/S05-events-01.log |
| S06.condense-pending-action | pass | 4193e0421bc7 | bullet 16: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-16.log |
| S06.condenser-resume | pass | 4193e0421bc7 | bullet 18: pass; bullet 21: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-18.log |
| S06.context-datetime | pass | 4193e0421bc7 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-01.log |
| S06.context-overflow-request | pass | 4193e0421bc7 | bullet 17: pass; bullet 24: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-17.log |
| S06.context-secrets | pass | 4193e0421bc7 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-01.log |
| S06.context-skills | pass | 4193e0421bc7 | bullet 1: pass; bullet 23: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-01.log |
| S06.context-suffixes | pass | 4193e0421bc7 | bullet 1: pass; bullet 23: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-01.log |
| S06.hard-reset | pass | 4193e0421bc7 | bullet 14: pass; bullet 24: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-14.log |
| S06.manual-condense | pass | 4193e0421bc7 | bullet 15: pass; bullet 20: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-15.log |
| S06.memory-load | pass | 4193e0421bc7 | bullet 4: pass; bullet 22: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-04.log |
| S06.memory-write-path | pass | 4193e0421bc7 | bullet 4: pass; bullet 22: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-04.log |
| S06.noop-condenser | pass | 4193e0421bc7 | bullet 8: pass; bullet 19: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-08.log |
| S06.observation-dispositions | pass | 4193e0421bc7 | bullet 9: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-09.log |
| S06.persona-soul | pass | 4193e0421bc7 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-02.log |
| S06.pipeline-condenser | pass | 4193e0421bc7 | bullet 19: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-19.log |
| S06.project-prompt-edits | pass | 4193e0421bc7 | bullet 3: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-03.log |
| S06.summarizing-reasons | pass | 4193e0421bc7 | bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-08.log |
| S06.summarizing-tokens | pass | 4193e0421bc7 | bullet 7: pass; bullet 11: pass; bullet 24: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-07.log |
| S06.summary-llm-streaming | pass | 4193e0421bc7 | bullet 5: pass; bullet 21: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-05.log |
| S06.summary-only-reset | pass | 4193e0421bc7 | bullet 11: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-11.log |
| S06.system-prompt-custom | pass | 4193e0421bc7 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-02.log |
| S06.system-prompt-model-specific | pass | 4193e0421bc7 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-02.log |
| S06.system-prompt-registry | pass | 4193e0421bc7 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-02.log |
| S06.view | pass | 4193e0421bc7 | bullet 5: pass; bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-05.log |
| S06.view-atomicity | pass | 4193e0421bc7 | bullet 5: pass; bullet 20: pass; bullet 25: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S06/transcripts/S06-context-condensers-05.log |
| S07.agentskills-load | pass | eeb260640751 | bullet 2: pass; bullet 14: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-02.log |
| S07.agentskills-trigger | pass | eeb260640751 | bullet 2: pass; bullet 14: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-02.log |
| S07.available-skills-prompt | pass | eeb260640751 | bullet 2: pass; bullet 3: pass; bullet 12: pass; bullet 17: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-02.log |
| S07.disable-model-invocation | pass | eeb260640751 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-02.log |
| S07.inline-commands | pass | eeb260640751 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-02.log |
| S07.invoke-skill-autoattach | pass | eeb260640751 | bullet 2: pass; bullet 12: pass; bullet 14: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-02.log |
| S07.invoke-skill-run | pass | eeb260640751 | bullet 2: pass; bullet 12: pass; bullet 17: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-02.log |
| S07.keyword-trigger | pass | eeb260640751 | bullet 1: pass; bullet 13: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-01.log |
| S07.load-project-flag | pass | eeb260640751 | bullet 5: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-05.log |
| S07.marketplace-install | pass | eeb260640751 | bullet 7: pass; bullet 8: pass; bullet 16: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-07.log |
| S07.merge-precedence | pass | eeb260640751 | bullet 5: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-05.log |
| S07.message-suffixes | pass | eeb260640751 | bullet 1: pass; bullet 13: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-01.log |
| S07.path-rules | pass | eeb260640751 | bullet 4: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-04.log |
| S07.project-skills | pass | eeb260640751 | bullet 5: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-05.log |
| S07.public-skills | pass | eeb260640751 | bullet 9: pass; bullet 10: pass; bullet 13: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-09.log |
| S07.public-skills-switch | pass | eeb260640751 | bullet 11: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-11.log |
| S07.repo-skill-always-on | pass | eeb260640751 | bullet 1: pass; bullet 13: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-01.log |
| S07.resources | pass | eeb260640751 | bullet 2: pass; bullet 14: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-02.log |
| S07.serialization | pass | eeb260640751 | bullet 1: pass; bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-01.log |
| S07.skill-mcp-json | pass | eeb260640751 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-02.log |
| S07.task-trigger | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-01.log |
| S07.trigger-once | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-01.log |
| S07.user-skills | pass | eeb260640751 | bullet 5: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S07/transcripts/S07-skills-05.log |
| S08.agent-plugins-layout | pass | eeb260640751 | bullet 1: pass; bullet 21: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.agent-plugins-mcp | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.ambient-plugins | pass | eeb260640751 | bullet 2: pass; bullet 7: pass; bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-02.log |
| S08.claude-code-layout | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.commands-as-skills | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.conversation-attach | pass | eeb260640751 | bullet 2: pass; bullet 4: pass; bullet 20: pass; bullet 21: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-02.log |
| S08.fetch-cache | pass | eeb260640751 | bullet 4: pass; bullet 5: pass; bullet 6: pass; bullet 20: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-04.log |
| S08.installation-manager | pass | eeb260640751 | bullet 10: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-10.log |
| S08.installed-plugins | pass | eeb260640751 | bullet 7: pass; bullet 9: pass; bullet 20: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-07.log |
| S08.load-plugin-runtime | pass | eeb260640751 | bullet 14: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-14.log |
| S08.marketplace-auto-load | pass | eeb260640751 | bullet 13: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-13.log |
| S08.marketplace-catalog | pass | eeb260640751 | bullet 15: pass; bullet 16: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-15.log |
| S08.marketplace-catalog-kinds | pass | eeb260640751 | bullet 15: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-15.log |
| S08.marketplace-import-path | pass | eeb260640751 | bullet 19: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-19.log |
| S08.marketplace-manifest | pass | eeb260640751 | bullet 11: pass; bullet 22: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-11.log |
| S08.marketplace-registry | pass | eeb260640751 | bullet 12: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-12.log |
| S08.merge-semantics | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.path-containment | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.plugin-agents | pass | eeb260640751 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-02.log |
| S08.resolved-refs | pass | eeb260640751 | bullet 2: pass; bullet 20: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-02.log |
| S08.secret-expansion | pass | eeb260640751 | bullet 3: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-03.log |
| S08.source-parsing | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.strict-fetch | pass | eeb260640751 | bullet 17: pass; bullet 18: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S08/transcripts/S08-plugins-marketplace-17.log |
| S09.argument-validation | pass | 5c26fdcb32fd | bullet 1: pass; bullet 14: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-01.log |
| S09.config-model | pass | 5c26fdcb32fd | bullet 14: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-14.log |
| S09.config-secrets | pass | 5c26fdcb32fd | bullet 1: pass; bullet 14: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-01.log |
| S09.config-var-expansion | pass | 5c26fdcb32fd | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-01.log |
| S09.enabled-flag | pass | 5c26fdcb32fd | bullet 5: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-05.log |
| S09.filter-tools-regex | pass | 5c26fdcb32fd | bullet 2: pass; bullet 17: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-02.log |
| S09.http-sse-server | pass | 5c26fdcb32fd | bullet 7: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-07.log |
| S09.listing-timeout | pass | 5c26fdcb32fd | bullet 6: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-06.log |
| S09.oauth | pass | 5c26fdcb32fd | bullet 10: pass; bullet 11: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-10.log |
| S09.protocol-negotiation | pass | 5c26fdcb32fd | bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-08.log |
| S09.runtime-add-resume | pass | 5c26fdcb32fd | bullet 20: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-20.log |
| S09.runtime-add-retry-failed | pass | 5c26fdcb32fd | bullet 19: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-19.log |
| S09.runtime-add-servers | pass | 5c26fdcb32fd | bullet 18: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-18.log |
| S09.schema-conversion | pass | 5c26fdcb32fd | bullet 1: pass; bullet 14: pass; bullet 16: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-01.log |
| S09.secret-refs-in-calls | pass | 5c26fdcb32fd | bullet 1: pass; bullet 16: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-01.log |
| S09.session-reuse | pass | 5c26fdcb32fd | bullet 1: pass; bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-01.log |
| S09.startup-budget | pass | 5c26fdcb32fd | bullet 21: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-21.log |
| S09.static-auth | pass | 5c26fdcb32fd | bullet 9: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-09.log |
| S09.stdio-server | pass | 5c26fdcb32fd | bullet 1: pass; bullet 7: pass; bullet 16: pass; bullet 17: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-01.log |
| S09.tool-serialization | pass | 5c26fdcb32fd | bullet 14: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-14.log |
| S09.tools-list-changed | pass | 5c26fdcb32fd | bullet 1: pass; bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S09/transcripts/S09-mcp-01.log |
| S10.agent-hook | pass | eeb260640751 | bullet 7: pass; bullet 11: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S10/transcripts/S10-hooks-07.log |
| S10.async-hooks | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S10/transcripts/S10-hooks-01.log |
| S10.blocked-state-persistence | pass | eeb260640751 | bullet 3: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S10/transcripts/S10-hooks-03.log |
| S10.config-discovery | pass | eeb260640751 | bullet 1: pass; bullet 6: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S10/transcripts/S10-hooks-01.log |
| S10.config-format | pass | eeb260640751 | bullet 6: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S10/transcripts/S10-hooks-06.log |
| S10.definition-validation | pass | eeb260640751 | bullet 6: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S10/transcripts/S10-hooks-06.log |
| S10.execution-events | pass | eeb260640751 | bullet 1: pass; bullet 11: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S10/transcripts/S10-hooks-01.log |
| S10.exit-codes | pass | eeb260640751 | bullet 1: pass; bullet 6: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S10/transcripts/S10-hooks-01.log |
| S10.llm-follows-switch | pass | eeb260640751 | bullet 7: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S10/transcripts/S10-hooks-07.log |
| S10.matcher | pass | eeb260640751 | bullet 1: pass; bullet 6: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S10/transcripts/S10-hooks-01.log |
| S10.plugin-hooks-merge | pass | eeb260640751 | bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S10/transcripts/S10-hooks-08.log |
| S10.plugin-hooks-reload-once | pass | eeb260640751 | bullet 9: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S10/transcripts/S10-hooks-09.log |
| S10.post-tool-use | pass | eeb260640751 | bullet 1: pass; bullet 10: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S10/transcripts/S10-hooks-01.log |
| S10.pre-tool-use-block | pass | eeb260640751 | bullet 1: pass; bullet 10: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S10/transcripts/S10-hooks-01.log |
| S10.prompt-hook | pass | eeb260640751 | bullet 7: pass; bullet 12: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S10/transcripts/S10-hooks-07.log |
| S10.session-end-on-close | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S10/transcripts/S10-hooks-01.log |
| S10.session-start | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S10/transcripts/S10-hooks-01.log |
| S10.stop-hook | pass | eeb260640751 | bullet 1: pass; bullet 2: pass; bullet 10: pass; bullet 11: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkD-S10/transcripts/S10-hooks-01.log |
| S11.builtin-agents | pass | 5c26fdcb32fd | bullet 7: pass; bullet 9: pass; bullet 14: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-07.log |
| S11.conversation-autoregister | pass | 5c26fdcb32fd | bullet 9: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-09.log |
| S11.definition-factory | pass | 5c26fdcb32fd | bullet 6: pass; bullet 15: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-06.log |
| S11.definition-model | pass | 5c26fdcb32fd | bullet 6: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-06.log |
| S11.delegation-visualizer | pass | 5c26fdcb32fd | bullet 13: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-13.log |
| S11.factory-info | pass | 5c26fdcb32fd | bullet 7: pass; bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-07.log |
| S11.file-discovery | pass | 5c26fdcb32fd | bullet 6: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-06.log |
| S11.file-precedence | pass | 5c26fdcb32fd | bullet 6: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-06.log |
| S11.markdown-schema | pass | 5c26fdcb32fd | bullet 6: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-06.log |
| S11.plugin-agents | pass | 5c26fdcb32fd | bullet 6: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-06.log |
| S11.register-if-absent | pass | 5c26fdcb32fd | bullet 6: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-06.log |
| S11.register-programmatic | pass | 5c26fdcb32fd | bullet 1: pass; bullet 6: pass; bullet 14: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-01.log |
| S11.sub-agent-scope | pass | 5c26fdcb32fd | bullet 12: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-12.log |
| S11.task-confirmation | pass | 5c26fdcb32fd | bullet 10: pass; bullet 11: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-10.log |
| S11.task-errors | pass | 5c26fdcb32fd | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-hooks | pass | 5c26fdcb32fd | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-limits | pass | 5c26fdcb32fd | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-metrics | pass | 5c26fdcb32fd | bullet 1: pass; bullet 14: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-observability | pass | 5c26fdcb32fd | bullet 3: pass; bullet 5: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-03.log |
| S11.task-run | pass | 5c26fdcb32fd | bullet 1: pass; bullet 13: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-secrets | pass | 5c26fdcb32fd | bullet 4: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S11/transcripts/S11-subagents-delegation-04.log |
| S12.api-evaluate | pass | 4193e0421bc7 | bullet 3: pass; bullet 5: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S12/transcripts/S12-critic-03.log |
| S12.api-followup-prompt | pass | 4193e0421bc7 | bullet 1: pass; bullet 3: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S12/transcripts/S12-critic-01.log |
| S12.api-key-handling | pass | 4193e0421bc7 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S12/transcripts/S12-critic-01.log |
| S12.chat-template | pass | 4193e0421bc7 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S12/transcripts/S12-critic-01.log |
| S12.critic-display | pass | 4193e0421bc7 | bullet 1: pass; bullet 3: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S12/transcripts/S12-critic-01.log |
| S12.critic-result | pass | 4193e0421bc7 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S12/transcripts/S12-critic-01.log |
| S12.custom-refine-policy | pass | 4193e0421bc7 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S12/transcripts/S12-critic-01.log |
| S12.end-to-end-refinement | pass | 4193e0421bc7 | bullet 3: pass; bullet 4: pass; bullet 5: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S12/transcripts/S12-critic-03.log |
| S12.eval-mode | pass | 4193e0421bc7 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S12/transcripts/S12-critic-02.log |
| S12.refinement-config | pass | 4193e0421bc7 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S12/transcripts/S12-critic-01.log |
| S12.refinement-decision | pass | 4193e0421bc7 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S12/transcripts/S12-critic-02.log |
| S12.refinement-followup | pass | 4193e0421bc7 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S12/transcripts/S12-critic-02.log |
| S12.result-on-events | pass | 4193e0421bc7 | bullet 2: pass; bullet 4: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S12/transcripts/S12-critic-02.log |
| S12.rule-critics | pass | 4193e0421bc7 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S12/transcripts/S12-critic-01.log |
| S12.settings-critic | pass | 4193e0421bc7 | bullet 1: pass; bullet 3: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S12/transcripts/S12-critic-01.log |
| S13.analysis-event | pass | 4193e0421bc7 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S13/transcripts/S13-security-confirmation-01.log |
| S13.ensemble | pass | 4193e0421bc7 | bullet 2: pass; bullet 10: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S13/transcripts/S13-security-confirmation-02.log |
| S13.grayswan | pass | 4193e0421bc7 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S13/transcripts/S13-security-confirmation-02.log |
| S13.llm-analyzer | pass | 5c26fdcb32fd | bullet 1: pass; bullet 8: pass; bullet 12: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S13-rerun/transcripts/S13-security-confirmation-01.log |
| S13.mask-async | pass | 4193e0421bc7 | bullet 6: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S13/transcripts/S13-security-confirmation-06.log |
| S13.mask-models | pass | 4193e0421bc7 | bullet 3: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S13/transcripts/S13-security-confirmation-03.log |
| S13.mask-thinking | pass | 4193e0421bc7 | bullet 7: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S13/transcripts/S13-security-confirmation-07.log |
| S13.mask-tool-output | pass | 4193e0421bc7 | bullet 3: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S13/transcripts/S13-security-confirmation-03.log |
| S13.pattern-analyzer | pass | 4193e0421bc7 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S13/transcripts/S13-security-confirmation-02.log |
| S13.policies | pass | 4193e0421bc7 | bullet 2: pass; bullet 10: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S13/transcripts/S13-security-confirmation-02.log |
| S13.policy-rails | pass | 4193e0421bc7 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S13/transcripts/S13-security-confirmation-02.log |
| S13.risk-extraction | pass | 4193e0421bc7 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S13/transcripts/S13-security-confirmation-01.log |
| S13.risk-levels | pass | 4193e0421bc7 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S13/transcripts/S13-security-confirmation-02.log |
| S13.secret-injection | pass | 4193e0421bc7 | bullet 3: pass; bullet 11: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S13/transcripts/S13-security-confirmation-03.log |
| S13.secret-sources | pass | 4193e0421bc7 | bullet 3: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S13/transcripts/S13-security-confirmation-03.log |
| S13.security-policy-prompt | pass | 4193e0421bc7 | bullet 1: pass; bullet 9: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S13/transcripts/S13-security-confirmation-01.log |
| S13.settings-security | pass | 4193e0421bc7 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S13/transcripts/S13-security-confirmation-02.log |
| S13.toolshield | pass | 4193e0421bc7 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S13/transcripts/S13-security-confirmation-02.log |
| S14.file-editor-edit | pass | eeb260640751 | bullet 16: pass; bullet 23: pass; bullet 25: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-16.log |
| S14.file-editor-validation | pass | eeb260640751 | bullet 16: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-16.log |
| S14.file-editor-view | pass | eeb260640751 | bullet 16: pass; bullet 25: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-16.log |
| S14.grep | pass | eeb260640751 | bullet 1: pass; bullet 17: pass; bullet 20: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-01.log |
| S14.preset-default | pass | eeb260640751 | bullet 21: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-21.log |
| S14.preset-gpt5-gemini | pass | eeb260640751 | bullet 21: pass; bullet 24: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-21.log |
| S14.shared-working-dir | pass | eeb260640751 | bullet 1: pass; bullet 23: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-01.log |
| S14.terminal-backend-select | pass | eeb260640751 | bullet 4: pass; bullet 5: pass; bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-04.log |
| S14.terminal-cleanup | pass | eeb260640751 | bullet 4: pass; bullet 5: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-04.log |
| S14.terminal-env | pass | eeb260640751 | bullet 4: pass; bullet 5: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-04.log |
| S14.terminal-interactive | pass | eeb260640751 | bullet 4: pass; bullet 6: pass; bullet 25: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-04.log |
| S14.terminal-metadata | pass | eeb260640751 | bullet 4: pass; bullet 5: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-04.log |
| S14.terminal-observation-wait-cap | pass | eeb260640751 | bullet 13: pass; bullet 14: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-13.log |
| S14.terminal-output-truncation | pass | eeb260640751 | bullet 4: pass; bullet 5: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-04.log |
| S14.terminal-pane-pool | pass | eeb260640751 | bullet 5: pass; bullet 6: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-05.log |
| S14.terminal-reset | pass | eeb260640751 | bullet 4: pass; bullet 5: pass; bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-04.log |
| S14.terminal-secret-masking | pass | eeb260640751 | bullet 4: pass; bullet 5: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-04.log |
| S14.terminal-shell-exit | pass | eeb260640751 | bullet 13: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-13.log |
| S14.tool-output-masking | pass | eeb260640751 | bullet 16: pass; bullet 17: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S14/transcripts/S14-core-tools-16.log |
| S17.agent-tool-init | pass | eeb260640751 | bullet 7: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-07.log |
| S17.annotations-and-resources | pass | eeb260640751 | bullet 1: pass; bullet 3: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.auto-naming | pass | eeb260640751 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.auto-registration | pass | eeb260640751 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.catalog | pass | eeb260640751 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.client-tool-ack | pass | eeb260640751 | bullet 8: pass; bullet 11: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-08.log |
| S17.client-tool-registration | pass | eeb260640751 | bullet 9: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-09.log |
| S17.client-tool-schema | pass | eeb260640751 | bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-08.log |
| S17.client-tool-spec | pass | eeb260640751 | bullet 9: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-09.log |
| S17.client-tools-conversation | pass | eeb260640751 | bullet 8: pass; bullet 9: pass; bullet 11: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-08.log |
| S17.custom-tool-definition | pass | eeb260640751 | bullet 1: pass; bullet 3: pass; bullet 10: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.execute-tool | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.injected-fields | pass | eeb260640751 | bullet 3: pass; bullet 4: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.llm-schemas | pass | eeb260640751 | bullet 3: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.module-qualnames | pass | eeb260640751 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.output-coercion | pass | eeb260640751 | bullet 3: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.py-type | pass | eeb260640751 | bullet 3: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.register-tool | pass | eeb260640751 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.resolve-tool | pass | eeb260640751 | bullet 1: pass; bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.schema-opt-out | pass | eeb260640751 | bullet 4: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-04.log |
| S17.schema-serialization | pass | eeb260640751 | bullet 3: pass; bullet 6: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.tool-set | pass | eeb260640751 | bullet 1: pass; bullet 10: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.tool-spec | pass | eeb260640751 | bullet 1: pass; bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.usability | pass | eeb260640751 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S17/transcripts/S17-custom-and-client-tools-02.log |
| S19.acp-providers-catalog | pass | eeb260640751 | bullet 4: pass; bullet 5: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-04.log |
| S19.acp-settings | pass | eeb260640751 | bullet 2: pass; bullet 4: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-02.log |
| S19.apply-diff | pass | eeb260640751 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-02.log |
| S19.condenser-settings | pass | eeb260640751 | bullet 1: pass; bullet 17: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-01.log |
| S19.conversation-budget | pass | eeb260640751 | bullet 12: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-12.log |
| S19.conversation-settings | pass | eeb260640751 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-02.log |
| S19.credential-binding | pass | eeb260640751 | bullet 16: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-16.log |
| S19.mcp-config-secrets | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-01.log |
| S19.persisted-baselines | pass | eeb260640751 | bullet 6: pass; bullet 7: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-06.log |
| S19.profile-llm-routes | pass | eeb260640751 | bullet 11: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-11.log |
| S19.profile-migrations | pass | eeb260640751 | bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-08.log |
| S19.profile-model | pass | eeb260640751 | bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-08.log |
| S19.profile-refs | pass | eeb260640751 | bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-08.log |
| S19.profile-resolve | pass | eeb260640751 | bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-08.log |
| S19.profile-sandbox | pass | eeb260640751 | bullet 13: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-13.log |
| S19.profile-sandbox-grouping | pass | eeb260640751 | bullet 14: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-14.log |
| S19.profile-sandbox-permission-level | pass | eeb260640751 | bullet 15: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-15.log |
| S19.profile-seed | pass | eeb260640751 | bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-08.log |
| S19.profile-store | pass | eeb260640751 | bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-08.log |
| S19.profile-store-case-names | pass | eeb260640751 | bullet 9: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-09.log |
| S19.pypi-baseline-gate | pass | eeb260640751 | bullet 7: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-07.log |
| S19.retired-switches | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-01.log |
| S19.schema-export | pass | eeb260640751 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-02.log |
| S19.schema-migrations | pass | eeb260640751 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-02.log |
| S19.settings-create-agent | pass | eeb260640751 | bullet 1: pass; bullet 17: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-01.log |
| S19.settings-roundtrip | pass | eeb260640751 | bullet 1: pass; bullet 17: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-01.log |
| S19.settings-tools | pass | eeb260640751 | bullet 1: pass; bullet 17: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-01.log |
| S19.subscription-llm-settings | pass | eeb260640751 | bullet 2: pass; bullet 3: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-02.log |
| S19.tool-concurrency-persona | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-01.log |
| S19.validate-dispatch | pass | eeb260640751 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-02.log |
| S19.verification-settings | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S19/transcripts/S19-settings-01.log |
| S20.automation-context | pass | 4193e0421bc7 | bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-08.log |
| S20.automation-headers | pass | 4193e0421bc7 | bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-08.log |
| S20.automation-kwargs | pass | 4193e0421bc7 | bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-08.log |
| S20.conversation-args | pass | 4193e0421bc7 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-01.log |
| S20.delegate-trace | pass | 4193e0421bc7 | bullet 6: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-06.log |
| S20.enable-gate | pass | 4193e0421bc7 | bullet 1: pass; bullet 3: pass; bullet 7: pass; bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-01.log |
| S20.env-conversation-defaults | pass | 4193e0421bc7 | bullet 2: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-02.log |
| S20.external-entry | pass | 4193e0421bc7 | bullet 2: pass; bullet 7: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-02.log |
| S20.gateway-attribution | pass | 4193e0421bc7 | bullet 11: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-11.log |
| S20.get-env | pass | 4193e0421bc7 | bullet 8: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-08.log |
| S20.laminar-init | pass | 4193e0421bc7 | bullet 3: pass; bullet 17: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-03.log |
| S20.lazy-import | pass | 4193e0421bc7 | bullet 7: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-07.log |
| S20.llm-retry-log | pass | 4193e0421bc7 | bullet 10: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-10.log |
| S20.llm-span | pass | 4193e0421bc7 | bullet 4: pass; bullet 12: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-04.log |
| S20.llm-span-content | pass | 4193e0421bc7 | bullet 5: pass; bullet 12: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-05.log |
| S20.logger-config | pass | 4193e0421bc7 | bullet 9: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-09.log |
| S20.logger-quiet-thirdparty | pass | 4193e0421bc7 | bullet 9: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-09.log |
| S20.otel-backend | pass | 4193e0421bc7 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-01.log |
| S20.parallel-span-context | pass | 4193e0421bc7 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-01.log |
| S20.rolling-log-view | pass | 4193e0421bc7 | bullet 9: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-09.log |
| S20.root-span | pass | 4193e0421bc7 | bullet 1: pass; bullet 12: pass; bullet 17: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-01.log |
| S20.step-and-tool-spans | pass | 4193e0421bc7 | bullet 1: pass; bullet 12: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-01.log |
| S20.trajectory-capture | pass | 4193e0421bc7 | bullet 13: pass; bullet 16: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-13.log |
| S20.trajectory-journal-lost | pass | 4193e0421bc7 | bullet 15: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-15.log |
| S20.trajectory-model-calls | pass | 4193e0421bc7 | bullet 16: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-16.log |
| S20.trajectory-resume | pass | 4193e0421bc7 | bullet 13: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-13.log |
| S20.utility-operation-metadata | pass | 4193e0421bc7 | bullet 4: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/sdkE-S20/transcripts/S20-observability-04.log |
| S21.ask-agent | pass | eeb260640751 | bullet 2: pass; bullet 19: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-02.log |
| S21.auth-selection | pass | eeb260640751 | bullet 13: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-13.log |
| S21.cancel-pause | pass | eeb260640751 | bullet 11: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-11.log |
| S21.cleanup | pass | eeb260640751 | bullet 1: pass; bullet 12: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-01.log |
| S21.construct | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-01.log |
| S21.effort | pass | eeb260640751 | bullet 15: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-15.log |
| S21.effort-switch | pass | eeb260640751 | bullet 15: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-15.log |
| S21.file-secrets | pass | eeb260640751 | bullet 13: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-13.log |
| S21.handshake-live | pass | eeb260640751 | bullet 18: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-18.log |
| S21.init-state | pass | eeb260640751 | bullet 1: pass; bullet 6: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-01.log |
| S21.masking | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-01.log |
| S21.mcp-forwarding | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-01.log |
| S21.model-discovery | pass | eeb260640751 | bullet 14: pass; bullet 15: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-14.log |
| S21.model-selection | pass | eeb260640751 | bullet 1: pass; bullet 5: pass; bullet 13: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-01.log |
| S21.model-switch | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-01.log |
| S21.permissions-auto-approve | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-01.log |
| S21.provider-registry | pass | eeb260640751 | bullet 17: pass; bullet 18: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-17.log |
| S21.secrets-env | pass | eeb260640751 | bullet 1: pass; bullet 13: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-01.log |
| S21.session-resume | pass | eeb260640751 | bullet 5: pass; bullet 10: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-05.log |
| S21.settings | pass | eeb260640751 | bullet 14: pass; bullet 15: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-14.log |
| S21.step | pass | eeb260640751 | bullet 1: pass; bullet 19: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-01.log |
| S21.timeouts-retry | pass | eeb260640751 | bullet 6: pass; bullet 8: pass; bullet 9: pass; bullet 10: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-06.log |
| S21.tool-call-events | pass | eeb260640751 | bullet 1: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-01.log |
| S21.tracing | pass | eeb260640751 | bullet 16: pass | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-16.log |
| S21.usage-cost | pass | eeb260640751 | bullet 1: pass; bullet 3: pass; bullet 4: pass; bullet 19: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/d7c31668-f874-5253-9bd3-0fa07f4c2d1b/scratchpad/sdk/indep-S21/transcripts/S21-acp-agent-01.log |
