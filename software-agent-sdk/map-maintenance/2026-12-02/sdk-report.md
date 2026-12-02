## Conflicting attempts

- S07.disabled-skills: pass at 2026-12-02T08:54:55+00:00, fail at 2026-12-02T09:16:30+00:00
- S08.ambient-plugins: pass at 2026-12-02T08:26:20+00:00, fail at 2026-12-02T09:16:30+00:00

## Checks

| Feature | Result | Revision | Note | Transcript |
|---|---|---|---|---|
| S01.context-overflow | fail | 514d7349156d | bullet 21: pass; bullet 25: fail (integration tests missing [] failed ['t01_fix_simple_typo', 't02_add_bash_hello'] (/tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/work/S01-agent-loop-25/block1-2/deepseek_deepseek_flash_agent-sdk-integration_N2_20261202_083145/results.json)) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-25.log |
| S01.run-to-finish | fail | 514d7349156d | bullet 1: pass; bullet 22: pass; bullet 25: fail (integration tests missing [] failed ['t01_fix_simple_typo', 't02_add_bash_hello'] (/tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/work/S01-agent-loop-25/block1-2/deepseek_deepseek_flash_agent-sdk-integration_N2_20261202_083145/results.json)) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-25.log |
| S02.error-mapping | fail | 514d7349156d | bullet 14: pass; bullet 28: fail (block 1 exited 1) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-28.log |
| S02.metrics | fail | 514d7349156d | bullet 1: pass; bullet 5: fail (block 1 exited 1); bullet 24: pass; bullet 26: pass; bullet 27: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-05.log |
| S02.no-response-retry | fail | 514d7349156d | bullet 13: fail (block 1 exited 1) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-13.log |
| S02.responses-reasoning | fail | 514d7349156d | bullet 2: pass; bullet 4: fail (block 1 exited 1); bullet 29: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-04.log |
| S02.streaming | fail | 514d7349156d | bullet 3: pass; bullet 4: fail (block 1 exited 1); bullet 26: pass; bullet 27: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-04.log |
| S03.model-router-before-first-run | fail | 514d7349156d | bullet 10: fail (block 1 exited 1) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-10.log |
| S03.registry-stats-wiring | fail | 514d7349156d | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 22: blocked (block 1 is blocked (exit 3: a missing prerequisite)) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-02.log |
| S04.goal-asked-branch | fail | 328cd7ddba7a | bullet 25: fail (block 1 exited 1) | /verify-S04/transcripts/S04-local-conversation-25.log |
| S04.interactive-terminal | fail | 328cd7ddba7a | bullet 26: fail (block 1 exited 1); bullet 35: fail (integration tests missing [] failed ['t07_interactive_commands'] (/verify-S04/work/S04-local-conversation-35/block1-3/deepseek_deepseek_flash_agent-sdk-integration_N1_20261202_091414/results.json)) | /verify-S04/transcripts/S04-local-conversation-26.log |
| S06.context-overflow-request | fail | 514d7349156d | bullet 14: pass; bullet 21: fail (integration tests missing [] failed ['c02_hard_context_reset', 'c03_delayed_condensation', 'c04_token_condenser', 'c05_size_condenser'] (/tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/work/S06-context-condensers-21/block1-2/deepseek_deepseek_flash_agent-sdk-integration_N4_20261202_085252/results.json)) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-21.log |
| S06.hard-reset | fail | 514d7349156d | bullet 11: pass; bullet 21: fail (integration tests missing [] failed ['c02_hard_context_reset', 'c03_delayed_condensation', 'c04_token_condenser', 'c05_size_condenser'] (/tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/work/S06-context-condensers-21/block1-2/deepseek_deepseek_flash_agent-sdk-integration_N4_20261202_085252/results.json)) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-21.log |
| S06.soft-vs-hard | fail | 514d7349156d | bullet 9: pass; bullet 10: fail (block 1 exited 1); bullet 21: fail (integration tests missing [] failed ['c02_hard_context_reset', 'c03_delayed_condensation', 'c04_token_condenser', 'c05_size_condenser'] (/tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/work/S06-context-condensers-21/block1-2/deepseek_deepseek_flash_agent-sdk-integration_N4_20261202_085252/results.json)) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-10.log |
| S06.summarizing-size | fail | 514d7349156d | bullet 5: pass; bullet 10: fail (block 1 exited 1); bullet 17: pass; bullet 18: pass; bullet 21: fail (integration tests missing [] failed ['c02_hard_context_reset', 'c03_delayed_condensation', 'c04_token_condenser', 'c05_size_condenser'] (/tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/work/S06-context-condensers-21/block1-2/deepseek_deepseek_flash_agent-sdk-integration_N4_20261202_085252/results.json)) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-10.log |
| S06.summarizing-tokens | fail | 514d7349156d | bullet 6: pass; bullet 21: fail (integration tests missing [] failed ['c02_hard_context_reset', 'c03_delayed_condensation', 'c04_token_condenser', 'c05_size_condenser'] (/tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/work/S06-context-condensers-21/block1-2/deepseek_deepseek_flash_agent-sdk-integration_N4_20261202_085252/results.json)) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-21.log |
| S07.available-skills-prompt | fail | 2a57e1431d44 | bullet 2: pass; bullet 3: pass; bullet 12: pass; bullet 17: fail (integration tests missing [] failed ['t09_invoke_skill'] (/verify-S07/work/S07-skills-17/block1-2/deepseek_deepseek_flash_agent-sdk-integration_N1_20261202_091628/results.json)) | /verify-S07/transcripts/S07-skills-17.log |
| S07.disabled-skills | fail | 2a57e1431d44 | bullet 5: pass; bullet 6: fail (block 1 exited 1) | /verify-S07/transcripts/S07-skills-06.log |
| S07.installed-lifecycle | fail | 2a57e1431d44 | bullet 7: pass; bullet 15: fail (block 1 exited 1) | /verify-S07/transcripts/S07-skills-15.log |
| S07.invoke-skill-run | fail | 2a57e1431d44 | bullet 2: pass; bullet 12: pass; bullet 17: fail (integration tests missing [] failed ['t09_invoke_skill'] (/verify-S07/work/S07-skills-17/block1-2/deepseek_deepseek_flash_agent-sdk-integration_N1_20261202_091628/results.json)) | /verify-S07/transcripts/S07-skills-17.log |
| S08.agent-plugins-layout | fail | 514d7349156d | bullet 1: pass; bullet 17: fail (integration tests missing [] failed ['t10_agent_plugins_skill'] (/tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S08/work/S08-plugins-marketplace-17/block1-2/deepseek_deepseek_flash_agent-sdk-integration_N1_20261202_082614/results.json)) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S08/transcripts/S08-plugins-marketplace-17.log |
| S08.ambient-plugins | fail | 2a57e1431d44 | bullet 6: fail (block 1 exited 1) | /verify-S07/transcripts/S07-skills-06.log |
| S08.conversation-attach | fail | 2a57e1431d44 | bullet 6: fail (block 1 exited 1) | /verify-S07/transcripts/S07-skills-06.log |
| S08.secret-expansion | fail | 514d7349156d | bullet 3: fail (block 1 exited 1) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S08/transcripts/S08-plugins-marketplace-03.log |
| S09.observation | fail | 514d7349156d | bullet 1: pass; bullet 14: pass; bullet 15: fail (block 1 exited 1); bullet 16: pass; bullet 17: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-15.log |
| S09.session-recovery | fail | 514d7349156d | bullet 12: pass; bullet 13: fail (block 1 exited 1) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-13.log |
| S09.startup-failure-tolerated | fail | 514d7349156d | bullet 3: pass; bullet 4: fail (block 1 exited 1) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-04.log |
| S10.command-exec | fail | 514d7349156d | bullet 1: pass; bullet 3: fail (block 1 exited 1); bullet 4: pass; bullet 8: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S10/transcripts/S10-hooks-03.log |
| S11.task-confirmation | fail | 514d7349156d | bullet 10: pass; bullet 11: fail (block 1 exited 1) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-11.log |
| S11.task-observability | fail | 514d7349156d | bullet 3: fail (block 1 exited 1); bullet 5: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-03.log |
| S11.task-persistence | fail | 514d7349156d | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 9: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-02.log |
| S11.task-resume | fail | 514d7349156d | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 13: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-02.log |
| S13.mask-output | fail | 514d7349156d | bullet 3: pass; bullet 4: fail (block 1 exited 1); bullet 10: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S13/transcripts/S13-security-confirmation-04.log |
| S13.secret-registry | fail | 514d7349156d | bullet 3: pass; bullet 4: fail (block 1 exited 1) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S13/transcripts/S13-security-confirmation-04.log |
| S17.schema-constraints | fail | 514d7349156d | bullet 4: fail (block 1 exited 1) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-04.log |
| S01.ask-agent | pass | 514d7349156d | bullet 19: pass; bullet 22: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-19.log |
| S01.async-step | pass | 514d7349156d | bullet 17: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-17.log |
| S01.content-policy | pass | 514d7349156d | bullet 3: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-03.log |
| S01.empty-reply-nudge | pass | 514d7349156d | bullet 5: pass; bullet 6: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-05.log |
| S01.finish-truncates-batch | pass | 514d7349156d | bullet 13: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-13.log |
| S01.image-input | pass | 514d7349156d | bullet 18: pass; bullet 26: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-18.log |
| S01.image-non-vision | pass | 514d7349156d | bullet 18: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-18.log |
| S01.iterative-refinement | pass | 514d7349156d | bullet 24: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-24.log |
| S01.malformed-tool-call | pass | 514d7349156d | bullet 3: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-03.log |
| S01.max-budget | pass | 514d7349156d | bullet 8: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-08.log |
| S01.max-iterations | pass | 514d7349156d | bullet 7: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-07.log |
| S01.message-continues-turn | pass | 514d7349156d | bullet 4: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-04.log |
| S01.message-while-running | pass | 514d7349156d | bullet 16: pass; bullet 17: pass; bullet 23: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-16.log |
| S01.parallel-resource-locks | pass | 514d7349156d | bullet 14: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-14.log |
| S01.parallel-tools | pass | 514d7349156d | bullet 13: pass; bullet 23: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-13.log |
| S01.response-dispatch | pass | 514d7349156d | bullet 1: pass; bullet 2: pass; bullet 4: pass; bullet 22: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-01.log |
| S01.structured-output | pass | 514d7349156d | bullet 20: pass; bullet 23: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-20.log |
| S01.stuck-detect | pass | 514d7349156d | bullet 9: pass; bullet 23: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-09.log |
| S01.stuck-nudge | pass | 514d7349156d | bullet 12: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-12.log |
| S01.stuck-recover | pass | 514d7349156d | bullet 9: pass; bullet 10: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-09.log |
| S01.stuck-thresholds | pass | 514d7349156d | bullet 11: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-11.log |
| S01.tool-exception | pass | 514d7349156d | bullet 15: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-15.log |
| S01.unknown-tool | pass | 514d7349156d | bullet 3: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S01/transcripts/S01-agent-loop-03.log |
| S02.anthropic-thinking | pass | 514d7349156d | bullet 7: pass; bullet 29: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-07.log |
| S02.api-mode | pass | 514d7349156d | bullet 1: pass; bullet 2: pass; bullet 26: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-01.log |
| S02.combined-metrics-model | pass | 514d7349156d | bullet 25: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-25.log |
| S02.completion | pass | 514d7349156d | bullet 1: pass; bullet 26: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-01.log |
| S02.context-window-guard | pass | 514d7349156d | bullet 17: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-17.log |
| S02.conversation-stats | pass | 514d7349156d | bullet 24: pass; bullet 27: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-24.log |
| S02.image-adapter-loss | pass | 514d7349156d | bullet 21: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-21.log |
| S02.image-inline | pass | 514d7349156d | bullet 19: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-19.log |
| S02.image-request-guard | pass | 514d7349156d | bullet 20: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-20.log |
| S02.log-completions | pass | 514d7349156d | bullet 1: pass; bullet 22: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-01.log |
| S02.message-formatting | pass | 514d7349156d | bullet 18: pass; bullet 27: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-18.log |
| S02.model-features | pass | 514d7349156d | bullet 9: pass; bullet 10: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-09.log |
| S02.native-tool-calling | pass | 514d7349156d | bullet 1: pass; bullet 11: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-01.log |
| S02.pricing-override | pass | 514d7349156d | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-01.log |
| S02.prompt-caching | pass | 514d7349156d | bullet 7: pass; bullet 15: pass; bullet 16: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-07.log |
| S02.prompted-tool-calling | pass | 514d7349156d | bullet 11: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-11.log |
| S02.reasoning-content | pass | 514d7349156d | bullet 1: pass; bullet 3: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-01.log |
| S02.reasoning-options | pass | 514d7349156d | bullet 9: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-09.log |
| S02.retries | pass | 514d7349156d | bullet 12: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-12.log |
| S02.serialization | pass | 514d7349156d | bullet 23: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-23.log |
| S02.stream-no-callback | pass | 514d7349156d | bullet 3: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-03.log |
| S02.thinking-text-reply | pass | 514d7349156d | bullet 8: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-08.log |
| S02.timeouts | pass | 514d7349156d | bullet 6: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-06.log |
| S02.token-count | pass | 514d7349156d | bullet 17: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S02/transcripts/S02-llm-core-17.log |
| S03.agent-llm-discovery | pass | 514d7349156d | bullet 4: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-04.log |
| S03.fallback-metrics | pass | 514d7349156d | bullet 11: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-11.log |
| S03.fallback-profile-resolution | pass | 514d7349156d | bullet 11: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-11.log |
| S03.fallback-skip | pass | 514d7349156d | bullet 11: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-11.log |
| S03.fallback-transient | pass | 514d7349156d | bullet 11: pass; bullet 23: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-11.log |
| S03.meta-profile-store | pass | 514d7349156d | bullet 20: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-20.log |
| S03.model-router-add-route | pass | 514d7349156d | bullet 8: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-08.log |
| S03.model-router-selection | pass | 514d7349156d | bullet 7: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-07.log |
| S03.model-router-switch-replaces | pass | 514d7349156d | bullet 9: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-09.log |
| S03.multimodal-router-images | pass | 514d7349156d | bullet 5: pass; bullet 24: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-05.log |
| S03.multimodal-router-text | pass | 514d7349156d | bullet 5: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-05.log |
| S03.profile-concurrency-limits | pass | 514d7349156d | bullet 12: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-12.log |
| S03.profile-migration | pass | 514d7349156d | bullet 12: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-12.log |
| S03.profile-save-load | pass | 514d7349156d | bullet 12: pass; bullet 23: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-12.log |
| S03.profile-secrets | pass | 514d7349156d | bullet 12: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-12.log |
| S03.provider-connections | pass | 514d7349156d | bullet 13: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-13.log |
| S03.random-router | pass | 514d7349156d | bullet 6: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-06.log |
| S03.registry-crud | pass | 514d7349156d | bullet 1: pass; bullet 23: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-01.log |
| S03.registry-independent-metrics | pass | 514d7349156d | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-01.log |
| S03.route-task-to-model | pass | 514d7349156d | bullet 18: pass; bullet 19: pass; bullet 24: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-18.log |
| S03.router-validation | pass | 514d7349156d | bullet 6: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-06.log |
| S03.session-per-conversation | pass | 514d7349156d | bullet 3: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-03.log |
| S03.subscription-login | pass | 514d7349156d | bullet 21: pass; bullet 25: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-21.log |
| S03.subscription-requests | pass | 514d7349156d | bullet 21: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-21.log |
| S03.switch-keeps-usage | pass | 514d7349156d | bullet 16: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-16.log |
| S03.switch-llm-object | pass | 514d7349156d | bullet 15: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-15.log |
| S03.switch-llm-tool | pass | 514d7349156d | bullet 17: pass; bullet 24: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-17.log |
| S03.switch-profile | pass | 514d7349156d | bullet 14: pass; bullet 22: blocked (block 1 is blocked (exit 3: a missing prerequisite)); bullet 24: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S03/transcripts/S03-llm-routing-profiles-14.log |
| S04.arun-interrupt | pass | 328cd7ddba7a | bullet 14: pass; bullet 34: pass | /verify-S04/transcripts/S04-local-conversation-14.log |
| S04.arun-pause-persisted | pass | 328cd7ddba7a | bullet 15: pass | /verify-S04/transcripts/S04-local-conversation-15.log |
| S04.ask-agent-usage-saved | pass | 328cd7ddba7a | bullet 5: pass | /verify-S04/transcripts/S04-local-conversation-05.log |
| S04.async-callback | pass | 328cd7ddba7a | bullet 13: pass; bullet 33: pass | /verify-S04/transcripts/S04-local-conversation-13.log |
| S04.callbacks | pass | 328cd7ddba7a | bullet 2: pass; bullet 8: pass | /verify-S04/transcripts/S04-local-conversation-02.log |
| S04.cancel-token | pass | 328cd7ddba7a | bullet 16: pass; bullet 34: pass | /verify-S04/transcripts/S04-local-conversation-16.log |
| S04.cipher-any-key | pass | 328cd7ddba7a | bullet 21: pass | /verify-S04/transcripts/S04-local-conversation-21.log |
| S04.close | pass | 328cd7ddba7a | bullet 10: pass | /verify-S04/transcripts/S04-local-conversation-10.log |
| S04.conversation-id | pass | 328cd7ddba7a | bullet 1: pass | /verify-S04/transcripts/S04-local-conversation-01.log |
| S04.conversation-sender | pass | 328cd7ddba7a | bullet 29: pass | /verify-S04/transcripts/S04-local-conversation-29.log |
| S04.custom-file-store | pass | 328cd7ddba7a | bullet 7: pass | /verify-S04/transcripts/S04-local-conversation-07.log |
| S04.factory | pass | 328cd7ddba7a | bullet 1: pass; bullet 32: pass; bullet 36: blocked (bullet is labeled blocked) | /verify-S04/transcripts/S04-local-conversation-01.log |
| S04.final-response | pass | 328cd7ddba7a | bullet 27: pass; bullet 32: pass | /verify-S04/transcripts/S04-local-conversation-27.log |
| S04.fork | pass | 328cd7ddba7a | bullet 19: pass; bullet 34: pass | /verify-S04/transcripts/S04-local-conversation-19.log |
| S04.fork-branch | pass | 328cd7ddba7a | bullet 22: pass; bullet 34: pass | /verify-S04/transcripts/S04-local-conversation-22.log |
| S04.fork-keeps-secrets | pass | 328cd7ddba7a | bullet 20: pass | /verify-S04/transcripts/S04-local-conversation-20.log |
| S04.goal-asked | pass | 328cd7ddba7a | bullet 24: pass | /verify-S04/transcripts/S04-local-conversation-24.log |
| S04.goal-loop | pass | 328cd7ddba7a | bullet 23: pass; bullet 34: pass | /verify-S04/transcripts/S04-local-conversation-23.log |
| S04.pause | pass | 328cd7ddba7a | bullet 11: pass; bullet 33: pass | /verify-S04/transcripts/S04-local-conversation-11.log |
| S04.pause-during-startup | pass | 328cd7ddba7a | bullet 12: pass | /verify-S04/transcripts/S04-local-conversation-12.log |
| S04.persist-events | pass | 328cd7ddba7a | bullet 2: pass; bullet 3: pass; bullet 33: pass | /verify-S04/transcripts/S04-local-conversation-02.log |
| S04.resolution-judge | pass | 328cd7ddba7a | bullet 31: pass | /verify-S04/transcripts/S04-local-conversation-31.log |
| S04.resolution-verdict | pass | 328cd7ddba7a | bullet 30: pass | /verify-S04/transcripts/S04-local-conversation-30.log |
| S04.resume | pass | 328cd7ddba7a | bullet 2: pass; bullet 4: pass; bullet 32: pass; bullet 33: pass | /verify-S04/transcripts/S04-local-conversation-02.log |
| S04.resume-agent-compat | pass | 328cd7ddba7a | bullet 6: pass | /verify-S04/transcripts/S04-local-conversation-06.log |
| S04.run-error | pass | 328cd7ddba7a | bullet 9: pass | /verify-S04/transcripts/S04-local-conversation-09.log |
| S04.secrets-constructor | pass | 328cd7ddba7a | bullet 17: pass | /verify-S04/transcripts/S04-local-conversation-17.log |
| S04.secrets-masking | pass | 328cd7ddba7a | bullet 17: pass; bullet 33: pass | /verify-S04/transcripts/S04-local-conversation-17.log |
| S04.secrets-update | pass | 328cd7ddba7a | bullet 17: pass; bullet 33: pass | /verify-S04/transcripts/S04-local-conversation-17.log |
| S04.stats | pass | 328cd7ddba7a | bullet 28: pass | /verify-S04/transcripts/S04-local-conversation-28.log |
| S04.title-and-tags | pass | 328cd7ddba7a | bullet 27: pass; bullet 34: pass | /verify-S04/transcripts/S04-local-conversation-27.log |
| S04.visualizer-custom | pass | 328cd7ddba7a | bullet 18: pass; bullet 34: pass | /verify-S04/transcripts/S04-local-conversation-18.log |
| S04.visualizer-default | pass | 328cd7ddba7a | bullet 18: pass; bullet 33: pass | /verify-S04/transcripts/S04-local-conversation-18.log |
| S05.event-log-recovery | pass | 328cd7ddba7a | bullet 3: pass | /verify-S04/transcripts/S04-local-conversation-03.log |
| S06.condense-pending-action | pass | 514d7349156d | bullet 13: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-13.log |
| S06.condenser-resume | pass | 514d7349156d | bullet 15: pass; bullet 18: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-15.log |
| S06.context-datetime | pass | 514d7349156d | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-01.log |
| S06.context-secrets | pass | 514d7349156d | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-01.log |
| S06.context-skills | pass | 514d7349156d | bullet 1: pass; bullet 20: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-01.log |
| S06.context-suffixes | pass | 514d7349156d | bullet 1: pass; bullet 20: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-01.log |
| S06.manual-condense | pass | 514d7349156d | bullet 12: pass; bullet 17: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-12.log |
| S06.memory-load | pass | 514d7349156d | bullet 4: pass; bullet 19: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-04.log |
| S06.memory-write-path | pass | 514d7349156d | bullet 4: pass; bullet 19: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-04.log |
| S06.noop-condenser | pass | 514d7349156d | bullet 7: pass; bullet 16: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-07.log |
| S06.observation-dispositions | pass | 514d7349156d | bullet 8: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-08.log |
| S06.persona-soul | pass | 514d7349156d | bullet 2: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-02.log |
| S06.pipeline-condenser | pass | 514d7349156d | bullet 16: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-16.log |
| S06.project-prompt-edits | pass | 514d7349156d | bullet 3: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-03.log |
| S06.summarizing-reasons | pass | 514d7349156d | bullet 7: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-07.log |
| S06.summary-llm-streaming | pass | 514d7349156d | bullet 5: pass; bullet 18: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-05.log |
| S06.system-prompt-custom | pass | 514d7349156d | bullet 2: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-02.log |
| S06.system-prompt-model-specific | pass | 514d7349156d | bullet 2: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-02.log |
| S06.system-prompt-registry | pass | 514d7349156d | bullet 2: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-02.log |
| S06.view | pass | 514d7349156d | bullet 5: pass; bullet 7: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-05.log |
| S06.view-atomicity | pass | 514d7349156d | bullet 5: pass; bullet 17: pass; bullet 22: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sa-S06/transcripts/S06-context-condensers-05.log |
| S07.agentskills-load | pass | 2a57e1431d44 | bullet 2: pass; bullet 14: pass | /verify-S07/transcripts/S07-skills-02.log |
| S07.agentskills-trigger | pass | 2a57e1431d44 | bullet 2: pass; bullet 14: pass | /verify-S07/transcripts/S07-skills-02.log |
| S07.disable-model-invocation | pass | 2a57e1431d44 | bullet 2: pass | /verify-S07/transcripts/S07-skills-02.log |
| S07.inline-commands | pass | 2a57e1431d44 | bullet 2: pass | /verify-S07/transcripts/S07-skills-02.log |
| S07.invoke-skill-autoattach | pass | 2a57e1431d44 | bullet 2: pass; bullet 12: pass; bullet 14: pass | /verify-S07/transcripts/S07-skills-02.log |
| S07.keyword-trigger | pass | 2a57e1431d44 | bullet 1: pass; bullet 13: pass | /verify-S07/transcripts/S07-skills-01.log |
| S07.load-project-flag | pass | 2a57e1431d44 | bullet 5: pass | /verify-S07/transcripts/S07-skills-05.log |
| S07.marketplace-install | pass | 2a57e1431d44 | bullet 7: pass; bullet 8: pass; bullet 16: pass | /verify-S07/transcripts/S07-skills-07.log |
| S07.merge-precedence | pass | 2a57e1431d44 | bullet 5: pass | /verify-S07/transcripts/S07-skills-05.log |
| S07.message-suffixes | pass | 2a57e1431d44 | bullet 1: pass; bullet 13: pass | /verify-S07/transcripts/S07-skills-01.log |
| S07.path-rules | pass | 2a57e1431d44 | bullet 4: pass | /verify-S07/transcripts/S07-skills-04.log |
| S07.project-skills | pass | 2a57e1431d44 | bullet 5: pass | /verify-S07/transcripts/S07-skills-05.log |
| S07.public-skills | pass | 2a57e1431d44 | bullet 9: pass; bullet 10: pass; bullet 13: pass | /verify-S07/transcripts/S07-skills-09.log |
| S07.public-skills-switch | pass | 2a57e1431d44 | bullet 11: pass | /verify-S07/transcripts/S07-skills-11.log |
| S07.repo-skill-always-on | pass | 2a57e1431d44 | bullet 1: pass; bullet 13: pass | /verify-S07/transcripts/S07-skills-01.log |
| S07.resources | pass | 2a57e1431d44 | bullet 2: pass; bullet 14: pass | /verify-S07/transcripts/S07-skills-02.log |
| S07.serialization | pass | 2a57e1431d44 | bullet 1: pass; bullet 2: pass | /verify-S07/transcripts/S07-skills-01.log |
| S07.skill-mcp-json | pass | 2a57e1431d44 | bullet 2: pass | /verify-S07/transcripts/S07-skills-02.log |
| S07.task-trigger | pass | 2a57e1431d44 | bullet 1: pass | /verify-S07/transcripts/S07-skills-01.log |
| S07.trigger-once | pass | 2a57e1431d44 | bullet 1: pass | /verify-S07/transcripts/S07-skills-01.log |
| S07.user-skills | pass | 2a57e1431d44 | bullet 5: pass | /verify-S07/transcripts/S07-skills-05.log |
| S08.agent-plugins-mcp | pass | 514d7349156d | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.claude-code-layout | pass | 514d7349156d | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.commands-as-skills | pass | 514d7349156d | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.fetch-cache | pass | 514d7349156d | bullet 4: pass; bullet 5: pass; bullet 6: pass; bullet 16: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S08/transcripts/S08-plugins-marketplace-04.log |
| S08.installation-manager | pass | 514d7349156d | bullet 10: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S08/transcripts/S08-plugins-marketplace-10.log |
| S08.installed-plugins | pass | 514d7349156d | bullet 7: pass; bullet 9: pass; bullet 16: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S08/transcripts/S08-plugins-marketplace-07.log |
| S08.load-plugin-runtime | pass | 514d7349156d | bullet 14: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S08/transcripts/S08-plugins-marketplace-14.log |
| S08.marketplace-auto-load | pass | 514d7349156d | bullet 13: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S08/transcripts/S08-plugins-marketplace-13.log |
| S08.marketplace-import-path | pass | 514d7349156d | bullet 15: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S08/transcripts/S08-plugins-marketplace-15.log |
| S08.marketplace-manifest | pass | 514d7349156d | bullet 11: pass; bullet 18: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S08/transcripts/S08-plugins-marketplace-11.log |
| S08.marketplace-registry | pass | 514d7349156d | bullet 12: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S08/transcripts/S08-plugins-marketplace-12.log |
| S08.merge-semantics | pass | 514d7349156d | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.path-containment | pass | 514d7349156d | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.plugin-agents | pass | 514d7349156d | bullet 2: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S08/transcripts/S08-plugins-marketplace-02.log |
| S08.resolved-refs | pass | 514d7349156d | bullet 2: pass; bullet 16: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S08/transcripts/S08-plugins-marketplace-02.log |
| S08.source-parsing | pass | 514d7349156d | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S08/transcripts/S08-plugins-marketplace-01.log |
| S09.argument-validation | pass | 514d7349156d | bullet 1: pass; bullet 14: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-01.log |
| S09.config-model | pass | 514d7349156d | bullet 14: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-14.log |
| S09.config-secrets | pass | 514d7349156d | bullet 1: pass; bullet 14: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-01.log |
| S09.config-var-expansion | pass | 514d7349156d | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-01.log |
| S09.enabled-flag | pass | 514d7349156d | bullet 5: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-05.log |
| S09.filter-tools-regex | pass | 514d7349156d | bullet 2: pass; bullet 17: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-02.log |
| S09.http-sse-server | pass | 514d7349156d | bullet 7: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-07.log |
| S09.listing-timeout | pass | 514d7349156d | bullet 6: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-06.log |
| S09.oauth | pass | 514d7349156d | bullet 10: pass; bullet 11: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-10.log |
| S09.protocol-negotiation | pass | 514d7349156d | bullet 8: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-08.log |
| S09.runtime-add-resume | pass | 514d7349156d | bullet 19: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-19.log |
| S09.runtime-add-servers | pass | 514d7349156d | bullet 18: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-18.log |
| S09.schema-conversion | pass | 514d7349156d | bullet 1: pass; bullet 14: pass; bullet 16: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-01.log |
| S09.secret-refs-in-calls | pass | 514d7349156d | bullet 1: pass; bullet 16: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-01.log |
| S09.session-reuse | pass | 514d7349156d | bullet 1: pass; bullet 8: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-01.log |
| S09.startup-budget | pass | 514d7349156d | bullet 20: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-20.log |
| S09.static-auth | pass | 514d7349156d | bullet 9: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-09.log |
| S09.stdio-server | pass | 514d7349156d | bullet 1: pass; bullet 7: pass; bullet 16: pass; bullet 17: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-01.log |
| S09.tool-serialization | pass | 514d7349156d | bullet 14: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-14.log |
| S09.tools-list-changed | pass | 514d7349156d | bullet 1: pass; bullet 8: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S09/transcripts/S09-mcp-01.log |
| S10.agent-hook | pass | 514d7349156d | bullet 5: pass; bullet 9: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S10/transcripts/S10-hooks-05.log |
| S10.async-hooks | pass | 514d7349156d | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S10/transcripts/S10-hooks-01.log |
| S10.blocked-state-persistence | pass | 514d7349156d | bullet 2: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S10/transcripts/S10-hooks-02.log |
| S10.config-discovery | pass | 514d7349156d | bullet 1: pass; bullet 4: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S10/transcripts/S10-hooks-01.log |
| S10.config-format | pass | 514d7349156d | bullet 4: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S10/transcripts/S10-hooks-04.log |
| S10.definition-validation | pass | 514d7349156d | bullet 4: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S10/transcripts/S10-hooks-04.log |
| S10.execution-events | pass | 514d7349156d | bullet 1: pass; bullet 9: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S10/transcripts/S10-hooks-01.log |
| S10.exit-codes | pass | 514d7349156d | bullet 1: pass; bullet 4: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S10/transcripts/S10-hooks-01.log |
| S10.llm-follows-switch | pass | 514d7349156d | bullet 5: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S10/transcripts/S10-hooks-05.log |
| S10.matcher | pass | 514d7349156d | bullet 1: pass; bullet 4: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S10/transcripts/S10-hooks-01.log |
| S10.plugin-hooks-merge | pass | 514d7349156d | bullet 6: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S10/transcripts/S10-hooks-06.log |
| S10.plugin-hooks-reload-once | pass | 514d7349156d | bullet 7: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S10/transcripts/S10-hooks-07.log |
| S10.post-tool-use | pass | 514d7349156d | bullet 1: pass; bullet 8: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S10/transcripts/S10-hooks-01.log |
| S10.pre-tool-use-block | pass | 514d7349156d | bullet 1: pass; bullet 8: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S10/transcripts/S10-hooks-01.log |
| S10.prompt-hook | pass | 514d7349156d | bullet 5: pass; bullet 10: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S10/transcripts/S10-hooks-05.log |
| S10.session-end-on-close | pass | 514d7349156d | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S10/transcripts/S10-hooks-01.log |
| S10.session-start | pass | 514d7349156d | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S10/transcripts/S10-hooks-01.log |
| S10.stop-hook | pass | 514d7349156d | bullet 1: pass; bullet 8: pass; bullet 9: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S10/transcripts/S10-hooks-01.log |
| S10.user-prompt-block | pass | 514d7349156d | bullet 2: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S10/transcripts/S10-hooks-02.log |
| S10.user-prompt-context | pass | 514d7349156d | bullet 1: pass; bullet 8: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S10/transcripts/S10-hooks-01.log |
| S11.builtin-agents | pass | 514d7349156d | bullet 7: pass; bullet 9: pass; bullet 14: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-07.log |
| S11.conversation-autoregister | pass | 514d7349156d | bullet 9: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-09.log |
| S11.definition-factory | pass | 514d7349156d | bullet 6: pass; bullet 15: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-06.log |
| S11.definition-model | pass | 514d7349156d | bullet 6: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-06.log |
| S11.delegation-visualizer | pass | 514d7349156d | bullet 13: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-13.log |
| S11.factory-info | pass | 514d7349156d | bullet 7: pass; bullet 8: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-07.log |
| S11.file-discovery | pass | 514d7349156d | bullet 6: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-06.log |
| S11.file-precedence | pass | 514d7349156d | bullet 6: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-06.log |
| S11.markdown-schema | pass | 514d7349156d | bullet 6: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-06.log |
| S11.plugin-agents | pass | 514d7349156d | bullet 6: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-06.log |
| S11.register-if-absent | pass | 514d7349156d | bullet 6: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-06.log |
| S11.register-programmatic | pass | 514d7349156d | bullet 1: pass; bullet 6: pass; bullet 14: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-01.log |
| S11.sub-agent-scope | pass | 514d7349156d | bullet 12: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-12.log |
| S11.task-errors | pass | 514d7349156d | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-hooks | pass | 514d7349156d | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-limits | pass | 514d7349156d | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-metrics | pass | 514d7349156d | bullet 1: pass; bullet 14: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-run | pass | 514d7349156d | bullet 1: pass; bullet 13: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-secrets | pass | 514d7349156d | bullet 4: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S11/transcripts/S11-subagents-delegation-04.log |
| S13.analysis-event | pass | 514d7349156d | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S13/transcripts/S13-security-confirmation-01.log |
| S13.confirm-approve-reject | pass | 514d7349156d | bullet 1: pass; bullet 7: pass; bullet 11: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S13/transcripts/S13-security-confirmation-01.log |
| S13.confirm-wait | pass | 514d7349156d | bullet 1: pass; bullet 7: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S13/transcripts/S13-security-confirmation-01.log |
| S13.ensemble | pass | 514d7349156d | bullet 2: pass; bullet 9: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S13/transcripts/S13-security-confirmation-02.log |
| S13.grayswan | pass | 514d7349156d | bullet 2: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S13/transcripts/S13-security-confirmation-02.log |
| S13.llm-analyzer | pass | 514d7349156d | bullet 1: pass; bullet 7: pass; bullet 11: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S13/transcripts/S13-security-confirmation-01.log |
| S13.mask-async | pass | 514d7349156d | bullet 5: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S13/transcripts/S13-security-confirmation-05.log |
| S13.mask-models | pass | 514d7349156d | bullet 3: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S13/transcripts/S13-security-confirmation-03.log |
| S13.mask-thinking | pass | 514d7349156d | bullet 6: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S13/transcripts/S13-security-confirmation-06.log |
| S13.mask-tool-output | pass | 514d7349156d | bullet 3: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S13/transcripts/S13-security-confirmation-03.log |
| S13.pattern-analyzer | pass | 514d7349156d | bullet 2: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S13/transcripts/S13-security-confirmation-02.log |
| S13.policies | pass | 514d7349156d | bullet 2: pass; bullet 9: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S13/transcripts/S13-security-confirmation-02.log |
| S13.policy-rails | pass | 514d7349156d | bullet 2: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S13/transcripts/S13-security-confirmation-02.log |
| S13.risk-extraction | pass | 514d7349156d | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S13/transcripts/S13-security-confirmation-01.log |
| S13.risk-levels | pass | 514d7349156d | bullet 2: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S13/transcripts/S13-security-confirmation-02.log |
| S13.secret-injection | pass | 514d7349156d | bullet 3: pass; bullet 10: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S13/transcripts/S13-security-confirmation-03.log |
| S13.secret-sources | pass | 514d7349156d | bullet 3: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S13/transcripts/S13-security-confirmation-03.log |
| S13.security-policy-prompt | pass | 514d7349156d | bullet 1: pass; bullet 8: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S13/transcripts/S13-security-confirmation-01.log |
| S13.settings-security | pass | 514d7349156d | bullet 2: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S13/transcripts/S13-security-confirmation-02.log |
| S13.toolshield | pass | 514d7349156d | bullet 2: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S13/transcripts/S13-security-confirmation-02.log |
| S17.agent-tool-init | pass | 514d7349156d | bullet 6: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-06.log |
| S17.annotations-and-resources | pass | 514d7349156d | bullet 1: pass; bullet 3: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.auto-naming | pass | 514d7349156d | bullet 2: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.auto-registration | pass | 514d7349156d | bullet 2: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.catalog | pass | 514d7349156d | bullet 2: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.client-tool-ack | pass | 514d7349156d | bullet 7: pass; bullet 10: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-07.log |
| S17.client-tool-registration | pass | 514d7349156d | bullet 8: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-08.log |
| S17.client-tool-schema | pass | 514d7349156d | bullet 7: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-07.log |
| S17.client-tool-spec | pass | 514d7349156d | bullet 8: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-08.log |
| S17.client-tools-conversation | pass | 514d7349156d | bullet 7: pass; bullet 8: pass; bullet 10: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-07.log |
| S17.custom-tool-definition | pass | 514d7349156d | bullet 1: pass; bullet 3: pass; bullet 9: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.execute-tool | pass | 514d7349156d | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.injected-fields | pass | 514d7349156d | bullet 3: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.llm-schemas | pass | 514d7349156d | bullet 3: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.module-qualnames | pass | 514d7349156d | bullet 2: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.output-coercion | pass | 514d7349156d | bullet 3: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.py-type | pass | 514d7349156d | bullet 3: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.register-tool | pass | 514d7349156d | bullet 2: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.resolve-tool | pass | 514d7349156d | bullet 1: pass; bullet 2: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.schema-serialization | pass | 514d7349156d | bullet 3: pass; bullet 5: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.tool-set | pass | 514d7349156d | bullet 1: pass; bullet 9: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.tool-spec | pass | 514d7349156d | bullet 1: pass; bullet 2: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.usability | pass | 514d7349156d | bullet 2: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/sb-S17/transcripts/S17-custom-and-client-tools-02.log |
| S20.automation-context | pass | 2a57e1431d44 | bullet 8: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-08.log |
| S20.automation-headers | pass | 2a57e1431d44 | bullet 8: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-08.log |
| S20.automation-kwargs | pass | 2a57e1431d44 | bullet 8: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-08.log |
| S20.conversation-args | pass | 2a57e1431d44 | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-01.log |
| S20.delegate-trace | pass | 2a57e1431d44 | bullet 6: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-06.log |
| S20.enable-gate | pass | 2a57e1431d44 | bullet 1: pass; bullet 3: pass; bullet 7: pass; bullet 8: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-01.log |
| S20.env-conversation-defaults | pass | 2a57e1431d44 | bullet 2: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-02.log |
| S20.external-entry | pass | 2a57e1431d44 | bullet 2: pass; bullet 7: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-02.log |
| S20.gateway-attribution | pass | 2a57e1431d44 | bullet 11: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-11.log |
| S20.get-env | pass | 2a57e1431d44 | bullet 8: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-08.log |
| S20.laminar-init | pass | 2a57e1431d44 | bullet 3: pass; bullet 13: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-03.log |
| S20.lazy-import | pass | 2a57e1431d44 | bullet 7: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-07.log |
| S20.llm-retry-log | pass | 2a57e1431d44 | bullet 10: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-10.log |
| S20.llm-span | pass | 2a57e1431d44 | bullet 4: pass; bullet 12: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-04.log |
| S20.llm-span-content | pass | 2a57e1431d44 | bullet 5: pass; bullet 12: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-05.log |
| S20.logger-config | pass | 2a57e1431d44 | bullet 9: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-09.log |
| S20.logger-quiet-thirdparty | pass | 2a57e1431d44 | bullet 9: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-09.log |
| S20.otel-backend | pass | 2a57e1431d44 | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-01.log |
| S20.parallel-span-context | pass | 2a57e1431d44 | bullet 1: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-01.log |
| S20.rolling-log-view | pass | 2a57e1431d44 | bullet 9: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-09.log |
| S20.root-span | pass | 2a57e1431d44 | bullet 1: pass; bullet 12: pass; bullet 13: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-01.log |
| S20.step-and-tool-spans | pass | 2a57e1431d44 | bullet 1: pass; bullet 12: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-01.log |
| S20.utility-operation-metadata | pass | 2a57e1431d44 | bullet 4: pass | /tmp/claude-0/-home-user/475f4559-16db-5e1e-8d97-c23022f44ace/scratchpad/sdk/verify-S20/transcripts/S20-observability-04.log |
