## Conflicting attempts

- S02.error-mapping: pass at 2026-12-17T10:51:58+00:00, fail at 2026-12-17T10:55:17+00:00, pass at 2026-12-17T11:34:58+00:00
- S05.error-classification: fail at 2026-12-17T10:51:58+00:00, pass at 2026-12-17T10:54:32+00:00, pass at 2026-12-17T11:34:58+00:00
- S08.ambient-plugins: fail at 2026-12-17T10:49:32+00:00, pass at 2026-12-17T10:50:42+00:00, pass at 2026-12-17T11:37:31+00:00
- S08.conversation-attach: fail at 2026-12-17T10:49:32+00:00, pass at 2026-12-17T10:50:42+00:00, pass at 2026-12-17T10:53:29+00:00, pass at 2026-12-17T11:37:31+00:00
- S20.enable-gate: fail at 2026-12-17T10:54:58+00:00, pass at 2026-12-17T10:57:29+00:00
- S20.external-entry: fail at 2026-12-17T10:54:58+00:00, pass at 2026-12-17T10:57:29+00:00
- S20.lazy-import: fail at 2026-12-17T10:54:58+00:00, pass at 2026-12-17T10:55:48+00:00

## Checks

| Feature | Result | Revision | Note | Transcript |
|---|---|---|---|---|
| S02.responses-reasoning | fail | c42917b58381 | bullet 2: pass; bullet 5: fail (block 1 exited 1); bullet 32: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-05.log |
| S02.stream-sync-iterable | fail | c42917b58381 | bullet 4: fail (block 1 exited 1) | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-04.log |
| S02.streaming | fail | c42917b58381 | bullet 3: pass; bullet 5: fail (block 1 exited 1); bullet 29: pass; bullet 30: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-05.log |
| S04.title-prompt | fail | c42917b58381 | bullet 30: fail (block 1 exited 1) | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S04/transcripts/S04-local-conversation-30.log |
| S07.disabled-skills | fail | c42917b58381 | bullet 5: pass; bullet 6: fail (block 1 exited 1) | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-06.log |
| S07.installed-lifecycle | fail | c42917b58381 | bullet 7: pass; bullet 15: fail (block 1 exited 1) | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-15.log |
| S09.observation | fail | c42917b58381 | bullet 1: pass; bullet 14: pass; bullet 15: fail (block 1 exited 1); bullet 16: pass; bullet 17: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-15.log |
| S09.session-recovery | fail | c42917b58381 | bullet 12: pass; bullet 13: fail (block 1 exited 1) | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-13.log |
| S09.startup-failure-tolerated | fail | c42917b58381 | bullet 3: pass; bullet 4: fail (block 1 exited 1) | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-04.log |
| S20.trajectory-export | fail | c42917b58381 | bullet 13: pass; bullet 14: fail (block 1 exited 1) | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-14.log |
| S05.token-event | blocked | 16783edf59b2 | bullet 14: blocked (bullet is labeled blocked) |  |
| S02.anthropic-thinking | pass | c42917b58381 | bullet 8: pass; bullet 32: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-08.log |
| S02.api-mode | pass | c42917b58381 | bullet 1: pass; bullet 2: pass; bullet 29: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-01.log |
| S02.combined-metrics-model | pass | c42917b58381 | bullet 28: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-28.log |
| S02.completion | pass | c42917b58381 | bullet 1: pass; bullet 29: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-01.log |
| S02.context-window-guard | pass | c42917b58381 | bullet 19: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-19.log |
| S02.conversation-stats | pass | c42917b58381 | bullet 26: pass; bullet 27: pass; bullet 30: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-26.log |
| S02.cost-currency | pass | c42917b58381 | bullet 27: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-27.log |
| S02.error-mapping | pass | 16783edf59b2 | bullet 12: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S05/transcripts/S05-events-12.log |
| S02.image-adapter-loss | pass | c42917b58381 | bullet 23: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-23.log |
| S02.image-inline | pass | c42917b58381 | bullet 21: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-21.log |
| S02.image-request-guard | pass | c42917b58381 | bullet 22: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-22.log |
| S02.log-completions | pass | c42917b58381 | bullet 1: pass; bullet 24: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-01.log |
| S02.message-formatting | pass | c42917b58381 | bullet 20: pass; bullet 30: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-20.log |
| S02.metrics | pass | c42917b58381 | bullet 1: pass; bullet 6: pass; bullet 26: pass; bullet 27: pass; bullet 29: pass; bullet 30: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-01.log |
| S02.model-features | pass | c42917b58381 | bullet 10: pass; bullet 11: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-10.log |
| S02.native-tool-calling | pass | c42917b58381 | bullet 1: pass; bullet 12: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-01.log |
| S02.no-response-retry | pass | c42917b58381 | bullet 14: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-14.log |
| S02.pricing-override | pass | c42917b58381 | bullet 1: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-01.log |
| S02.prompt-caching | pass | c42917b58381 | bullet 8: pass; bullet 17: pass; bullet 18: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-08.log |
| S02.prompted-tool-calling | pass | c42917b58381 | bullet 12: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-12.log |
| S02.reasoning-content | pass | c42917b58381 | bullet 1: pass; bullet 3: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-01.log |
| S02.reasoning-options | pass | c42917b58381 | bullet 10: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-10.log |
| S02.retries | pass | c42917b58381 | bullet 13: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-13.log |
| S02.serialization | pass | c42917b58381 | bullet 25: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-25.log |
| S02.stream-no-callback | pass | c42917b58381 | bullet 3: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-03.log |
| S02.thinking-text-reply | pass | c42917b58381 | bullet 9: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-09.log |
| S02.timeouts | pass | c42917b58381 | bullet 7: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-07.log |
| S02.token-count | pass | c42917b58381 | bullet 19: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S02/transcripts/S02-llm-core-19.log |
| S03.switch-reasoning-effort | pass | c42917b58381 | bullet 18: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S03/transcripts/S03-llm-routing-profiles-18.log |
| S04.run-full-disk | pass | c42917b58381 | bullet 10: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S04/transcripts/S04-local-conversation-10.log |
| S05.completion-log-event | pass | 16783edf59b2 | bullet 4: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S05/transcripts/S05-events-04.log |
| S05.error-classification | pass | 16783edf59b2 | bullet 4: pass; bullet 5: pass; bullet 6: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S05/transcripts/S05-events-04.log |
| S05.event-base | pass | 16783edf59b2 | bullet 1: pass; bullet 3: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S05/transcripts/S05-events-01.log |
| S05.event-cache | pass | 16783edf59b2 | bullet 1: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S05/transcripts/S05-events-01.log |
| S05.event-log-append | pass | 16783edf59b2 | bullet 7: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S05/transcripts/S05-events-07.log |
| S05.event-log-files | pass | 16783edf59b2 | bullet 1: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S05/transcripts/S05-events-01.log |
| S05.event-log-recovery | pass | 16783edf59b2 | bullet 8: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S05/transcripts/S05-events-08.log |
| S05.event-tree | pass | 16783edf59b2 | bullet 1: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S05/transcripts/S05-events-01.log |
| S05.events-to-messages | pass | 16783edf59b2 | bullet 1: pass; bullet 2: pass; bullet 10: pass; bullet 12: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S05/transcripts/S05-events-01.log |
| S05.json-roundtrip | pass | 16783edf59b2 | bullet 1: pass; bullet 10: pass; bullet 11: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S05/transcripts/S05-events-01.log |
| S05.naive-stored-timestamp | pass | 16783edf59b2 | bullet 3: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S05/transcripts/S05-events-03.log |
| S05.openai-format | pass | 16783edf59b2 | bullet 1: pass; bullet 10: pass; bullet 11: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S05/transcripts/S05-events-01.log |
| S05.resume-tool-gone | pass | 16783edf59b2 | bullet 9: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S05/transcripts/S05-events-09.log |
| S05.resume-transcript | pass | 16783edf59b2 | bullet 1: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S05/transcripts/S05-events-01.log |
| S05.streaming-delta | pass | 16783edf59b2 | bullet 4: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S05/transcripts/S05-events-04.log |
| S05.system-prompt-blocks | pass | 16783edf59b2 | bullet 13: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S05/transcripts/S05-events-13.log |
| S05.to-llm-message | pass | 16783edf59b2 | bullet 1: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S05/transcripts/S05-events-01.log |
| S05.unmatched-actions | pass | 16783edf59b2 | bullet 1: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S05/transcripts/S05-events-01.log |
| S05.visualize | pass | 16783edf59b2 | bullet 1: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S05/transcripts/S05-events-01.log |
| S06.view-atomicity | pass | 16783edf59b2 | bullet 2: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S05/transcripts/S05-events-02.log |
| S07.agentskills-load | pass | c42917b58381 | bullet 2: pass; bullet 14: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-02.log |
| S07.agentskills-trigger | pass | c42917b58381 | bullet 2: pass; bullet 14: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-02.log |
| S07.available-skills-prompt | pass | c42917b58381 | bullet 2: pass; bullet 3: pass; bullet 12: pass; bullet 17: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-02.log |
| S07.disable-model-invocation | pass | c42917b58381 | bullet 2: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-02.log |
| S07.inline-commands | pass | c42917b58381 | bullet 2: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-02.log |
| S07.invoke-skill-autoattach | pass | c42917b58381 | bullet 2: pass; bullet 12: pass; bullet 14: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-02.log |
| S07.invoke-skill-run | pass | c42917b58381 | bullet 2: pass; bullet 12: pass; bullet 17: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-02.log |
| S07.keyword-trigger | pass | c42917b58381 | bullet 1: pass; bullet 13: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-01.log |
| S07.load-project-flag | pass | c42917b58381 | bullet 5: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-05.log |
| S07.marketplace-install | pass | c42917b58381 | bullet 7: pass; bullet 8: pass; bullet 16: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-07.log |
| S07.merge-precedence | pass | c42917b58381 | bullet 5: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-05.log |
| S07.message-suffixes | pass | c42917b58381 | bullet 1: pass; bullet 13: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-01.log |
| S07.path-rules | pass | c42917b58381 | bullet 4: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-04.log |
| S07.project-skills | pass | c42917b58381 | bullet 5: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-05.log |
| S07.public-skills | pass | c42917b58381 | bullet 9: pass; bullet 10: pass; bullet 13: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-09.log |
| S07.public-skills-switch | pass | c42917b58381 | bullet 11: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-11.log |
| S07.repo-skill-always-on | pass | c42917b58381 | bullet 1: pass; bullet 13: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-01.log |
| S07.resources | pass | c42917b58381 | bullet 2: pass; bullet 14: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-02.log |
| S07.serialization | pass | c42917b58381 | bullet 1: pass; bullet 2: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-01.log |
| S07.skill-mcp-json | pass | c42917b58381 | bullet 2: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-02.log |
| S07.task-trigger | pass | c42917b58381 | bullet 1: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-01.log |
| S07.trigger-once | pass | c42917b58381 | bullet 1: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-01.log |
| S07.user-skills | pass | c42917b58381 | bullet 5: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S07/transcripts/S07-skills-05.log |
| S08.agent-plugins-layout | pass | 16783edf59b2 | bullet 1: pass; bullet 21: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.agent-plugins-mcp | pass | 16783edf59b2 | bullet 1: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.ambient-plugins | pass | 16783edf59b2 | bullet 2: pass; bullet 7: pass; bullet 8: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-02.log |
| S08.claude-code-layout | pass | 16783edf59b2 | bullet 1: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.commands-as-skills | pass | 16783edf59b2 | bullet 1: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.conversation-attach | pass | 16783edf59b2 | bullet 2: pass; bullet 4: pass; bullet 20: pass; bullet 21: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-02.log |
| S08.fetch-cache | pass | 16783edf59b2 | bullet 4: pass; bullet 5: pass; bullet 6: pass; bullet 20: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-04.log |
| S08.installation-manager | pass | 16783edf59b2 | bullet 10: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-10.log |
| S08.installed-plugins | pass | 16783edf59b2 | bullet 7: pass; bullet 9: pass; bullet 20: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-07.log |
| S08.load-plugin-runtime | pass | 16783edf59b2 | bullet 14: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-14.log |
| S08.marketplace-auto-load | pass | 16783edf59b2 | bullet 13: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-13.log |
| S08.marketplace-catalog | pass | 16783edf59b2 | bullet 15: pass; bullet 16: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-15.log |
| S08.marketplace-catalog-kinds | pass | 16783edf59b2 | bullet 15: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-15.log |
| S08.marketplace-import-path | pass | 16783edf59b2 | bullet 19: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-19.log |
| S08.marketplace-manifest | pass | 16783edf59b2 | bullet 11: pass; bullet 22: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-11.log |
| S08.marketplace-registry | pass | 16783edf59b2 | bullet 12: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-12.log |
| S08.merge-semantics | pass | 16783edf59b2 | bullet 1: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.path-containment | pass | 16783edf59b2 | bullet 1: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.plugin-agents | pass | 16783edf59b2 | bullet 2: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-02.log |
| S08.resolved-refs | pass | 16783edf59b2 | bullet 2: pass; bullet 20: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-02.log |
| S08.secret-expansion | pass | 16783edf59b2 | bullet 3: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-03.log |
| S08.source-parsing | pass | 16783edf59b2 | bullet 1: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.strict-fetch | pass | 16783edf59b2 | bullet 17: pass; bullet 18: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/verify-S08/transcripts/S08-plugins-marketplace-17.log |
| S09.argument-validation | pass | c42917b58381 | bullet 1: pass; bullet 14: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-01.log |
| S09.config-model | pass | c42917b58381 | bullet 14: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-14.log |
| S09.config-secrets | pass | c42917b58381 | bullet 1: pass; bullet 14: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-01.log |
| S09.config-var-expansion | pass | c42917b58381 | bullet 1: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-01.log |
| S09.enabled-flag | pass | c42917b58381 | bullet 5: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-05.log |
| S09.filter-tools-regex | pass | c42917b58381 | bullet 2: pass; bullet 17: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-02.log |
| S09.http-sse-server | pass | c42917b58381 | bullet 7: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-07.log |
| S09.listing-timeout | pass | c42917b58381 | bullet 6: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-06.log |
| S09.oauth | pass | c42917b58381 | bullet 10: pass; bullet 11: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-10.log |
| S09.protocol-negotiation | pass | c42917b58381 | bullet 8: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-08.log |
| S09.runtime-add-resume | pass | c42917b58381 | bullet 20: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-20.log |
| S09.runtime-add-retry-failed | pass | c42917b58381 | bullet 19: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-19.log |
| S09.runtime-add-servers | pass | c42917b58381 | bullet 18: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-18.log |
| S09.schema-conversion | pass | c42917b58381 | bullet 1: pass; bullet 14: pass; bullet 16: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-01.log |
| S09.secret-refs-in-calls | pass | c42917b58381 | bullet 1: pass; bullet 16: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-01.log |
| S09.session-reuse | pass | c42917b58381 | bullet 1: pass; bullet 8: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-01.log |
| S09.startup-budget | pass | c42917b58381 | bullet 21: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-21.log |
| S09.static-auth | pass | c42917b58381 | bullet 9: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-09.log |
| S09.stdio-server | pass | c42917b58381 | bullet 1: pass; bullet 7: pass; bullet 16: pass; bullet 17: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-01.log |
| S09.tool-serialization | pass | c42917b58381 | bullet 14: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-14.log |
| S09.tools-list-changed | pass | c42917b58381 | bullet 1: pass; bullet 8: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S09/transcripts/S09-mcp-01.log |
| S20.automation-context | pass | c42917b58381 | bullet 8: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-08.log |
| S20.automation-headers | pass | c42917b58381 | bullet 8: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-08.log |
| S20.automation-kwargs | pass | c42917b58381 | bullet 8: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-08.log |
| S20.conversation-args | pass | c42917b58381 | bullet 1: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-01.log |
| S20.delegate-trace | pass | c42917b58381 | bullet 6: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-06.log |
| S20.enable-gate | pass | c42917b58381 | bullet 1: pass; bullet 3: pass; bullet 7: pass; bullet 8: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20-rerun2/transcripts/S20-observability-01.log |
| S20.env-conversation-defaults | pass | c42917b58381 | bullet 2: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-02.log |
| S20.external-entry | pass | c42917b58381 | bullet 2: pass; bullet 7: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20-rerun2/transcripts/S20-observability-02.log |
| S20.gateway-attribution | pass | c42917b58381 | bullet 11: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-11.log |
| S20.get-env | pass | c42917b58381 | bullet 8: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-08.log |
| S20.laminar-init | pass | c42917b58381 | bullet 3: pass; bullet 17: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-03.log |
| S20.lazy-import | pass | c42917b58381 | bullet 7: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20-rerun/transcripts/S20-observability-07.log |
| S20.llm-retry-log | pass | c42917b58381 | bullet 10: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-10.log |
| S20.llm-span | pass | c42917b58381 | bullet 4: pass; bullet 12: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-04.log |
| S20.llm-span-content | pass | c42917b58381 | bullet 5: pass; bullet 12: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-05.log |
| S20.logger-config | pass | c42917b58381 | bullet 9: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-09.log |
| S20.logger-quiet-thirdparty | pass | c42917b58381 | bullet 9: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-09.log |
| S20.otel-backend | pass | c42917b58381 | bullet 1: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-01.log |
| S20.parallel-span-context | pass | c42917b58381 | bullet 1: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-01.log |
| S20.rolling-log-view | pass | c42917b58381 | bullet 9: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-09.log |
| S20.root-span | pass | c42917b58381 | bullet 1: pass; bullet 12: pass; bullet 17: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-01.log |
| S20.step-and-tool-spans | pass | c42917b58381 | bullet 1: pass; bullet 12: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-01.log |
| S20.trajectory-capture | pass | c42917b58381 | bullet 13: pass; bullet 16: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-13.log |
| S20.trajectory-journal-lost | pass | c42917b58381 | bullet 15: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-15.log |
| S20.trajectory-model-calls | pass | c42917b58381 | bullet 16: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-16.log |
| S20.trajectory-resume | pass | c42917b58381 | bullet 13: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-13.log |
| S20.utility-operation-metadata | pass | c42917b58381 | bullet 4: pass | /tmp/claude-0/-home-user/7fbb225d-0555-50f3-9ca6-6140dfa884db/scratchpad/sdk/S20/transcripts/S20-observability-04.log |
