## Conflicting attempts

- S02.error-mapping: fail at 2026-12-14T08:42:25+00:00, pass at 2026-12-14T08:53:39+00:00
- S08.ambient-plugins: fail at 2026-12-14T08:59:25+00:00, pass at 2026-12-14T09:27:24+00:00
- S08.conversation-attach: fail at 2026-12-14T08:59:25+00:00, pass at 2026-12-14T09:27:24+00:00

## Checks

| Feature | Result | Revision | Note | Transcript |
|---|---|---|---|---|
| S01.context-overflow | fail | 512d977f2915 | bullet 22: pass; bullet 23: fail (block 1 exited 1); bullet 27: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-23.log |
| S01.malformed-tool-call | fail | 512d977f2915 | bullet 3: pass; bullet 4: fail (block 1 exited 1) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-04.log |
| S02.responses-reasoning | fail | 512d977f2915 | bullet 2: pass; bullet 4: fail (block 1 exited 1); bullet 30: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-04.log |
| S02.streaming | fail | 512d977f2915 | bullet 3: pass; bullet 4: fail (block 1 exited 1); bullet 27: pass; bullet 28: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-04.log |
| S03.model-router-before-first-run | fail | 512d977f2915 | bullet 10: fail (block 1 exited 1) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-10.log |
| S03.registry-stats-wiring | fail | 512d977f2915 | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 23: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-02.log |
| S04.goal-asked-branch | fail | 512d977f2915 | bullet 27: fail (block 1 exited 1) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-27.log |
| S06.soft-vs-hard | fail | e30ffd490ae6 | bullet 10: pass; bullet 12: fail (block 1 exited 1); bullet 24: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-12.log |
| S06.summarizing-size | fail | e30ffd490ae6 | bullet 5: pass; bullet 12: fail (block 1 exited 1); bullet 13: fail (block 1 exited 1); bullet 20: pass; bullet 21: pass; bullet 24: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-12.log |
| S06.summary-llm-router | fail | 77ced3ce9665 | bullet 6: fail (block 1 exited 1) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/final-S06-router/transcripts/S06-context-condensers-06.log |
| S07.disabled-skills | fail | 512d977f2915 | bullet 5: pass; bullet 6: fail (block 1 exited 1) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-06.log |
| S07.installed-lifecycle | fail | 512d977f2915 | bullet 7: pass; bullet 15: fail (block 1 exited 1) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-15.log |
| S08.secret-expansion | fail | e30ffd490ae6 | bullet 3: fail (block 1 exited 1) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-03.log |
| S09.observation | fail | e30ffd490ae6 | bullet 1: pass; bullet 14: pass; bullet 15: fail (block 1 exited 1); bullet 16: pass; bullet 17: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-15.log |
| S09.session-recovery | fail | e30ffd490ae6 | bullet 12: pass; bullet 13: fail (block 1 exited 1) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-13.log |
| S09.startup-failure-tolerated | fail | e30ffd490ae6 | bullet 3: pass; bullet 4: fail (block 1 exited 1) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-04.log |
| S10.command-exec | fail | 512d977f2915 | bullet 1: pass; bullet 5: fail (block 1 exited 1); bullet 6: pass; bullet 10: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S10/transcripts/S10-hooks-05.log |
| S10.user-prompt-block | fail | 512d977f2915 | bullet 3: pass; bullet 4: fail (block 1 exited 1) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S10/transcripts/S10-hooks-04.log |
| S10.user-prompt-context | fail | 512d977f2915 | bullet 1: pass; bullet 4: fail (block 1 exited 1); bullet 10: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S10/transcripts/S10-hooks-04.log |
| S11.task-persistence | fail | 512d977f2915 | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-02.log |
| S11.task-resume | fail | 512d977f2915 | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 13: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-02.log |
| S13.mask-output | fail | 512d977f2915 | bullet 3: pass; bullet 4: fail (block 1 exited 1); bullet 5: pass; bullet 11: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S13/transcripts/S13-security-confirmation-04.log |
| S13.secret-registry | fail | 512d977f2915 | bullet 3: pass; bullet 4: fail (block 1 exited 1) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S13/transcripts/S13-security-confirmation-04.log |
| S14.apply-patch | fail | e30ffd490ae6 | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 16: pass; bullet 20: pass; bullet 23: pass; bullet 24: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-02.log |
| S14.gemini-file-tools | fail | e30ffd490ae6 | bullet 20: pass; bullet 21: fail (block 1 exited 1); bullet 23: pass; bullet 24: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-21.log |
| S14.glob | fail | e30ffd490ae6 | bullet 1: pass; bullet 16: pass; bullet 17: pass; bullet 18: fail (block 1 exited 1) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-18.log |
| S14.terminal-exec | fail | e30ffd490ae6 | bullet 1: pass; bullet 3: pass; bullet 4: pass; bullet 9: fail (block 1 exited 1); bullet 11: pass; bullet 22: pass; bullet 24: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-09.log |
| S14.terminal-input-encoding | fail | e30ffd490ae6 | bullet 3: pass; bullet 4: pass; bullet 6: fail (block 1 exited 1); bullet 10: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-06.log |
| S14.terminal-timeout | fail | e30ffd490ae6 | bullet 3: pass; bullet 4: pass; bullet 8: fail (block 1 exited 1) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-08.log |
| S17.schema-constraints | fail | 512d977f2915 | bullet 4: fail (block 1 exited 1) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-04.log |
| S20.trajectory-export | fail | 77ced3ce9665 | bullet 13: pass; bullet 14: fail (block 1 exited 1) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-14.log |
| S21.npx-cache-warm | fail | 77ced3ce9665 | bullet 5: fail (block 1 exited 1) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-05.log |
| S21.session-resume | fail | 77ced3ce9665 | bullet 3: pass; bullet 8: fail (block 1 exited 1) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-08.log |
| S21.timeouts-retry | fail | 77ced3ce9665 | bullet 6: pass; bullet 7: pass; bullet 8: fail (block 1 exited 1) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-08.log |
| S05.token-event | blocked | 512d977f2915 | bullet 12: blocked (bullet is labeled blocked) |  |
| S14.terminal-windows | blocked | e30ffd490ae6 | bullet 14: blocked (bullet is labeled blocked) |  |
| S15.chromium-detection | blocked | 512d977f2915 | bullet 3: blocked (block 1 is blocked (exit 3: a missing prerequisite)) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S15/transcripts/S15-browser-03.log |
| S15.degrade-on-failure | blocked | 512d977f2915 | bullet 3: blocked (block 1 is blocked (exit 3: a missing prerequisite)) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S15/transcripts/S15-browser-03.log |
| S15.recording-storage | blocked | 512d977f2915 | bullet 7: blocked (bullet is labeled blocked); bullet 10: blocked (bullet is labeled blocked) |  |
| S18.agent-sandbox | blocked | 512d977f2915 | bullet 13: blocked (bullet is labeled blocked) |  |
| S18.api-remote-lifecycle | blocked | 512d977f2915 | bullet 11: blocked (bullet is labeled blocked) |  |
| S18.api-remote-start | blocked | 512d977f2915 | bullet 11: blocked (bullet is labeled blocked) |  |
| S18.apptainer | blocked | 512d977f2915 | bullet 13: blocked (bullet is labeled blocked) |  |
| S18.cloud-sandbox | blocked | 512d977f2915 | bullet 11: blocked (bullet is labeled blocked) |  |
| S18.docker-dev-build | blocked | 512d977f2915 | bullet 10: blocked (bullet is labeled blocked) |  |
| S18.docker-lifecycle | blocked | 512d977f2915 | bullet 10: blocked (bullet is labeled blocked) |  |
| S18.docker-start | blocked | 512d977f2915 | bullet 10: blocked (bullet is labeled blocked) |  |
| S21.live-turn | blocked | 77ced3ce9665 | bullet 17: blocked (bullet is labeled blocked) |  |
| S01.ask-agent | pass | 512d977f2915 | bullet 20: pass; bullet 24: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-20.log |
| S01.async-step | pass | 512d977f2915 | bullet 18: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-18.log |
| S01.content-policy | pass | 512d977f2915 | bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-03.log |
| S01.empty-reply-nudge | pass | 512d977f2915 | bullet 6: pass; bullet 7: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-06.log |
| S01.finish-truncates-batch | pass | 512d977f2915 | bullet 14: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-14.log |
| S01.image-input | pass | 512d977f2915 | bullet 19: pass; bullet 28: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-19.log |
| S01.image-non-vision | pass | 512d977f2915 | bullet 19: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-19.log |
| S01.iterative-refinement | pass | 512d977f2915 | bullet 26: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-26.log |
| S01.max-budget | pass | 512d977f2915 | bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-09.log |
| S01.max-iterations | pass | 512d977f2915 | bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-08.log |
| S01.message-continues-turn | pass | 512d977f2915 | bullet 5: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-05.log |
| S01.message-while-running | pass | 512d977f2915 | bullet 17: pass; bullet 18: pass; bullet 25: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-17.log |
| S01.parallel-resource-locks | pass | 512d977f2915 | bullet 15: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-15.log |
| S01.parallel-tools | pass | 512d977f2915 | bullet 14: pass; bullet 25: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-14.log |
| S01.response-dispatch | pass | 512d977f2915 | bullet 1: pass; bullet 2: pass; bullet 5: pass; bullet 24: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-01.log |
| S01.run-to-finish | pass | 512d977f2915 | bullet 1: pass; bullet 24: pass; bullet 27: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-01.log |
| S01.structured-output | pass | 512d977f2915 | bullet 21: pass; bullet 25: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-21.log |
| S01.stuck-detect | pass | 512d977f2915 | bullet 10: pass; bullet 25: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-10.log |
| S01.stuck-nudge | pass | 512d977f2915 | bullet 13: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-13.log |
| S01.stuck-recover | pass | 512d977f2915 | bullet 10: pass; bullet 11: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-10.log |
| S01.stuck-thresholds | pass | 512d977f2915 | bullet 12: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-12.log |
| S01.tool-exception | pass | 512d977f2915 | bullet 16: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-16.log |
| S01.unknown-tool | pass | 512d977f2915 | bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S01/transcripts/S01-agent-loop-03.log |
| S02.anthropic-thinking | pass | 512d977f2915 | bullet 7: pass; bullet 30: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-07.log |
| S02.api-mode | pass | 512d977f2915 | bullet 1: pass; bullet 2: pass; bullet 27: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-01.log |
| S02.combined-metrics-model | pass | 512d977f2915 | bullet 26: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-26.log |
| S02.completion | pass | 512d977f2915 | bullet 1: pass; bullet 27: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-01.log |
| S02.context-window-guard | pass | 512d977f2915 | bullet 18: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-18.log |
| S02.conversation-stats | pass | 512d977f2915 | bullet 25: pass; bullet 28: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-25.log |
| S02.error-mapping | pass | 512d977f2915 | bullet 10: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S05/transcripts/S05-events-10.log |
| S02.image-adapter-loss | pass | 512d977f2915 | bullet 22: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-22.log |
| S02.image-inline | pass | 512d977f2915 | bullet 20: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-20.log |
| S02.image-request-guard | pass | 512d977f2915 | bullet 21: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-21.log |
| S02.log-completions | pass | 512d977f2915 | bullet 1: pass; bullet 23: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-01.log |
| S02.message-formatting | pass | 512d977f2915 | bullet 19: pass; bullet 28: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-19.log |
| S02.metrics | pass | 512d977f2915 | bullet 1: pass; bullet 5: pass; bullet 25: pass; bullet 27: pass; bullet 28: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-01.log |
| S02.model-features | pass | 512d977f2915 | bullet 9: pass; bullet 10: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-09.log |
| S02.native-tool-calling | pass | 512d977f2915 | bullet 1: pass; bullet 11: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-01.log |
| S02.no-response-retry | pass | 512d977f2915 | bullet 13: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-13.log |
| S02.pricing-override | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-01.log |
| S02.prompt-caching | pass | 512d977f2915 | bullet 7: pass; bullet 16: pass; bullet 17: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-07.log |
| S02.prompted-tool-calling | pass | 512d977f2915 | bullet 11: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-11.log |
| S02.reasoning-content | pass | 512d977f2915 | bullet 1: pass; bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-01.log |
| S02.reasoning-options | pass | 512d977f2915 | bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-09.log |
| S02.retries | pass | 512d977f2915 | bullet 12: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-12.log |
| S02.serialization | pass | 512d977f2915 | bullet 24: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-24.log |
| S02.stream-no-callback | pass | 512d977f2915 | bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-03.log |
| S02.thinking-text-reply | pass | 512d977f2915 | bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-08.log |
| S02.timeouts | pass | 512d977f2915 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-06.log |
| S02.token-count | pass | 512d977f2915 | bullet 18: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S02/transcripts/S02-llm-core-18.log |
| S03.agent-llm-discovery | pass | 512d977f2915 | bullet 4: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-04.log |
| S03.fallback-metrics | pass | 512d977f2915 | bullet 11: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-11.log |
| S03.fallback-profile-resolution | pass | 512d977f2915 | bullet 11: pass; bullet 12: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-11.log |
| S03.fallback-skip | pass | 512d977f2915 | bullet 11: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-11.log |
| S03.fallback-transient | pass | 512d977f2915 | bullet 11: pass; bullet 24: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-11.log |
| S03.meta-profile-store | pass | 512d977f2915 | bullet 21: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-21.log |
| S03.model-router-add-route | pass | 512d977f2915 | bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-08.log |
| S03.model-router-selection | pass | 512d977f2915 | bullet 7: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-07.log |
| S03.model-router-switch-replaces | pass | 512d977f2915 | bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-09.log |
| S03.multimodal-router-images | pass | 512d977f2915 | bullet 5: pass; bullet 25: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-05.log |
| S03.multimodal-router-text | pass | 512d977f2915 | bullet 5: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-05.log |
| S03.profile-concurrency-limits | pass | 512d977f2915 | bullet 13: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-13.log |
| S03.profile-migration | pass | 512d977f2915 | bullet 13: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-13.log |
| S03.profile-save-load | pass | 512d977f2915 | bullet 13: pass; bullet 24: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-13.log |
| S03.profile-secrets | pass | 512d977f2915 | bullet 12: pass; bullet 13: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-12.log |
| S03.provider-connections | pass | 512d977f2915 | bullet 14: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-14.log |
| S03.random-router | pass | 512d977f2915 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-06.log |
| S03.registry-crud | pass | 512d977f2915 | bullet 1: pass; bullet 24: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-01.log |
| S03.registry-independent-metrics | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-01.log |
| S03.route-task-to-model | pass | 512d977f2915 | bullet 19: pass; bullet 20: pass; bullet 25: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-19.log |
| S03.router-validation | pass | 512d977f2915 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-06.log |
| S03.session-per-conversation | pass | 512d977f2915 | bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-03.log |
| S03.subscription-login | pass | 512d977f2915 | bullet 22: pass; bullet 26: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-22.log |
| S03.subscription-requests | pass | 512d977f2915 | bullet 22: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-22.log |
| S03.switch-keeps-usage | pass | 512d977f2915 | bullet 17: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-17.log |
| S03.switch-llm-object | pass | 512d977f2915 | bullet 16: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-16.log |
| S03.switch-llm-tool | pass | 512d977f2915 | bullet 18: pass; bullet 25: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-18.log |
| S03.switch-profile | pass | 512d977f2915 | bullet 15: pass; bullet 23: pass; bullet 25: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S03/transcripts/S03-llm-routing-profiles-15.log |
| S04.arun-interrupt | pass | 512d977f2915 | bullet 16: pass; bullet 37: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-16.log |
| S04.arun-pause-persisted | pass | 512d977f2915 | bullet 17: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-17.log |
| S04.ask-agent-usage-saved | pass | 512d977f2915 | bullet 5: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-05.log |
| S04.async-callback | pass | 512d977f2915 | bullet 15: pass; bullet 36: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-15.log |
| S04.callbacks | pass | 512d977f2915 | bullet 2: pass; bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-02.log |
| S04.cancel-token | pass | 512d977f2915 | bullet 18: pass; bullet 37: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-18.log |
| S04.cipher-any-key | pass | 512d977f2915 | bullet 23: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-23.log |
| S04.close | pass | 512d977f2915 | bullet 11: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-11.log |
| S04.conversation-id | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-01.log |
| S04.conversation-sender | pass | 512d977f2915 | bullet 31: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-31.log |
| S04.custom-file-store | pass | 512d977f2915 | bullet 7: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-07.log |
| S04.factory | pass | 512d977f2915 | bullet 1: pass; bullet 35: pass; bullet 39: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-01.log |
| S04.final-response | pass | 512d977f2915 | bullet 29: pass; bullet 35: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-29.log |
| S04.fork | pass | 512d977f2915 | bullet 21: pass; bullet 37: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-21.log |
| S04.fork-branch | pass | 512d977f2915 | bullet 24: pass; bullet 37: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-24.log |
| S04.fork-keeps-secrets | pass | 512d977f2915 | bullet 22: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-22.log |
| S04.goal-asked | pass | 512d977f2915 | bullet 26: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-26.log |
| S04.goal-loop | pass | 512d977f2915 | bullet 25: pass; bullet 37: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-25.log |
| S04.interactive-terminal | pass | 512d977f2915 | bullet 28: pass; bullet 38: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-28.log |
| S04.pause | pass | 512d977f2915 | bullet 12: pass; bullet 13: pass; bullet 36: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-12.log |
| S04.pause-during-startup | pass | 512d977f2915 | bullet 14: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-14.log |
| S04.persist-events | pass | 512d977f2915 | bullet 2: pass; bullet 3: pass; bullet 36: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-02.log |
| S04.resolution-judge | pass | 512d977f2915 | bullet 34: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-34.log |
| S04.resolution-verdict | pass | 512d977f2915 | bullet 33: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-33.log |
| S04.resume | pass | 512d977f2915 | bullet 2: pass; bullet 4: pass; bullet 35: pass; bullet 36: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-02.log |
| S04.resume-agent-compat | pass | 512d977f2915 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-06.log |
| S04.run-error | pass | 512d977f2915 | bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-09.log |
| S04.run-full-disk | pass | 512d977f2915 | bullet 10: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-10.log |
| S04.secrets-constructor | pass | 512d977f2915 | bullet 19: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-19.log |
| S04.secrets-masking | pass | 512d977f2915 | bullet 19: pass; bullet 36: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-19.log |
| S04.secrets-update | pass | 512d977f2915 | bullet 19: pass; bullet 36: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-19.log |
| S04.stats | pass | 512d977f2915 | bullet 30: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-30.log |
| S04.title-and-tags | pass | 512d977f2915 | bullet 29: pass; bullet 37: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-29.log |
| S04.turn-pickup | pass | 512d977f2915 | bullet 32: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-32.log |
| S04.visualizer-custom | pass | 512d977f2915 | bullet 20: pass; bullet 37: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-20.log |
| S04.visualizer-default | pass | 512d977f2915 | bullet 20: pass; bullet 36: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-20.log |
| S05.completion-log-event | pass | 512d977f2915 | bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S05/transcripts/S05-events-03.log |
| S05.error-classification | pass | 512d977f2915 | bullet 3: pass; bullet 4: pass; bullet 5: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S05/transcripts/S05-events-03.log |
| S05.event-base | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S05/transcripts/S05-events-01.log |
| S05.event-cache | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S05/transcripts/S05-events-01.log |
| S05.event-log-append | pass | 512d977f2915 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S05/transcripts/S05-events-06.log |
| S05.event-log-files | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S05/transcripts/S05-events-01.log |
| S05.event-log-recovery | pass | 512d977f2915 | bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S04/transcripts/S04-local-conversation-03.log |
| S05.event-tree | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S05/transcripts/S05-events-01.log |
| S05.events-to-messages | pass | 512d977f2915 | bullet 1: pass; bullet 2: pass; bullet 8: pass; bullet 10: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S05/transcripts/S05-events-01.log |
| S05.json-roundtrip | pass | 512d977f2915 | bullet 1: pass; bullet 8: pass; bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S05/transcripts/S05-events-01.log |
| S05.openai-format | pass | 512d977f2915 | bullet 1: pass; bullet 8: pass; bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S05/transcripts/S05-events-01.log |
| S05.resume-transcript | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S05/transcripts/S05-events-01.log |
| S05.streaming-delta | pass | 512d977f2915 | bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S05/transcripts/S05-events-03.log |
| S05.system-prompt-blocks | pass | 512d977f2915 | bullet 11: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S05/transcripts/S05-events-11.log |
| S05.to-llm-message | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S05/transcripts/S05-events-01.log |
| S05.unmatched-actions | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S05/transcripts/S05-events-01.log |
| S05.visualize | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S05/transcripts/S05-events-01.log |
| S06.condense-pending-action | pass | e30ffd490ae6 | bullet 16: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-16.log |
| S06.condenser-resume | pass | e30ffd490ae6 | bullet 18: pass; bullet 21: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-18.log |
| S06.context-datetime | pass | e30ffd490ae6 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-01.log |
| S06.context-overflow-request | pass | e30ffd490ae6 | bullet 17: pass; bullet 24: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-17.log |
| S06.context-secrets | pass | e30ffd490ae6 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-01.log |
| S06.context-skills | pass | e30ffd490ae6 | bullet 1: pass; bullet 23: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-01.log |
| S06.context-suffixes | pass | e30ffd490ae6 | bullet 1: pass; bullet 23: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-01.log |
| S06.hard-reset | pass | e30ffd490ae6 | bullet 14: pass; bullet 24: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-14.log |
| S06.manual-condense | pass | e30ffd490ae6 | bullet 15: pass; bullet 20: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-15.log |
| S06.memory-load | pass | e30ffd490ae6 | bullet 4: pass; bullet 22: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-04.log |
| S06.memory-write-path | pass | e30ffd490ae6 | bullet 4: pass; bullet 22: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-04.log |
| S06.noop-condenser | pass | e30ffd490ae6 | bullet 8: pass; bullet 19: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-08.log |
| S06.observation-dispositions | pass | e30ffd490ae6 | bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-09.log |
| S06.persona-soul | pass | e30ffd490ae6 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-02.log |
| S06.pipeline-condenser | pass | e30ffd490ae6 | bullet 19: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-19.log |
| S06.project-prompt-edits | pass | e30ffd490ae6 | bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-03.log |
| S06.summarizing-reasons | pass | e30ffd490ae6 | bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-08.log |
| S06.summarizing-tokens | pass | e30ffd490ae6 | bullet 7: pass; bullet 11: pass; bullet 24: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-07.log |
| S06.summary-llm-streaming | pass | e30ffd490ae6 | bullet 5: pass; bullet 21: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-05.log |
| S06.summary-only-reset | pass | e30ffd490ae6 | bullet 11: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-11.log |
| S06.system-prompt-custom | pass | e30ffd490ae6 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-02.log |
| S06.system-prompt-model-specific | pass | e30ffd490ae6 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-02.log |
| S06.system-prompt-registry | pass | e30ffd490ae6 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-02.log |
| S06.view | pass | e30ffd490ae6 | bullet 5: pass; bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-05.log |
| S06.view-atomicity | pass | e30ffd490ae6 | bullet 5: pass; bullet 20: pass; bullet 25: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S06/transcripts/S06-context-condensers-05.log |
| S07.agentskills-load | pass | 512d977f2915 | bullet 2: pass; bullet 14: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-02.log |
| S07.agentskills-trigger | pass | 512d977f2915 | bullet 2: pass; bullet 14: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-02.log |
| S07.available-skills-prompt | pass | 512d977f2915 | bullet 2: pass; bullet 3: pass; bullet 12: pass; bullet 17: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-02.log |
| S07.disable-model-invocation | pass | 512d977f2915 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-02.log |
| S07.inline-commands | pass | 512d977f2915 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-02.log |
| S07.invoke-skill-autoattach | pass | 512d977f2915 | bullet 2: pass; bullet 12: pass; bullet 14: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-02.log |
| S07.invoke-skill-run | pass | 512d977f2915 | bullet 2: pass; bullet 12: pass; bullet 17: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-02.log |
| S07.keyword-trigger | pass | 512d977f2915 | bullet 1: pass; bullet 13: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-01.log |
| S07.load-project-flag | pass | 512d977f2915 | bullet 5: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-05.log |
| S07.marketplace-install | pass | 512d977f2915 | bullet 7: pass; bullet 8: pass; bullet 16: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-07.log |
| S07.merge-precedence | pass | 512d977f2915 | bullet 5: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-05.log |
| S07.message-suffixes | pass | 512d977f2915 | bullet 1: pass; bullet 13: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-01.log |
| S07.path-rules | pass | 512d977f2915 | bullet 4: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-04.log |
| S07.project-skills | pass | 512d977f2915 | bullet 5: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-05.log |
| S07.public-skills | pass | 512d977f2915 | bullet 9: pass; bullet 10: pass; bullet 13: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-09.log |
| S07.public-skills-switch | pass | 512d977f2915 | bullet 11: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-11.log |
| S07.repo-skill-always-on | pass | 512d977f2915 | bullet 1: pass; bullet 13: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-01.log |
| S07.resources | pass | 512d977f2915 | bullet 2: pass; bullet 14: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-02.log |
| S07.serialization | pass | 512d977f2915 | bullet 1: pass; bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-01.log |
| S07.skill-mcp-json | pass | 512d977f2915 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-02.log |
| S07.task-trigger | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-01.log |
| S07.trigger-once | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-01.log |
| S07.user-skills | pass | 512d977f2915 | bullet 5: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S07/transcripts/S07-skills-05.log |
| S08.agent-plugins-layout | pass | e30ffd490ae6 | bullet 1: pass; bullet 21: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.agent-plugins-mcp | pass | e30ffd490ae6 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.ambient-plugins | pass | e30ffd490ae6 | bullet 2: pass; bullet 7: pass; bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-02.log |
| S08.claude-code-layout | pass | e30ffd490ae6 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.commands-as-skills | pass | e30ffd490ae6 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.conversation-attach | pass | e30ffd490ae6 | bullet 2: pass; bullet 4: pass; bullet 20: pass; bullet 21: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-02.log |
| S08.fetch-cache | pass | e30ffd490ae6 | bullet 4: pass; bullet 5: pass; bullet 6: pass; bullet 20: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-04.log |
| S08.installation-manager | pass | e30ffd490ae6 | bullet 10: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-10.log |
| S08.installed-plugins | pass | e30ffd490ae6 | bullet 7: pass; bullet 9: pass; bullet 20: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-07.log |
| S08.load-plugin-runtime | pass | e30ffd490ae6 | bullet 14: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-14.log |
| S08.marketplace-auto-load | pass | e30ffd490ae6 | bullet 13: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-13.log |
| S08.marketplace-catalog | pass | e30ffd490ae6 | bullet 15: pass; bullet 16: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-15.log |
| S08.marketplace-catalog-kinds | pass | e30ffd490ae6 | bullet 15: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-15.log |
| S08.marketplace-import-path | pass | e30ffd490ae6 | bullet 19: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-19.log |
| S08.marketplace-manifest | pass | e30ffd490ae6 | bullet 11: pass; bullet 22: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-11.log |
| S08.marketplace-registry | pass | e30ffd490ae6 | bullet 12: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-12.log |
| S08.merge-semantics | pass | e30ffd490ae6 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.path-containment | pass | e30ffd490ae6 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.plugin-agents | pass | e30ffd490ae6 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-02.log |
| S08.resolved-refs | pass | e30ffd490ae6 | bullet 2: pass; bullet 20: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-02.log |
| S08.source-parsing | pass | e30ffd490ae6 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.strict-fetch | pass | e30ffd490ae6 | bullet 17: pass; bullet 18: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-17.log |
| S09.argument-validation | pass | e30ffd490ae6 | bullet 1: pass; bullet 14: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-01.log |
| S09.config-model | pass | e30ffd490ae6 | bullet 14: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-14.log |
| S09.config-secrets | pass | e30ffd490ae6 | bullet 1: pass; bullet 14: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-01.log |
| S09.config-var-expansion | pass | e30ffd490ae6 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-01.log |
| S09.enabled-flag | pass | e30ffd490ae6 | bullet 5: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-05.log |
| S09.filter-tools-regex | pass | e30ffd490ae6 | bullet 2: pass; bullet 17: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-02.log |
| S09.http-sse-server | pass | e30ffd490ae6 | bullet 7: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-07.log |
| S09.listing-timeout | pass | e30ffd490ae6 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-06.log |
| S09.oauth | pass | e30ffd490ae6 | bullet 10: pass; bullet 11: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-10.log |
| S09.protocol-negotiation | pass | e30ffd490ae6 | bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-08.log |
| S09.runtime-add-resume | pass | e30ffd490ae6 | bullet 20: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-20.log |
| S09.runtime-add-retry-failed | pass | 77ced3ce9665 | bullet 19: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/final-S09-retry/transcripts/S09-mcp-19.log |
| S09.runtime-add-servers | pass | e30ffd490ae6 | bullet 18: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-18.log |
| S09.schema-conversion | pass | e30ffd490ae6 | bullet 1: pass; bullet 14: pass; bullet 16: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-01.log |
| S09.secret-refs-in-calls | pass | e30ffd490ae6 | bullet 1: pass; bullet 16: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-01.log |
| S09.session-reuse | pass | e30ffd490ae6 | bullet 1: pass; bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-01.log |
| S09.startup-budget | pass | e30ffd490ae6 | bullet 21: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-21.log |
| S09.static-auth | pass | e30ffd490ae6 | bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-09.log |
| S09.stdio-server | pass | e30ffd490ae6 | bullet 1: pass; bullet 7: pass; bullet 16: pass; bullet 17: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-01.log |
| S09.tool-serialization | pass | e30ffd490ae6 | bullet 14: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-14.log |
| S09.tools-list-changed | pass | e30ffd490ae6 | bullet 1: pass; bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S09/transcripts/S09-mcp-01.log |
| S10.agent-hook | pass | 512d977f2915 | bullet 7: pass; bullet 11: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S10/transcripts/S10-hooks-07.log |
| S10.async-hooks | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S10/transcripts/S10-hooks-01.log |
| S10.blocked-state-persistence | pass | 512d977f2915 | bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S10/transcripts/S10-hooks-03.log |
| S10.config-discovery | pass | 512d977f2915 | bullet 1: pass; bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S10/transcripts/S10-hooks-01.log |
| S10.config-format | pass | 512d977f2915 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S10/transcripts/S10-hooks-06.log |
| S10.definition-validation | pass | 512d977f2915 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S10/transcripts/S10-hooks-06.log |
| S10.execution-events | pass | 512d977f2915 | bullet 1: pass; bullet 11: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S10/transcripts/S10-hooks-01.log |
| S10.exit-codes | pass | 512d977f2915 | bullet 1: pass; bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S10/transcripts/S10-hooks-01.log |
| S10.llm-follows-switch | pass | 512d977f2915 | bullet 7: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S10/transcripts/S10-hooks-07.log |
| S10.matcher | pass | 512d977f2915 | bullet 1: pass; bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S10/transcripts/S10-hooks-01.log |
| S10.plugin-hooks-merge | pass | 512d977f2915 | bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S10/transcripts/S10-hooks-08.log |
| S10.plugin-hooks-reload-once | pass | 512d977f2915 | bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S10/transcripts/S10-hooks-09.log |
| S10.post-tool-use | pass | 512d977f2915 | bullet 1: pass; bullet 10: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S10/transcripts/S10-hooks-01.log |
| S10.pre-tool-use-block | pass | 512d977f2915 | bullet 1: pass; bullet 10: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S10/transcripts/S10-hooks-01.log |
| S10.prompt-hook | pass | 512d977f2915 | bullet 7: pass; bullet 12: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S10/transcripts/S10-hooks-07.log |
| S10.session-end-on-close | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S10/transcripts/S10-hooks-01.log |
| S10.session-start | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S10/transcripts/S10-hooks-01.log |
| S10.stop-hook | pass | 512d977f2915 | bullet 1: pass; bullet 2: pass; bullet 10: pass; bullet 11: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b1-S10/transcripts/S10-hooks-01.log |
| S11.builtin-agents | pass | 512d977f2915 | bullet 7: pass; bullet 9: pass; bullet 14: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-07.log |
| S11.conversation-autoregister | pass | 512d977f2915 | bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-09.log |
| S11.definition-factory | pass | 512d977f2915 | bullet 6: pass; bullet 15: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-06.log |
| S11.definition-model | pass | 512d977f2915 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-06.log |
| S11.delegation-visualizer | pass | 512d977f2915 | bullet 13: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-13.log |
| S11.factory-info | pass | 512d977f2915 | bullet 7: pass; bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-07.log |
| S11.file-discovery | pass | 512d977f2915 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-06.log |
| S11.file-precedence | pass | 512d977f2915 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-06.log |
| S11.markdown-schema | pass | 512d977f2915 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-06.log |
| S11.plugin-agents | pass | 512d977f2915 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-06.log |
| S11.register-if-absent | pass | 512d977f2915 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-06.log |
| S11.register-programmatic | pass | 512d977f2915 | bullet 1: pass; bullet 6: pass; bullet 14: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-01.log |
| S11.sub-agent-scope | pass | 512d977f2915 | bullet 12: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-12.log |
| S11.task-confirmation | pass | 512d977f2915 | bullet 10: pass; bullet 11: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-10.log |
| S11.task-errors | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-hooks | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-limits | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-metrics | pass | 512d977f2915 | bullet 1: pass; bullet 14: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-observability | pass | 512d977f2915 | bullet 3: pass; bullet 5: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-03.log |
| S11.task-run | pass | 512d977f2915 | bullet 1: pass; bullet 13: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-secrets | pass | 512d977f2915 | bullet 4: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S11/transcripts/S11-subagents-delegation-04.log |
| S12.api-evaluate | pass | 512d977f2915 | bullet 3: pass; bullet 5: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S12/transcripts/S12-critic-03.log |
| S12.api-followup-prompt | pass | 512d977f2915 | bullet 1: pass; bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S12/transcripts/S12-critic-01.log |
| S12.api-key-handling | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S12/transcripts/S12-critic-01.log |
| S12.chat-template | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S12/transcripts/S12-critic-01.log |
| S12.critic-display | pass | 512d977f2915 | bullet 1: pass; bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S12/transcripts/S12-critic-01.log |
| S12.critic-result | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S12/transcripts/S12-critic-01.log |
| S12.custom-refine-policy | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S12/transcripts/S12-critic-01.log |
| S12.end-to-end-refinement | pass | 512d977f2915 | bullet 3: pass; bullet 4: pass; bullet 5: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S12/transcripts/S12-critic-03.log |
| S12.eval-mode | pass | 512d977f2915 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S12/transcripts/S12-critic-02.log |
| S12.refinement-config | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S12/transcripts/S12-critic-01.log |
| S12.refinement-decision | pass | 512d977f2915 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S12/transcripts/S12-critic-02.log |
| S12.refinement-followup | pass | 512d977f2915 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S12/transcripts/S12-critic-02.log |
| S12.result-on-events | pass | 512d977f2915 | bullet 2: pass; bullet 4: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S12/transcripts/S12-critic-02.log |
| S12.rule-critics | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S12/transcripts/S12-critic-01.log |
| S12.settings-critic | pass | 512d977f2915 | bullet 1: pass; bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S12/transcripts/S12-critic-01.log |
| S13.analysis-event | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S13/transcripts/S13-security-confirmation-01.log |
| S13.confirm-approve-reject | pass | 512d977f2915 | bullet 1: pass; bullet 8: pass; bullet 12: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S13/transcripts/S13-security-confirmation-01.log |
| S13.confirm-wait | pass | 512d977f2915 | bullet 1: pass; bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S13/transcripts/S13-security-confirmation-01.log |
| S13.ensemble | pass | 512d977f2915 | bullet 2: pass; bullet 10: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S13/transcripts/S13-security-confirmation-02.log |
| S13.grayswan | pass | 512d977f2915 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S13/transcripts/S13-security-confirmation-02.log |
| S13.llm-analyzer | pass | 512d977f2915 | bullet 1: pass; bullet 8: pass; bullet 12: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S13/transcripts/S13-security-confirmation-01.log |
| S13.mask-async | pass | 512d977f2915 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S13/transcripts/S13-security-confirmation-06.log |
| S13.mask-models | pass | 512d977f2915 | bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S13/transcripts/S13-security-confirmation-03.log |
| S13.mask-thinking | pass | 512d977f2915 | bullet 7: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S13/transcripts/S13-security-confirmation-07.log |
| S13.mask-tool-output | pass | 512d977f2915 | bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S13/transcripts/S13-security-confirmation-03.log |
| S13.pattern-analyzer | pass | 512d977f2915 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S13/transcripts/S13-security-confirmation-02.log |
| S13.policies | pass | 512d977f2915 | bullet 2: pass; bullet 10: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S13/transcripts/S13-security-confirmation-02.log |
| S13.policy-rails | pass | 512d977f2915 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S13/transcripts/S13-security-confirmation-02.log |
| S13.risk-extraction | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S13/transcripts/S13-security-confirmation-01.log |
| S13.risk-levels | pass | 512d977f2915 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S13/transcripts/S13-security-confirmation-02.log |
| S13.secret-injection | pass | 512d977f2915 | bullet 3: pass; bullet 11: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S13/transcripts/S13-security-confirmation-03.log |
| S13.secret-sources | pass | 512d977f2915 | bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S13/transcripts/S13-security-confirmation-03.log |
| S13.security-policy-prompt | pass | 512d977f2915 | bullet 1: pass; bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S13/transcripts/S13-security-confirmation-01.log |
| S13.settings-security | pass | 512d977f2915 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S13/transcripts/S13-security-confirmation-02.log |
| S13.toolshield | pass | 512d977f2915 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S13/transcripts/S13-security-confirmation-02.log |
| S14.file-editor-edit | pass | e30ffd490ae6 | bullet 15: pass; bullet 22: pass; bullet 24: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-15.log |
| S14.file-editor-validation | pass | e30ffd490ae6 | bullet 15: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-15.log |
| S14.file-editor-view | pass | e30ffd490ae6 | bullet 15: pass; bullet 24: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-15.log |
| S14.grep | pass | e30ffd490ae6 | bullet 1: pass; bullet 16: pass; bullet 19: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-01.log |
| S14.preset-default | pass | e30ffd490ae6 | bullet 20: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-20.log |
| S14.preset-gpt5-gemini | pass | e30ffd490ae6 | bullet 20: pass; bullet 23: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-20.log |
| S14.shared-working-dir | pass | e30ffd490ae6 | bullet 1: pass; bullet 22: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-01.log |
| S14.terminal-backend-select | pass | e30ffd490ae6 | bullet 3: pass; bullet 4: pass; bullet 7: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-03.log |
| S14.terminal-cleanup | pass | e30ffd490ae6 | bullet 3: pass; bullet 4: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-03.log |
| S14.terminal-env | pass | e30ffd490ae6 | bullet 3: pass; bullet 4: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-03.log |
| S14.terminal-interactive | pass | e30ffd490ae6 | bullet 3: pass; bullet 5: pass; bullet 24: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-03.log |
| S14.terminal-metadata | pass | e30ffd490ae6 | bullet 3: pass; bullet 4: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-03.log |
| S14.terminal-observation-wait-cap | pass | e30ffd490ae6 | bullet 12: pass; bullet 13: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-12.log |
| S14.terminal-output-truncation | pass | e30ffd490ae6 | bullet 3: pass; bullet 4: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-03.log |
| S14.terminal-pane-pool | pass | e30ffd490ae6 | bullet 4: pass; bullet 5: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-04.log |
| S14.terminal-reset | pass | e30ffd490ae6 | bullet 3: pass; bullet 4: pass; bullet 7: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-03.log |
| S14.terminal-secret-masking | pass | e30ffd490ae6 | bullet 3: pass; bullet 4: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-03.log |
| S14.terminal-shell-exit | pass | e30ffd490ae6 | bullet 12: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-12.log |
| S14.tool-output-masking | pass | e30ffd490ae6 | bullet 15: pass; bullet 16: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S14/transcripts/S14-core-tools-15.log |
| S15.action-routing | pass | 512d977f2915 | bullet 1: pass; bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S15/transcripts/S15-browser-01.log |
| S15.cleanup | pass | 512d977f2915 | bullet 1: pass; bullet 4: pass; bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S15/transcripts/S15-browser-01.log |
| S15.executor-config | pass | 512d977f2915 | bullet 5: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S15/transcripts/S15-browser-05.log |
| S15.interact | pass | 512d977f2915 | bullet 1: pass; bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S15/transcripts/S15-browser-01.log |
| S15.navigate-and-read | pass | 512d977f2915 | bullet 1: pass; bullet 9: pass; bullet 10: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S15/transcripts/S15-browser-01.log |
| S15.observation | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S15/transcripts/S15-browser-01.log |
| S15.preset-browser | pass | 512d977f2915 | bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S15/transcripts/S15-browser-08.log |
| S15.prompt-guidance | pass | 512d977f2915 | bullet 1: pass; bullet 3: blocked (block 1 is blocked (exit 3: a missing prerequisite)) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S15/transcripts/S15-browser-01.log |
| S15.recording-start-stop | pass | 512d977f2915 | bullet 1: pass; bullet 7: blocked (bullet is labeled blocked); bullet 10: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S15/transcripts/S15-browser-01.log |
| S15.session-recovery | pass | 512d977f2915 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S15/transcripts/S15-browser-06.log |
| S15.shared-executor | pass | 512d977f2915 | bullet 4: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S15/transcripts/S15-browser-04.log |
| S15.storage | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S15/transcripts/S15-browser-01.log |
| S15.tabs | pass | 512d977f2915 | bullet 1: pass; bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S15/transcripts/S15-browser-01.log |
| S15.toolset-create | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S15/transcripts/S15-browser-01.log |
| S16.ask-user-answer | pass | e30ffd490ae6 | bullet 16: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-16.log |
| S16.ask-user-chat-reply | pass | e30ffd490ae6 | bullet 16: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-16.log |
| S16.ask-user-holds-completion | pass | e30ffd490ae6 | bullet 16: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-16.log |
| S16.ask-user-tool | pass | e30ffd490ae6 | bullet 16: pass; bullet 17: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-16.log |
| S16.conversation-mention-link | pass | e30ffd490ae6 | bullet 15: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-15.log |
| S16.conversation-mention-tools | pass | e30ffd490ae6 | bullet 15: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-15.log |
| S16.message-edit-event | pass | e30ffd490ae6 | bullet 13: pass; bullet 14: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-13.log |
| S16.message-edit-llm-view | pass | e30ffd490ae6 | bullet 13: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-13.log |
| S16.message-edit-tool | pass | e30ffd490ae6 | bullet 13: pass; bullet 14: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-13.log |
| S16.oracle-consult | pass | e30ffd490ae6 | bullet 4: pass; bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-04.log |
| S16.oracle-errors | pass | e30ffd490ae6 | bullet 4: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-04.log |
| S16.oracle-tool | pass | e30ffd490ae6 | bullet 4: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-04.log |
| S16.plan-edit-restriction | pass | e30ffd490ae6 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-02.log |
| S16.plan-file-headers | pass | e30ffd490ae6 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-02.log |
| S16.plan-file-location | pass | e30ffd490ae6 | bullet 2: pass; bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-02.log |
| S16.plan-then-execute | pass | e30ffd490ae6 | bullet 2: pass; bullet 7: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-02.log |
| S16.planning-agent | pass | e30ffd490ae6 | bullet 2: pass; bullet 7: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-02.log |
| S16.planning-tools | pass | e30ffd490ae6 | bullet 2: pass; bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-02.log |
| S16.reactions | pass | e30ffd490ae6 | bullet 11: pass; bullet 12: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-11.log |
| S16.task-tracker-persistence | pass | e30ffd490ae6 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-01.log |
| S16.task-tracker-plan-view | pass | e30ffd490ae6 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-01.log |
| S16.tom-consult | pass | e30ffd490ae6 | bullet 5: pass; bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-05.log |
| S16.tom-sleeptime | pass | e30ffd490ae6 | bullet 5: pass; bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-05.log |
| S16.tom-storage-root | pass | e30ffd490ae6 | bullet 5: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-05.log |
| S16.workflow-errors-and-output | pass | e30ffd490ae6 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-06.log |
| S16.workflow-fan-out | pass | e30ffd490ae6 | bullet 6: pass; bullet 10: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-06.log |
| S16.workflow-lifecycle | pass | e30ffd490ae6 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-06.log |
| S16.workflow-pipeline | pass | e30ffd490ae6 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-06.log |
| S16.workflow-script-validation | pass | e30ffd490ae6 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-06.log |
| S16.workflow-toolset | pass | e30ffd490ae6 | bullet 6: pass; bullet 10: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S16/transcripts/S16-planning-workflow-tools-06.log |
| S17.agent-tool-init | pass | 512d977f2915 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-06.log |
| S17.annotations-and-resources | pass | 512d977f2915 | bullet 1: pass; bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.auto-naming | pass | 512d977f2915 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.auto-registration | pass | 512d977f2915 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.catalog | pass | 512d977f2915 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.client-tool-ack | pass | 512d977f2915 | bullet 7: pass; bullet 10: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-07.log |
| S17.client-tool-registration | pass | 512d977f2915 | bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-08.log |
| S17.client-tool-schema | pass | 512d977f2915 | bullet 7: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-07.log |
| S17.client-tool-spec | pass | 512d977f2915 | bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-08.log |
| S17.client-tools-conversation | pass | 512d977f2915 | bullet 7: pass; bullet 8: pass; bullet 10: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-07.log |
| S17.custom-tool-definition | pass | 512d977f2915 | bullet 1: pass; bullet 3: pass; bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.execute-tool | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.injected-fields | pass | 512d977f2915 | bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.llm-schemas | pass | 512d977f2915 | bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.module-qualnames | pass | 512d977f2915 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.output-coercion | pass | 512d977f2915 | bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.py-type | pass | 512d977f2915 | bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.register-tool | pass | 512d977f2915 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.resolve-tool | pass | 512d977f2915 | bullet 1: pass; bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.schema-serialization | pass | 512d977f2915 | bullet 3: pass; bullet 5: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.tool-set | pass | 512d977f2915 | bullet 1: pass; bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.tool-spec | pass | 512d977f2915 | bullet 1: pass; bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.usability | pass | 512d977f2915 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S17/transcripts/S17-custom-and-client-tools-02.log |
| S18.async-remote | pass | 512d977f2915 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S18/transcripts/S18-workspace-backends-02.log |
| S18.cloud-automation-tags | pass | 512d977f2915 | bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S18/transcripts/S18-workspace-backends-08.log |
| S18.cloud-credentials | pass | 512d977f2915 | bullet 8: pass; bullet 11: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S18/transcripts/S18-workspace-backends-08.log |
| S18.cloud-local-mode | pass | 512d977f2915 | bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S18/transcripts/S18-workspace-backends-08.log |
| S18.completion-callback | pass | 512d977f2915 | bullet 1: pass; bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S18/transcripts/S18-workspace-backends-01.log |
| S18.conversation-binding | pass | 512d977f2915 | bullet 1: pass; bullet 6: pass; bullet 9: pass; bullet 12: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S18/transcripts/S18-workspace-backends-01.log |
| S18.credential-provider | pass | 512d977f2915 | bullet 3: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S18/transcripts/S18-workspace-backends-03.log |
| S18.local-ops | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S18/transcripts/S18-workspace-backends-01.log |
| S18.local-pause-resume | pass | 512d977f2915 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S18/transcripts/S18-workspace-backends-01.log |
| S18.remote-alive | pass | 512d977f2915 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S18/transcripts/S18-workspace-backends-02.log |
| S18.remote-client | pass | 512d977f2915 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S18/transcripts/S18-workspace-backends-02.log |
| S18.remote-command-exec | pass | 512d977f2915 | bullet 2: pass; bullet 9: pass; bullet 12: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S18/transcripts/S18-workspace-backends-02.log |
| S18.remote-files-git | pass | 512d977f2915 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S18/transcripts/S18-workspace-backends-02.log |
| S18.remote-settings | pass | 512d977f2915 | bullet 5: pass; bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S18/transcripts/S18-workspace-backends-05.log |
| S18.repos-and-skills | pass | 512d977f2915 | bullet 7: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S18/transcripts/S18-workspace-backends-07.log |
| S18.runtime-scope | pass | 512d977f2915 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S18/transcripts/S18-workspace-backends-06.log |
| S18.workspace-factory | pass | 512d977f2915 | bullet 1: pass; bullet 4: pass; bullet 12: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/b2-S18/transcripts/S18-workspace-backends-01.log |
| S19.acp-providers-catalog | pass | 77ced3ce9665 | bullet 4: pass; bullet 5: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-04.log |
| S19.acp-settings | pass | 77ced3ce9665 | bullet 2: pass; bullet 4: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-02.log |
| S19.apply-diff | pass | 77ced3ce9665 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-02.log |
| S19.condenser-settings | pass | 77ced3ce9665 | bullet 1: pass; bullet 14: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-01.log |
| S19.conversation-budget | pass | 77ced3ce9665 | bullet 10: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-10.log |
| S19.conversation-settings | pass | 77ced3ce9665 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-02.log |
| S19.credential-binding | pass | 77ced3ce9665 | bullet 13: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-13.log |
| S19.mcp-config-secrets | pass | 77ced3ce9665 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-01.log |
| S19.persisted-baselines | pass | 77ced3ce9665 | bullet 6: pass; bullet 7: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-06.log |
| S19.profile-llm-routes | pass | 77ced3ce9665 | bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-09.log |
| S19.profile-migrations | pass | 77ced3ce9665 | bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-08.log |
| S19.profile-model | pass | 77ced3ce9665 | bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-08.log |
| S19.profile-refs | pass | 77ced3ce9665 | bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-08.log |
| S19.profile-resolve | pass | 77ced3ce9665 | bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-08.log |
| S19.profile-sandbox | pass | 77ced3ce9665 | bullet 11: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-11.log |
| S19.profile-sandbox-grouping | pass | 77ced3ce9665 | bullet 12: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-12.log |
| S19.profile-seed | pass | 77ced3ce9665 | bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-08.log |
| S19.profile-store | pass | 77ced3ce9665 | bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-08.log |
| S19.pypi-baseline-gate | pass | 77ced3ce9665 | bullet 7: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-07.log |
| S19.retired-switches | pass | 77ced3ce9665 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-01.log |
| S19.schema-export | pass | 77ced3ce9665 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-02.log |
| S19.schema-migrations | pass | 77ced3ce9665 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-02.log |
| S19.settings-create-agent | pass | 77ced3ce9665 | bullet 1: pass; bullet 14: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-01.log |
| S19.settings-roundtrip | pass | 77ced3ce9665 | bullet 1: pass; bullet 14: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-01.log |
| S19.settings-tools | pass | 77ced3ce9665 | bullet 1: pass; bullet 14: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-01.log |
| S19.subscription-llm-settings | pass | 77ced3ce9665 | bullet 2: pass; bullet 3: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-02.log |
| S19.tool-concurrency-persona | pass | 77ced3ce9665 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-01.log |
| S19.validate-dispatch | pass | 77ced3ce9665 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-02.log |
| S19.verification-settings | pass | 77ced3ce9665 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S19/transcripts/S19-settings-01.log |
| S20.automation-context | pass | 77ced3ce9665 | bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-08.log |
| S20.automation-headers | pass | 77ced3ce9665 | bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-08.log |
| S20.automation-kwargs | pass | 77ced3ce9665 | bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-08.log |
| S20.conversation-args | pass | 77ced3ce9665 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-01.log |
| S20.delegate-trace | pass | 77ced3ce9665 | bullet 6: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-06.log |
| S20.enable-gate | pass | 77ced3ce9665 | bullet 1: pass; bullet 3: pass; bullet 7: pass; bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-01.log |
| S20.env-conversation-defaults | pass | 77ced3ce9665 | bullet 2: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-02.log |
| S20.external-entry | pass | 77ced3ce9665 | bullet 2: pass; bullet 7: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-02.log |
| S20.gateway-attribution | pass | 77ced3ce9665 | bullet 11: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-11.log |
| S20.get-env | pass | 77ced3ce9665 | bullet 8: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-08.log |
| S20.laminar-init | pass | 77ced3ce9665 | bullet 3: pass; bullet 17: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-03.log |
| S20.lazy-import | pass | 77ced3ce9665 | bullet 7: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-07.log |
| S20.llm-retry-log | pass | 77ced3ce9665 | bullet 10: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-10.log |
| S20.llm-span | pass | 77ced3ce9665 | bullet 4: pass; bullet 12: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-04.log |
| S20.llm-span-content | pass | 77ced3ce9665 | bullet 5: pass; bullet 12: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-05.log |
| S20.logger-config | pass | 77ced3ce9665 | bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-09.log |
| S20.logger-quiet-thirdparty | pass | 77ced3ce9665 | bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-09.log |
| S20.otel-backend | pass | 77ced3ce9665 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-01.log |
| S20.parallel-span-context | pass | 77ced3ce9665 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-01.log |
| S20.rolling-log-view | pass | 77ced3ce9665 | bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-09.log |
| S20.root-span | pass | 77ced3ce9665 | bullet 1: pass; bullet 12: pass; bullet 17: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-01.log |
| S20.step-and-tool-spans | pass | 77ced3ce9665 | bullet 1: pass; bullet 12: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-01.log |
| S20.trajectory-capture | pass | 77ced3ce9665 | bullet 13: pass; bullet 16: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-13.log |
| S20.trajectory-journal-lost | pass | 77ced3ce9665 | bullet 15: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-15.log |
| S20.trajectory-model-calls | pass | 77ced3ce9665 | bullet 16: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-16.log |
| S20.trajectory-resume | pass | 77ced3ce9665 | bullet 13: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-13.log |
| S20.utility-operation-metadata | pass | 77ced3ce9665 | bullet 4: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S20/transcripts/S20-observability-04.log |
| S21.ask-agent | pass | 77ced3ce9665 | bullet 2: pass; bullet 17: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-02.log |
| S21.auth-selection | pass | 77ced3ce9665 | bullet 11: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-11.log |
| S21.cancel-pause | pass | 77ced3ce9665 | bullet 9: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-09.log |
| S21.cleanup | pass | 77ced3ce9665 | bullet 1: pass; bullet 10: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-01.log |
| S21.construct | pass | 77ced3ce9665 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-01.log |
| S21.effort | pass | 77ced3ce9665 | bullet 13: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-13.log |
| S21.effort-switch | pass | 77ced3ce9665 | bullet 13: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-13.log |
| S21.file-secrets | pass | 77ced3ce9665 | bullet 11: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-11.log |
| S21.handshake-live | pass | 77ced3ce9665 | bullet 16: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-16.log |
| S21.init-state | pass | 77ced3ce9665 | bullet 1: pass; bullet 4: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-01.log |
| S21.masking | pass | 77ced3ce9665 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-01.log |
| S21.mcp-forwarding | pass | 77ced3ce9665 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-01.log |
| S21.model-discovery | pass | 77ced3ce9665 | bullet 12: pass; bullet 13: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-12.log |
| S21.model-selection | pass | 77ced3ce9665 | bullet 1: pass; bullet 3: pass; bullet 11: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-01.log |
| S21.model-switch | pass | 77ced3ce9665 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-01.log |
| S21.permissions-auto-approve | pass | 77ced3ce9665 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-01.log |
| S21.provider-registry | pass | 77ced3ce9665 | bullet 15: pass; bullet 16: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-15.log |
| S21.secrets-env | pass | 77ced3ce9665 | bullet 1: pass; bullet 11: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-01.log |
| S21.settings | pass | 77ced3ce9665 | bullet 12: pass; bullet 13: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-12.log |
| S21.step | pass | 77ced3ce9665 | bullet 1: pass; bullet 17: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-01.log |
| S21.tool-call-events | pass | 77ced3ce9665 | bullet 1: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-01.log |
| S21.tracing | pass | 77ced3ce9665 | bullet 14: pass | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-14.log |
| S21.usage-cost | pass | 77ced3ce9665 | bullet 1: pass; bullet 17: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/sdk/verify-S21/transcripts/S21-acp-agent-01.log |
