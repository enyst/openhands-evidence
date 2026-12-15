## Conflicting attempts

- S13.llm-analyzer: fail at 2026-12-15T09:52:07+00:00, fail at 2026-12-15T09:53:07+00:00, pass at 2026-12-15T09:53:23+00:00

## Checks

| Feature | Result | Revision | Note | Transcript |
|---|---|---|---|---|
| S01.context-overflow | fail | df6cba543ebc | bullet 22: pass; bullet 23: fail (block 1 exited 1); bullet 27: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-23.log |
| S01.malformed-tool-call | fail | df6cba543ebc | bullet 3: pass; bullet 4: fail (block 1 exited 1) | <scratch>/sdk/full/transcripts/S01-agent-loop-04.log |
| S02.error-mapping | fail | df6cba543ebc | bullet 14: pass; bullet 15: fail (block 1 exited 1); bullet 29: pass; bullet 10: pass | <scratch>/sdk/full/transcripts/S02-llm-core-15.log |
| S02.responses-reasoning | fail | df6cba543ebc | bullet 2: pass; bullet 4: fail (block 1 exited 1); bullet 30: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S02-llm-core-04.log |
| S02.streaming | fail | df6cba543ebc | bullet 3: pass; bullet 4: fail (block 1 exited 1); bullet 27: pass; bullet 28: pass | <scratch>/sdk/full/transcripts/S02-llm-core-04.log |
| S03.model-router-before-first-run | fail | df6cba543ebc | bullet 10: fail (block 1 exited 1) | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-10.log |
| S03.registry-stats-wiring | fail | df6cba543ebc | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 24: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-02.log |
| S04.goal-asked-branch | fail | df6cba543ebc | bullet 27: fail (block 1 exited 1) | <scratch>/sdk/full/transcripts/S04-local-conversation-27.log |
| S06.soft-vs-hard | fail | df6cba543ebc | bullet 10: pass; bullet 12: fail (block 1 exited 1); bullet 24: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-12.log |
| S06.summarizing-size | fail | df6cba543ebc | bullet 5: pass; bullet 12: fail (block 1 exited 1); bullet 13: fail (block 1 exited 1); bullet 20: pass; bullet 21: pass; bullet 24: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-12.log |
| S06.summary-llm-router | fail | df6cba543ebc | bullet 6: fail (block 1 exited 1) | <scratch>/sdk/full/transcripts/S06-context-condensers-06.log |
| S07.disabled-skills | fail | df6cba543ebc | bullet 5: pass; bullet 6: fail (block 1 exited 1) | <scratch>/sdk/full/transcripts/S07-skills-06.log |
| S07.installed-lifecycle | fail | df6cba543ebc | bullet 7: pass; bullet 15: fail (block 1 exited 1) | <scratch>/sdk/full/transcripts/S07-skills-15.log |
| S08.ambient-plugins | fail | df6cba543ebc | bullet 6: fail (block 1 exited 1); bullet 2: pass; bullet 7: pass; bullet 8: pass | <scratch>/sdk/full/transcripts/S07-skills-06.log |
| S08.conversation-attach | fail | df6cba543ebc | bullet 6: fail (block 1 exited 1); bullet 2: pass; bullet 4: pass; bullet 20: pass; bullet 21: pass | <scratch>/sdk/full/transcripts/S07-skills-06.log |
| S08.secret-expansion | fail | df6cba543ebc | bullet 3: fail (block 1 exited 1) | <scratch>/sdk/full/transcripts/S08-plugins-marketplace-03.log |
| S09.observation | fail | df6cba543ebc | bullet 1: pass; bullet 14: pass; bullet 15: fail (block 1 exited 1); bullet 16: pass; bullet 17: pass | <scratch>/sdk/full/transcripts/S09-mcp-15.log |
| S09.session-recovery | fail | df6cba543ebc | bullet 12: pass; bullet 13: fail (block 1 exited 1) | <scratch>/sdk/full/transcripts/S09-mcp-13.log |
| S09.startup-failure-tolerated | fail | df6cba543ebc | bullet 3: pass; bullet 4: fail (block 1 exited 1) | <scratch>/sdk/full/transcripts/S09-mcp-04.log |
| S10.command-exec | fail | df6cba543ebc | bullet 1: pass; bullet 5: fail (block 1 exited 1); bullet 6: pass; bullet 10: pass | <scratch>/sdk/full/transcripts/S10-hooks-05.log |
| S10.user-prompt-block | fail | df6cba543ebc | bullet 3: pass; bullet 4: fail (block 1 exited 1) | <scratch>/sdk/full/transcripts/S10-hooks-04.log |
| S10.user-prompt-context | fail | df6cba543ebc | bullet 1: pass; bullet 4: fail (block 1 exited 1); bullet 10: pass | <scratch>/sdk/full/transcripts/S10-hooks-04.log |
| S11.task-persistence | fail | df6cba543ebc | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 9: pass | <scratch>/sdk/full/transcripts/S11-subagents-delegation-02.log |
| S11.task-resume | fail | df6cba543ebc | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 13: pass | <scratch>/sdk/full/transcripts/S11-subagents-delegation-02.log |
| S13.confirm-approve-reject | fail | df6cba543ebc | bullet 1: pass; bullet 8: fail (block 1 exited 1); bullet 12: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S13-security-confirmation-08.log |
| S13.confirm-wait | fail | df6cba543ebc | bullet 1: pass; bullet 8: fail (block 1 exited 1) | <scratch>/sdk/full/transcripts/S13-security-confirmation-08.log |
| S13.mask-output | fail | df6cba543ebc | bullet 3: pass; bullet 4: fail (block 1 exited 1); bullet 5: pass; bullet 11: pass | <scratch>/sdk/full/transcripts/S13-security-confirmation-04.log |
| S13.secret-registry | fail | df6cba543ebc | bullet 3: pass; bullet 4: fail (block 1 exited 1) | <scratch>/sdk/full/transcripts/S13-security-confirmation-04.log |
| S14.apply-patch | fail | df6cba543ebc | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 16: pass; bullet 20: pass; bullet 23: pass; bullet 24: pass | <scratch>/sdk/full/transcripts/S14-core-tools-02.log |
| S14.gemini-file-tools | fail | df6cba543ebc | bullet 20: pass; bullet 21: fail (block 1 exited 1); bullet 23: pass; bullet 24: pass | <scratch>/sdk/full/transcripts/S14-core-tools-21.log |
| S14.glob | fail | df6cba543ebc | bullet 1: pass; bullet 16: pass; bullet 17: pass; bullet 18: fail (block 1 exited 1) | <scratch>/sdk/full/transcripts/S14-core-tools-18.log |
| S14.terminal-exec | fail | df6cba543ebc | bullet 1: pass; bullet 3: pass; bullet 4: pass; bullet 9: fail (block 1 exited 1); bullet 11: pass; bullet 22: pass; bullet 24: pass | <scratch>/sdk/full/transcripts/S14-core-tools-09.log |
| S14.terminal-input-encoding | fail | df6cba543ebc | bullet 3: pass; bullet 4: pass; bullet 6: fail (block 1 exited 1); bullet 10: pass | <scratch>/sdk/full/transcripts/S14-core-tools-06.log |
| S14.terminal-timeout | fail | df6cba543ebc | bullet 3: pass; bullet 4: pass; bullet 8: fail (block 1 exited 1) | <scratch>/sdk/full/transcripts/S14-core-tools-08.log |
| S17.schema-constraints | fail | df6cba543ebc | bullet 4: fail (block 1 exited 1) | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-04.log |
| S20.trajectory-export | fail | df6cba543ebc | bullet 13: pass; bullet 14: fail (block 1 exited 1) | <scratch>/sdk/full/transcripts/S20-observability-14.log |
| S21.npx-cache-warm | fail | df6cba543ebc | bullet 5: fail (block 1 exited 1) | <scratch>/sdk/full/transcripts/S21-acp-agent-05.log |
| S21.session-resume | fail | df6cba543ebc | bullet 3: pass; bullet 8: fail (block 1 exited 1) | <scratch>/sdk/full/transcripts/S21-acp-agent-08.log |
| S21.timeouts-retry | fail | df6cba543ebc | bullet 6: pass; bullet 7: pass; bullet 8: fail (block 1 exited 1) | <scratch>/sdk/full/transcripts/S21-acp-agent-08.log |
| S05.token-event | blocked | df6cba543ebc | bullet 12: blocked (bullet is labeled blocked) |  |
| S14.terminal-windows | blocked | df6cba543ebc | bullet 14: blocked (bullet is labeled blocked) |  |
| S15.chromium-detection | blocked | df6cba543ebc | bullet 3: blocked (block 1 is blocked (exit 3: a missing prerequisite)) | <scratch>/sdk/full/transcripts/S15-browser-03.log |
| S15.degrade-on-failure | blocked | df6cba543ebc | bullet 3: blocked (block 1 is blocked (exit 3: a missing prerequisite)) | <scratch>/sdk/full/transcripts/S15-browser-03.log |
| S15.recording-storage | blocked | df6cba543ebc | bullet 7: blocked (bullet is labeled blocked); bullet 10: blocked (bullet is labeled blocked) |  |
| S18.agent-sandbox | blocked | df6cba543ebc | bullet 13: blocked (bullet is labeled blocked) |  |
| S18.api-remote-lifecycle | blocked | df6cba543ebc | bullet 11: blocked (bullet is labeled blocked) |  |
| S18.api-remote-start | blocked | df6cba543ebc | bullet 11: blocked (bullet is labeled blocked) |  |
| S18.apptainer | blocked | df6cba543ebc | bullet 13: blocked (bullet is labeled blocked) |  |
| S18.cloud-sandbox | blocked | df6cba543ebc | bullet 11: blocked (bullet is labeled blocked) |  |
| S18.docker-dev-build | blocked | df6cba543ebc | bullet 10: blocked (bullet is labeled blocked) |  |
| S18.docker-lifecycle | blocked | df6cba543ebc | bullet 10: blocked (bullet is labeled blocked) |  |
| S18.docker-start | blocked | df6cba543ebc | bullet 10: blocked (bullet is labeled blocked) |  |
| S21.live-turn | blocked | df6cba543ebc | bullet 17: blocked (bullet is labeled blocked) |  |
| S01.ask-agent | pass | df6cba543ebc | bullet 20: pass; bullet 24: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-20.log |
| S01.async-step | pass | df6cba543ebc | bullet 18: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-18.log |
| S01.content-policy | pass | df6cba543ebc | bullet 3: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-03.log |
| S01.empty-reply-nudge | pass | df6cba543ebc | bullet 6: pass; bullet 7: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-06.log |
| S01.finish-truncates-batch | pass | df6cba543ebc | bullet 14: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-14.log |
| S01.image-input | pass | df6cba543ebc | bullet 19: pass; bullet 28: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S01-agent-loop-19.log |
| S01.image-non-vision | pass | df6cba543ebc | bullet 19: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-19.log |
| S01.iterative-refinement | pass | df6cba543ebc | bullet 26: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-26.log |
| S01.max-budget | pass | df6cba543ebc | bullet 9: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-09.log |
| S01.max-iterations | pass | df6cba543ebc | bullet 8: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-08.log |
| S01.message-continues-turn | pass | df6cba543ebc | bullet 5: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-05.log |
| S01.message-while-running | pass | df6cba543ebc | bullet 17: pass; bullet 18: pass; bullet 25: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-17.log |
| S01.parallel-resource-locks | pass | df6cba543ebc | bullet 15: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-15.log |
| S01.parallel-tools | pass | df6cba543ebc | bullet 14: pass; bullet 25: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-14.log |
| S01.response-dispatch | pass | df6cba543ebc | bullet 1: pass; bullet 2: pass; bullet 5: pass; bullet 24: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-01.log |
| S01.run-to-finish | pass | df6cba543ebc | bullet 1: pass; bullet 24: pass; bullet 27: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-01.log |
| S01.structured-output | pass | df6cba543ebc | bullet 21: pass; bullet 25: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-21.log |
| S01.stuck-detect | pass | df6cba543ebc | bullet 10: pass; bullet 25: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-10.log |
| S01.stuck-nudge | pass | df6cba543ebc | bullet 13: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-13.log |
| S01.stuck-recover | pass | df6cba543ebc | bullet 10: pass; bullet 11: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-10.log |
| S01.stuck-thresholds | pass | df6cba543ebc | bullet 12: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-12.log |
| S01.tool-exception | pass | df6cba543ebc | bullet 16: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-16.log |
| S01.unknown-tool | pass | df6cba543ebc | bullet 3: pass | <scratch>/sdk/full/transcripts/S01-agent-loop-03.log |
| S02.anthropic-thinking | pass | df6cba543ebc | bullet 7: pass; bullet 30: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S02-llm-core-07.log |
| S02.api-mode | pass | df6cba543ebc | bullet 1: pass; bullet 2: pass; bullet 27: pass | <scratch>/sdk/full/transcripts/S02-llm-core-01.log |
| S02.combined-metrics-model | pass | df6cba543ebc | bullet 26: pass | <scratch>/sdk/full/transcripts/S02-llm-core-26.log |
| S02.completion | pass | df6cba543ebc | bullet 1: pass; bullet 27: pass | <scratch>/sdk/full/transcripts/S02-llm-core-01.log |
| S02.context-window-guard | pass | df6cba543ebc | bullet 18: pass | <scratch>/sdk/full/transcripts/S02-llm-core-18.log |
| S02.conversation-stats | pass | df6cba543ebc | bullet 25: pass; bullet 28: pass | <scratch>/sdk/full/transcripts/S02-llm-core-25.log |
| S02.image-adapter-loss | pass | df6cba543ebc | bullet 22: pass | <scratch>/sdk/full/transcripts/S02-llm-core-22.log |
| S02.image-inline | pass | df6cba543ebc | bullet 20: pass | <scratch>/sdk/full/transcripts/S02-llm-core-20.log |
| S02.image-request-guard | pass | df6cba543ebc | bullet 21: pass | <scratch>/sdk/full/transcripts/S02-llm-core-21.log |
| S02.log-completions | pass | df6cba543ebc | bullet 1: pass; bullet 23: pass | <scratch>/sdk/full/transcripts/S02-llm-core-01.log |
| S02.message-formatting | pass | df6cba543ebc | bullet 19: pass; bullet 28: pass | <scratch>/sdk/full/transcripts/S02-llm-core-19.log |
| S02.metrics | pass | df6cba543ebc | bullet 1: pass; bullet 5: pass; bullet 25: pass; bullet 27: pass; bullet 28: pass | <scratch>/sdk/full/transcripts/S02-llm-core-01.log |
| S02.model-features | pass | df6cba543ebc | bullet 9: pass; bullet 10: pass | <scratch>/sdk/full/transcripts/S02-llm-core-09.log |
| S02.native-tool-calling | pass | df6cba543ebc | bullet 1: pass; bullet 11: pass | <scratch>/sdk/full/transcripts/S02-llm-core-01.log |
| S02.no-response-retry | pass | df6cba543ebc | bullet 13: pass | <scratch>/sdk/full/transcripts/S02-llm-core-13.log |
| S02.pricing-override | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S02-llm-core-01.log |
| S02.prompt-caching | pass | df6cba543ebc | bullet 7: pass; bullet 16: pass; bullet 17: pass | <scratch>/sdk/full/transcripts/S02-llm-core-07.log |
| S02.prompted-tool-calling | pass | df6cba543ebc | bullet 11: pass | <scratch>/sdk/full/transcripts/S02-llm-core-11.log |
| S02.reasoning-content | pass | df6cba543ebc | bullet 1: pass; bullet 3: pass | <scratch>/sdk/full/transcripts/S02-llm-core-01.log |
| S02.reasoning-options | pass | df6cba543ebc | bullet 9: pass | <scratch>/sdk/full/transcripts/S02-llm-core-09.log |
| S02.retries | pass | df6cba543ebc | bullet 12: pass | <scratch>/sdk/full/transcripts/S02-llm-core-12.log |
| S02.serialization | pass | df6cba543ebc | bullet 24: pass | <scratch>/sdk/full/transcripts/S02-llm-core-24.log |
| S02.stream-no-callback | pass | df6cba543ebc | bullet 3: pass | <scratch>/sdk/full/transcripts/S02-llm-core-03.log |
| S02.thinking-text-reply | pass | df6cba543ebc | bullet 8: pass | <scratch>/sdk/full/transcripts/S02-llm-core-08.log |
| S02.timeouts | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S02-llm-core-06.log |
| S02.token-count | pass | df6cba543ebc | bullet 18: pass | <scratch>/sdk/full/transcripts/S02-llm-core-18.log |
| S03.agent-llm-discovery | pass | df6cba543ebc | bullet 4: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-04.log |
| S03.fallback-metrics | pass | df6cba543ebc | bullet 11: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-11.log |
| S03.fallback-profile-resolution | pass | df6cba543ebc | bullet 11: pass; bullet 12: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-11.log |
| S03.fallback-skip | pass | df6cba543ebc | bullet 11: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-11.log |
| S03.fallback-transient | pass | df6cba543ebc | bullet 11: pass; bullet 25: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-11.log |
| S03.meta-profile-store | pass | df6cba543ebc | bullet 22: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-22.log |
| S03.model-router-add-route | pass | df6cba543ebc | bullet 8: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-08.log |
| S03.model-router-selection | pass | df6cba543ebc | bullet 7: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-07.log |
| S03.model-router-switch-replaces | pass | df6cba543ebc | bullet 9: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-09.log |
| S03.multimodal-router-images | pass | df6cba543ebc | bullet 5: pass; bullet 26: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-05.log |
| S03.multimodal-router-text | pass | df6cba543ebc | bullet 5: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-05.log |
| S03.profile-concurrency-limits | pass | df6cba543ebc | bullet 13: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-13.log |
| S03.profile-migration | pass | df6cba543ebc | bullet 13: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-13.log |
| S03.profile-save-load | pass | df6cba543ebc | bullet 13: pass; bullet 25: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-13.log |
| S03.profile-secrets | pass | df6cba543ebc | bullet 12: pass; bullet 13: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-12.log |
| S03.provider-connections | pass | df6cba543ebc | bullet 14: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-14.log |
| S03.random-router | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-06.log |
| S03.registry-crud | pass | df6cba543ebc | bullet 1: pass; bullet 25: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-01.log |
| S03.registry-independent-metrics | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-01.log |
| S03.route-task-to-model | pass | df6cba543ebc | bullet 20: pass; bullet 21: pass; bullet 26: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-20.log |
| S03.router-validation | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-06.log |
| S03.session-per-conversation | pass | df6cba543ebc | bullet 3: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-03.log |
| S03.subscription-login | pass | df6cba543ebc | bullet 23: pass; bullet 27: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-23.log |
| S03.subscription-requests | pass | df6cba543ebc | bullet 23: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-23.log |
| S03.switch-keeps-usage | pass | df6cba543ebc | bullet 17: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-17.log |
| S03.switch-llm-object | pass | df6cba543ebc | bullet 16: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-16.log |
| S03.switch-llm-tool | pass | df6cba543ebc | bullet 19: pass; bullet 26: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-19.log |
| S03.switch-profile | pass | df6cba543ebc | bullet 15: pass; bullet 24: pass; bullet 26: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-15.log |
| S03.switch-reasoning-effort | pass | df6cba543ebc | bullet 18: pass | <scratch>/sdk/full/transcripts/S03-llm-routing-profiles-18.log |
| S04.arun-interrupt | pass | df6cba543ebc | bullet 16: pass; bullet 37: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-16.log |
| S04.arun-pause-persisted | pass | df6cba543ebc | bullet 17: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-17.log |
| S04.ask-agent-usage-saved | pass | df6cba543ebc | bullet 5: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-05.log |
| S04.async-callback | pass | df6cba543ebc | bullet 15: pass; bullet 36: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-15.log |
| S04.callbacks | pass | df6cba543ebc | bullet 2: pass; bullet 8: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-02.log |
| S04.cancel-token | pass | df6cba543ebc | bullet 18: pass; bullet 37: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-18.log |
| S04.cipher-any-key | pass | df6cba543ebc | bullet 23: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-23.log |
| S04.close | pass | df6cba543ebc | bullet 11: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-11.log |
| S04.conversation-id | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-01.log |
| S04.conversation-sender | pass | df6cba543ebc | bullet 31: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-31.log |
| S04.custom-file-store | pass | df6cba543ebc | bullet 7: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-07.log |
| S04.factory | pass | df6cba543ebc | bullet 1: pass; bullet 35: pass; bullet 39: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S04-local-conversation-01.log |
| S04.final-response | pass | df6cba543ebc | bullet 29: pass; bullet 35: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-29.log |
| S04.fork | pass | df6cba543ebc | bullet 21: pass; bullet 37: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-21.log |
| S04.fork-branch | pass | df6cba543ebc | bullet 24: pass; bullet 37: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-24.log |
| S04.fork-keeps-secrets | pass | df6cba543ebc | bullet 22: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-22.log |
| S04.goal-asked | pass | df6cba543ebc | bullet 26: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-26.log |
| S04.goal-loop | pass | df6cba543ebc | bullet 25: pass; bullet 37: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-25.log |
| S04.interactive-terminal | pass | df6cba543ebc | bullet 28: pass; bullet 38: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-28.log |
| S04.pause | pass | df6cba543ebc | bullet 12: pass; bullet 13: pass; bullet 36: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-12.log |
| S04.pause-during-startup | pass | df6cba543ebc | bullet 14: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-14.log |
| S04.persist-events | pass | df6cba543ebc | bullet 2: pass; bullet 3: pass; bullet 36: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-02.log |
| S04.resolution-judge | pass | df6cba543ebc | bullet 34: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-34.log |
| S04.resolution-verdict | pass | df6cba543ebc | bullet 33: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-33.log |
| S04.resume | pass | df6cba543ebc | bullet 2: pass; bullet 4: pass; bullet 35: pass; bullet 36: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-02.log |
| S04.resume-agent-compat | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-06.log |
| S04.run-error | pass | df6cba543ebc | bullet 9: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-09.log |
| S04.run-full-disk | pass | df6cba543ebc | bullet 10: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-10.log |
| S04.secrets-constructor | pass | df6cba543ebc | bullet 19: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-19.log |
| S04.secrets-masking | pass | df6cba543ebc | bullet 19: pass; bullet 36: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-19.log |
| S04.secrets-update | pass | df6cba543ebc | bullet 19: pass; bullet 36: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-19.log |
| S04.stats | pass | df6cba543ebc | bullet 30: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-30.log |
| S04.title-and-tags | pass | df6cba543ebc | bullet 29: pass; bullet 37: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-29.log |
| S04.turn-pickup | pass | df6cba543ebc | bullet 32: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-32.log |
| S04.visualizer-custom | pass | df6cba543ebc | bullet 20: pass; bullet 37: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-20.log |
| S04.visualizer-default | pass | df6cba543ebc | bullet 20: pass; bullet 36: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-20.log |
| S05.completion-log-event | pass | df6cba543ebc | bullet 3: pass | <scratch>/sdk/full/transcripts/S05-events-03.log |
| S05.error-classification | pass | df6cba543ebc | bullet 3: pass; bullet 4: pass; bullet 5: pass | <scratch>/sdk/full/transcripts/S05-events-03.log |
| S05.event-base | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S05-events-01.log |
| S05.event-cache | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S05-events-01.log |
| S05.event-log-append | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S05-events-06.log |
| S05.event-log-files | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S05-events-01.log |
| S05.event-log-recovery | pass | df6cba543ebc | bullet 3: pass; bullet 7: pass | <scratch>/sdk/full/transcripts/S04-local-conversation-03.log |
| S05.event-tree | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S05-events-01.log |
| S05.events-to-messages | pass | df6cba543ebc | bullet 1: pass; bullet 2: pass; bullet 8: pass; bullet 10: pass | <scratch>/sdk/full/transcripts/S05-events-01.log |
| S05.json-roundtrip | pass | df6cba543ebc | bullet 1: pass; bullet 8: pass; bullet 9: pass | <scratch>/sdk/full/transcripts/S05-events-01.log |
| S05.openai-format | pass | df6cba543ebc | bullet 1: pass; bullet 8: pass; bullet 9: pass | <scratch>/sdk/full/transcripts/S05-events-01.log |
| S05.resume-transcript | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S05-events-01.log |
| S05.streaming-delta | pass | df6cba543ebc | bullet 3: pass | <scratch>/sdk/full/transcripts/S05-events-03.log |
| S05.system-prompt-blocks | pass | df6cba543ebc | bullet 11: pass | <scratch>/sdk/full/transcripts/S05-events-11.log |
| S05.to-llm-message | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S05-events-01.log |
| S05.unmatched-actions | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S05-events-01.log |
| S05.visualize | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S05-events-01.log |
| S06.condense-pending-action | pass | df6cba543ebc | bullet 16: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-16.log |
| S06.condenser-resume | pass | df6cba543ebc | bullet 18: pass; bullet 21: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-18.log |
| S06.context-datetime | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-01.log |
| S06.context-overflow-request | pass | df6cba543ebc | bullet 17: pass; bullet 24: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-17.log |
| S06.context-secrets | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-01.log |
| S06.context-skills | pass | df6cba543ebc | bullet 1: pass; bullet 23: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-01.log |
| S06.context-suffixes | pass | df6cba543ebc | bullet 1: pass; bullet 23: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-01.log |
| S06.hard-reset | pass | df6cba543ebc | bullet 14: pass; bullet 24: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-14.log |
| S06.manual-condense | pass | df6cba543ebc | bullet 15: pass; bullet 20: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-15.log |
| S06.memory-load | pass | df6cba543ebc | bullet 4: pass; bullet 22: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-04.log |
| S06.memory-write-path | pass | df6cba543ebc | bullet 4: pass; bullet 22: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-04.log |
| S06.noop-condenser | pass | df6cba543ebc | bullet 8: pass; bullet 19: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-08.log |
| S06.observation-dispositions | pass | df6cba543ebc | bullet 9: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-09.log |
| S06.persona-soul | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-02.log |
| S06.pipeline-condenser | pass | df6cba543ebc | bullet 19: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-19.log |
| S06.project-prompt-edits | pass | df6cba543ebc | bullet 3: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-03.log |
| S06.summarizing-reasons | pass | df6cba543ebc | bullet 8: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-08.log |
| S06.summarizing-tokens | pass | df6cba543ebc | bullet 7: pass; bullet 11: pass; bullet 24: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-07.log |
| S06.summary-llm-streaming | pass | df6cba543ebc | bullet 5: pass; bullet 21: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-05.log |
| S06.summary-only-reset | pass | df6cba543ebc | bullet 11: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-11.log |
| S06.system-prompt-custom | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-02.log |
| S06.system-prompt-model-specific | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-02.log |
| S06.system-prompt-registry | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-02.log |
| S06.view | pass | df6cba543ebc | bullet 5: pass; bullet 8: pass | <scratch>/sdk/full/transcripts/S06-context-condensers-05.log |
| S06.view-atomicity | pass | df6cba543ebc | bullet 2: pass; bullet 5: pass; bullet 20: pass; bullet 25: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S05-events-02.log |
| S07.agentskills-load | pass | df6cba543ebc | bullet 2: pass; bullet 14: pass | <scratch>/sdk/full/transcripts/S07-skills-02.log |
| S07.agentskills-trigger | pass | df6cba543ebc | bullet 2: pass; bullet 14: pass | <scratch>/sdk/full/transcripts/S07-skills-02.log |
| S07.available-skills-prompt | pass | df6cba543ebc | bullet 2: pass; bullet 3: pass; bullet 12: pass; bullet 17: pass | <scratch>/sdk/full/transcripts/S07-skills-02.log |
| S07.disable-model-invocation | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S07-skills-02.log |
| S07.inline-commands | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S07-skills-02.log |
| S07.invoke-skill-autoattach | pass | df6cba543ebc | bullet 2: pass; bullet 12: pass; bullet 14: pass | <scratch>/sdk/full/transcripts/S07-skills-02.log |
| S07.invoke-skill-run | pass | df6cba543ebc | bullet 2: pass; bullet 12: pass; bullet 17: pass | <scratch>/sdk/full/transcripts/S07-skills-02.log |
| S07.keyword-trigger | pass | df6cba543ebc | bullet 1: pass; bullet 13: pass | <scratch>/sdk/full/transcripts/S07-skills-01.log |
| S07.load-project-flag | pass | df6cba543ebc | bullet 5: pass | <scratch>/sdk/full/transcripts/S07-skills-05.log |
| S07.marketplace-install | pass | df6cba543ebc | bullet 7: pass; bullet 8: pass; bullet 16: pass | <scratch>/sdk/full/transcripts/S07-skills-07.log |
| S07.merge-precedence | pass | df6cba543ebc | bullet 5: pass | <scratch>/sdk/full/transcripts/S07-skills-05.log |
| S07.message-suffixes | pass | df6cba543ebc | bullet 1: pass; bullet 13: pass | <scratch>/sdk/full/transcripts/S07-skills-01.log |
| S07.path-rules | pass | df6cba543ebc | bullet 4: pass | <scratch>/sdk/full/transcripts/S07-skills-04.log |
| S07.project-skills | pass | df6cba543ebc | bullet 5: pass | <scratch>/sdk/full/transcripts/S07-skills-05.log |
| S07.public-skills | pass | df6cba543ebc | bullet 9: pass; bullet 10: pass; bullet 13: pass | <scratch>/sdk/full/transcripts/S07-skills-09.log |
| S07.public-skills-switch | pass | df6cba543ebc | bullet 11: pass | <scratch>/sdk/full/transcripts/S07-skills-11.log |
| S07.repo-skill-always-on | pass | df6cba543ebc | bullet 1: pass; bullet 13: pass | <scratch>/sdk/full/transcripts/S07-skills-01.log |
| S07.resources | pass | df6cba543ebc | bullet 2: pass; bullet 14: pass | <scratch>/sdk/full/transcripts/S07-skills-02.log |
| S07.serialization | pass | df6cba543ebc | bullet 1: pass; bullet 2: pass | <scratch>/sdk/full/transcripts/S07-skills-01.log |
| S07.skill-mcp-json | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S07-skills-02.log |
| S07.task-trigger | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S07-skills-01.log |
| S07.trigger-once | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S07-skills-01.log |
| S07.user-skills | pass | df6cba543ebc | bullet 5: pass | <scratch>/sdk/full/transcripts/S07-skills-05.log |
| S08.agent-plugins-layout | pass | df6cba543ebc | bullet 1: pass; bullet 21: pass | <scratch>/sdk/full/transcripts/S08-plugins-marketplace-01.log |
| S08.agent-plugins-mcp | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S08-plugins-marketplace-01.log |
| S08.claude-code-layout | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S08-plugins-marketplace-01.log |
| S08.commands-as-skills | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S08-plugins-marketplace-01.log |
| S08.fetch-cache | pass | df6cba543ebc | bullet 4: pass; bullet 5: pass; bullet 6: pass; bullet 20: pass | <scratch>/sdk/full/transcripts/S08-plugins-marketplace-04.log |
| S08.installation-manager | pass | df6cba543ebc | bullet 10: pass | <scratch>/sdk/full/transcripts/S08-plugins-marketplace-10.log |
| S08.installed-plugins | pass | df6cba543ebc | bullet 7: pass; bullet 9: pass; bullet 20: pass | <scratch>/sdk/full/transcripts/S08-plugins-marketplace-07.log |
| S08.load-plugin-runtime | pass | df6cba543ebc | bullet 14: pass | <scratch>/sdk/full/transcripts/S08-plugins-marketplace-14.log |
| S08.marketplace-auto-load | pass | df6cba543ebc | bullet 13: pass | <scratch>/sdk/full/transcripts/S08-plugins-marketplace-13.log |
| S08.marketplace-catalog | pass | df6cba543ebc | bullet 15: pass; bullet 16: pass | <scratch>/sdk/full/transcripts/S08-plugins-marketplace-15.log |
| S08.marketplace-catalog-kinds | pass | df6cba543ebc | bullet 15: pass | <scratch>/sdk/full/transcripts/S08-plugins-marketplace-15.log |
| S08.marketplace-import-path | pass | df6cba543ebc | bullet 19: pass | <scratch>/sdk/full/transcripts/S08-plugins-marketplace-19.log |
| S08.marketplace-manifest | pass | df6cba543ebc | bullet 11: pass; bullet 22: pass | <scratch>/sdk/full/transcripts/S08-plugins-marketplace-11.log |
| S08.marketplace-registry | pass | df6cba543ebc | bullet 12: pass | <scratch>/sdk/full/transcripts/S08-plugins-marketplace-12.log |
| S08.merge-semantics | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S08-plugins-marketplace-01.log |
| S08.path-containment | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S08-plugins-marketplace-01.log |
| S08.plugin-agents | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S08-plugins-marketplace-02.log |
| S08.resolved-refs | pass | df6cba543ebc | bullet 2: pass; bullet 20: pass | <scratch>/sdk/full/transcripts/S08-plugins-marketplace-02.log |
| S08.source-parsing | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S08-plugins-marketplace-01.log |
| S08.strict-fetch | pass | df6cba543ebc | bullet 17: pass; bullet 18: pass | <scratch>/sdk/full/transcripts/S08-plugins-marketplace-17.log |
| S09.argument-validation | pass | df6cba543ebc | bullet 1: pass; bullet 14: pass | <scratch>/sdk/full/transcripts/S09-mcp-01.log |
| S09.config-model | pass | df6cba543ebc | bullet 14: pass | <scratch>/sdk/full/transcripts/S09-mcp-14.log |
| S09.config-secrets | pass | df6cba543ebc | bullet 1: pass; bullet 14: pass | <scratch>/sdk/full/transcripts/S09-mcp-01.log |
| S09.config-var-expansion | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S09-mcp-01.log |
| S09.enabled-flag | pass | df6cba543ebc | bullet 5: pass | <scratch>/sdk/full/transcripts/S09-mcp-05.log |
| S09.filter-tools-regex | pass | df6cba543ebc | bullet 2: pass; bullet 17: pass | <scratch>/sdk/full/transcripts/S09-mcp-02.log |
| S09.http-sse-server | pass | df6cba543ebc | bullet 7: pass | <scratch>/sdk/full/transcripts/S09-mcp-07.log |
| S09.listing-timeout | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S09-mcp-06.log |
| S09.oauth | pass | df6cba543ebc | bullet 10: pass; bullet 11: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S09-mcp-10.log |
| S09.protocol-negotiation | pass | df6cba543ebc | bullet 8: pass | <scratch>/sdk/full/transcripts/S09-mcp-08.log |
| S09.runtime-add-resume | pass | df6cba543ebc | bullet 20: pass | <scratch>/sdk/full/transcripts/S09-mcp-20.log |
| S09.runtime-add-retry-failed | pass | df6cba543ebc | bullet 19: pass | <scratch>/sdk/full/transcripts/S09-mcp-19.log |
| S09.runtime-add-servers | pass | df6cba543ebc | bullet 18: pass | <scratch>/sdk/full/transcripts/S09-mcp-18.log |
| S09.schema-conversion | pass | df6cba543ebc | bullet 1: pass; bullet 14: pass; bullet 16: pass | <scratch>/sdk/full/transcripts/S09-mcp-01.log |
| S09.secret-refs-in-calls | pass | df6cba543ebc | bullet 1: pass; bullet 16: pass | <scratch>/sdk/full/transcripts/S09-mcp-01.log |
| S09.session-reuse | pass | df6cba543ebc | bullet 1: pass; bullet 8: pass | <scratch>/sdk/full/transcripts/S09-mcp-01.log |
| S09.startup-budget | pass | df6cba543ebc | bullet 21: pass | <scratch>/sdk/full/transcripts/S09-mcp-21.log |
| S09.static-auth | pass | df6cba543ebc | bullet 9: pass | <scratch>/sdk/full/transcripts/S09-mcp-09.log |
| S09.stdio-server | pass | df6cba543ebc | bullet 1: pass; bullet 7: pass; bullet 16: pass; bullet 17: pass | <scratch>/sdk/full/transcripts/S09-mcp-01.log |
| S09.tool-serialization | pass | df6cba543ebc | bullet 14: pass | <scratch>/sdk/full/transcripts/S09-mcp-14.log |
| S09.tools-list-changed | pass | df6cba543ebc | bullet 1: pass; bullet 8: pass | <scratch>/sdk/full/transcripts/S09-mcp-01.log |
| S10.agent-hook | pass | df6cba543ebc | bullet 7: pass; bullet 11: pass | <scratch>/sdk/full/transcripts/S10-hooks-07.log |
| S10.async-hooks | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S10-hooks-01.log |
| S10.blocked-state-persistence | pass | df6cba543ebc | bullet 3: pass | <scratch>/sdk/full/transcripts/S10-hooks-03.log |
| S10.config-discovery | pass | df6cba543ebc | bullet 1: pass; bullet 6: pass | <scratch>/sdk/full/transcripts/S10-hooks-01.log |
| S10.config-format | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S10-hooks-06.log |
| S10.definition-validation | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S10-hooks-06.log |
| S10.execution-events | pass | df6cba543ebc | bullet 1: pass; bullet 11: pass | <scratch>/sdk/full/transcripts/S10-hooks-01.log |
| S10.exit-codes | pass | df6cba543ebc | bullet 1: pass; bullet 6: pass | <scratch>/sdk/full/transcripts/S10-hooks-01.log |
| S10.llm-follows-switch | pass | df6cba543ebc | bullet 7: pass | <scratch>/sdk/full/transcripts/S10-hooks-07.log |
| S10.matcher | pass | df6cba543ebc | bullet 1: pass; bullet 6: pass | <scratch>/sdk/full/transcripts/S10-hooks-01.log |
| S10.plugin-hooks-merge | pass | df6cba543ebc | bullet 8: pass | <scratch>/sdk/full/transcripts/S10-hooks-08.log |
| S10.plugin-hooks-reload-once | pass | df6cba543ebc | bullet 9: pass | <scratch>/sdk/full/transcripts/S10-hooks-09.log |
| S10.post-tool-use | pass | df6cba543ebc | bullet 1: pass; bullet 10: pass | <scratch>/sdk/full/transcripts/S10-hooks-01.log |
| S10.pre-tool-use-block | pass | df6cba543ebc | bullet 1: pass; bullet 10: pass | <scratch>/sdk/full/transcripts/S10-hooks-01.log |
| S10.prompt-hook | pass | df6cba543ebc | bullet 7: pass; bullet 12: pass | <scratch>/sdk/full/transcripts/S10-hooks-07.log |
| S10.session-end-on-close | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S10-hooks-01.log |
| S10.session-start | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S10-hooks-01.log |
| S10.stop-hook | pass | df6cba543ebc | bullet 1: pass; bullet 2: pass; bullet 10: pass; bullet 11: pass | <scratch>/sdk/full/transcripts/S10-hooks-01.log |
| S11.builtin-agents | pass | df6cba543ebc | bullet 7: pass; bullet 9: pass; bullet 14: pass | <scratch>/sdk/full/transcripts/S11-subagents-delegation-07.log |
| S11.conversation-autoregister | pass | df6cba543ebc | bullet 9: pass | <scratch>/sdk/full/transcripts/S11-subagents-delegation-09.log |
| S11.definition-factory | pass | df6cba543ebc | bullet 6: pass; bullet 15: pass | <scratch>/sdk/full/transcripts/S11-subagents-delegation-06.log |
| S11.definition-model | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S11-subagents-delegation-06.log |
| S11.delegation-visualizer | pass | df6cba543ebc | bullet 13: pass | <scratch>/sdk/full/transcripts/S11-subagents-delegation-13.log |
| S11.factory-info | pass | df6cba543ebc | bullet 7: pass; bullet 8: pass | <scratch>/sdk/full/transcripts/S11-subagents-delegation-07.log |
| S11.file-discovery | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S11-subagents-delegation-06.log |
| S11.file-precedence | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S11-subagents-delegation-06.log |
| S11.markdown-schema | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S11-subagents-delegation-06.log |
| S11.plugin-agents | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S11-subagents-delegation-06.log |
| S11.register-if-absent | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S11-subagents-delegation-06.log |
| S11.register-programmatic | pass | df6cba543ebc | bullet 1: pass; bullet 6: pass; bullet 14: pass | <scratch>/sdk/full/transcripts/S11-subagents-delegation-01.log |
| S11.sub-agent-scope | pass | df6cba543ebc | bullet 12: pass | <scratch>/sdk/full/transcripts/S11-subagents-delegation-12.log |
| S11.task-confirmation | pass | df6cba543ebc | bullet 10: pass; bullet 11: pass | <scratch>/sdk/full/transcripts/S11-subagents-delegation-10.log |
| S11.task-errors | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S11-subagents-delegation-01.log |
| S11.task-hooks | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S11-subagents-delegation-01.log |
| S11.task-limits | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S11-subagents-delegation-01.log |
| S11.task-metrics | pass | df6cba543ebc | bullet 1: pass; bullet 14: pass | <scratch>/sdk/full/transcripts/S11-subagents-delegation-01.log |
| S11.task-observability | pass | df6cba543ebc | bullet 3: pass; bullet 5: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S11-subagents-delegation-03.log |
| S11.task-run | pass | df6cba543ebc | bullet 1: pass; bullet 13: pass | <scratch>/sdk/full/transcripts/S11-subagents-delegation-01.log |
| S11.task-secrets | pass | df6cba543ebc | bullet 4: pass | <scratch>/sdk/full/transcripts/S11-subagents-delegation-04.log |
| S12.api-evaluate | pass | df6cba543ebc | bullet 3: pass; bullet 5: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S12-critic-03.log |
| S12.api-followup-prompt | pass | df6cba543ebc | bullet 1: pass; bullet 3: pass | <scratch>/sdk/full/transcripts/S12-critic-01.log |
| S12.api-key-handling | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S12-critic-01.log |
| S12.chat-template | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S12-critic-01.log |
| S12.critic-display | pass | df6cba543ebc | bullet 1: pass; bullet 3: pass | <scratch>/sdk/full/transcripts/S12-critic-01.log |
| S12.critic-result | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S12-critic-01.log |
| S12.custom-refine-policy | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S12-critic-01.log |
| S12.end-to-end-refinement | pass | df6cba543ebc | bullet 3: pass; bullet 4: pass; bullet 5: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S12-critic-03.log |
| S12.eval-mode | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S12-critic-02.log |
| S12.refinement-config | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S12-critic-01.log |
| S12.refinement-decision | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S12-critic-02.log |
| S12.refinement-followup | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S12-critic-02.log |
| S12.result-on-events | pass | df6cba543ebc | bullet 2: pass; bullet 4: pass | <scratch>/sdk/full/transcripts/S12-critic-02.log |
| S12.rule-critics | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S12-critic-01.log |
| S12.settings-critic | pass | df6cba543ebc | bullet 1: pass; bullet 3: pass | <scratch>/sdk/full/transcripts/S12-critic-01.log |
| S13.analysis-event | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S13-security-confirmation-01.log |
| S13.ensemble | pass | df6cba543ebc | bullet 2: pass; bullet 10: pass | <scratch>/sdk/full/transcripts/S13-security-confirmation-02.log |
| S13.grayswan | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S13-security-confirmation-02.log |
| S13.llm-analyzer | pass | df6cba543ebc | bullet 1: pass; bullet 8: pass; bullet 12: blocked (bullet is labeled blocked) | <scratch>/sdk/rerun-S13-2/transcripts/S13-security-confirmation-01.log |
| S13.mask-async | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S13-security-confirmation-06.log |
| S13.mask-models | pass | df6cba543ebc | bullet 3: pass | <scratch>/sdk/full/transcripts/S13-security-confirmation-03.log |
| S13.mask-thinking | pass | df6cba543ebc | bullet 7: pass | <scratch>/sdk/full/transcripts/S13-security-confirmation-07.log |
| S13.mask-tool-output | pass | df6cba543ebc | bullet 3: pass | <scratch>/sdk/full/transcripts/S13-security-confirmation-03.log |
| S13.pattern-analyzer | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S13-security-confirmation-02.log |
| S13.policies | pass | df6cba543ebc | bullet 2: pass; bullet 10: pass | <scratch>/sdk/full/transcripts/S13-security-confirmation-02.log |
| S13.policy-rails | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S13-security-confirmation-02.log |
| S13.risk-extraction | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S13-security-confirmation-01.log |
| S13.risk-levels | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S13-security-confirmation-02.log |
| S13.secret-injection | pass | df6cba543ebc | bullet 3: pass; bullet 11: pass | <scratch>/sdk/full/transcripts/S13-security-confirmation-03.log |
| S13.secret-sources | pass | df6cba543ebc | bullet 3: pass | <scratch>/sdk/full/transcripts/S13-security-confirmation-03.log |
| S13.security-policy-prompt | pass | df6cba543ebc | bullet 1: pass; bullet 9: pass | <scratch>/sdk/full/transcripts/S13-security-confirmation-01.log |
| S13.settings-security | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S13-security-confirmation-02.log |
| S13.toolshield | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S13-security-confirmation-02.log |
| S14.file-editor-edit | pass | df6cba543ebc | bullet 15: pass; bullet 22: pass; bullet 24: pass | <scratch>/sdk/full/transcripts/S14-core-tools-15.log |
| S14.file-editor-validation | pass | df6cba543ebc | bullet 15: pass | <scratch>/sdk/full/transcripts/S14-core-tools-15.log |
| S14.file-editor-view | pass | df6cba543ebc | bullet 15: pass; bullet 24: pass | <scratch>/sdk/full/transcripts/S14-core-tools-15.log |
| S14.grep | pass | df6cba543ebc | bullet 1: pass; bullet 16: pass; bullet 19: pass | <scratch>/sdk/full/transcripts/S14-core-tools-01.log |
| S14.preset-default | pass | df6cba543ebc | bullet 20: pass | <scratch>/sdk/full/transcripts/S14-core-tools-20.log |
| S14.preset-gpt5-gemini | pass | df6cba543ebc | bullet 20: pass; bullet 23: pass | <scratch>/sdk/full/transcripts/S14-core-tools-20.log |
| S14.shared-working-dir | pass | df6cba543ebc | bullet 1: pass; bullet 22: pass | <scratch>/sdk/full/transcripts/S14-core-tools-01.log |
| S14.terminal-backend-select | pass | df6cba543ebc | bullet 3: pass; bullet 4: pass; bullet 7: pass | <scratch>/sdk/full/transcripts/S14-core-tools-03.log |
| S14.terminal-cleanup | pass | df6cba543ebc | bullet 3: pass; bullet 4: pass | <scratch>/sdk/full/transcripts/S14-core-tools-03.log |
| S14.terminal-env | pass | df6cba543ebc | bullet 3: pass; bullet 4: pass | <scratch>/sdk/full/transcripts/S14-core-tools-03.log |
| S14.terminal-interactive | pass | df6cba543ebc | bullet 3: pass; bullet 5: pass; bullet 24: pass | <scratch>/sdk/full/transcripts/S14-core-tools-03.log |
| S14.terminal-metadata | pass | df6cba543ebc | bullet 3: pass; bullet 4: pass | <scratch>/sdk/full/transcripts/S14-core-tools-03.log |
| S14.terminal-observation-wait-cap | pass | df6cba543ebc | bullet 12: pass; bullet 13: pass | <scratch>/sdk/full/transcripts/S14-core-tools-12.log |
| S14.terminal-output-truncation | pass | df6cba543ebc | bullet 3: pass; bullet 4: pass | <scratch>/sdk/full/transcripts/S14-core-tools-03.log |
| S14.terminal-pane-pool | pass | df6cba543ebc | bullet 4: pass; bullet 5: pass | <scratch>/sdk/full/transcripts/S14-core-tools-04.log |
| S14.terminal-reset | pass | df6cba543ebc | bullet 3: pass; bullet 4: pass; bullet 7: pass | <scratch>/sdk/full/transcripts/S14-core-tools-03.log |
| S14.terminal-secret-masking | pass | df6cba543ebc | bullet 3: pass; bullet 4: pass | <scratch>/sdk/full/transcripts/S14-core-tools-03.log |
| S14.terminal-shell-exit | pass | df6cba543ebc | bullet 12: pass | <scratch>/sdk/full/transcripts/S14-core-tools-12.log |
| S14.tool-output-masking | pass | df6cba543ebc | bullet 15: pass; bullet 16: pass | <scratch>/sdk/full/transcripts/S14-core-tools-15.log |
| S15.action-routing | pass | df6cba543ebc | bullet 1: pass; bullet 6: pass | <scratch>/sdk/full/transcripts/S15-browser-01.log |
| S15.cleanup | pass | df6cba543ebc | bullet 1: pass; bullet 4: pass; bullet 6: pass | <scratch>/sdk/full/transcripts/S15-browser-01.log |
| S15.executor-config | pass | df6cba543ebc | bullet 5: pass | <scratch>/sdk/full/transcripts/S15-browser-05.log |
| S15.interact | pass | df6cba543ebc | bullet 1: pass; bullet 9: pass | <scratch>/sdk/full/transcripts/S15-browser-01.log |
| S15.navigate-and-read | pass | df6cba543ebc | bullet 1: pass; bullet 9: pass; bullet 10: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S15-browser-01.log |
| S15.observation | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S15-browser-01.log |
| S15.preset-browser | pass | df6cba543ebc | bullet 8: pass | <scratch>/sdk/full/transcripts/S15-browser-08.log |
| S15.prompt-guidance | pass | df6cba543ebc | bullet 1: pass; bullet 3: blocked (block 1 is blocked (exit 3: a missing prerequisite)) | <scratch>/sdk/full/transcripts/S15-browser-01.log |
| S15.recording-start-stop | pass | df6cba543ebc | bullet 1: pass; bullet 7: blocked (bullet is labeled blocked); bullet 10: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S15-browser-01.log |
| S15.session-recovery | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S15-browser-06.log |
| S15.shared-executor | pass | df6cba543ebc | bullet 4: pass | <scratch>/sdk/full/transcripts/S15-browser-04.log |
| S15.storage | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S15-browser-01.log |
| S15.tabs | pass | df6cba543ebc | bullet 1: pass; bullet 2: pass | <scratch>/sdk/full/transcripts/S15-browser-01.log |
| S15.toolset-create | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S15-browser-01.log |
| S16.ask-user-answer | pass | df6cba543ebc | bullet 16: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-16.log |
| S16.ask-user-chat-reply | pass | df6cba543ebc | bullet 16: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-16.log |
| S16.ask-user-holds-completion | pass | df6cba543ebc | bullet 16: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-16.log |
| S16.ask-user-tool | pass | df6cba543ebc | bullet 16: pass; bullet 17: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-16.log |
| S16.conversation-mention-link | pass | df6cba543ebc | bullet 15: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-15.log |
| S16.conversation-mention-tools | pass | df6cba543ebc | bullet 15: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-15.log |
| S16.message-edit-event | pass | df6cba543ebc | bullet 13: pass; bullet 14: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-13.log |
| S16.message-edit-llm-view | pass | df6cba543ebc | bullet 13: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-13.log |
| S16.message-edit-tool | pass | df6cba543ebc | bullet 13: pass; bullet 14: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-13.log |
| S16.oracle-consult | pass | df6cba543ebc | bullet 4: pass; bullet 8: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-04.log |
| S16.oracle-errors | pass | df6cba543ebc | bullet 4: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-04.log |
| S16.oracle-tool | pass | df6cba543ebc | bullet 4: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-04.log |
| S16.plan-edit-restriction | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-02.log |
| S16.plan-file-headers | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-02.log |
| S16.plan-file-location | pass | df6cba543ebc | bullet 2: pass; bullet 3: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-02.log |
| S16.plan-then-execute | pass | df6cba543ebc | bullet 2: pass; bullet 7: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-02.log |
| S16.planning-agent | pass | df6cba543ebc | bullet 2: pass; bullet 7: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-02.log |
| S16.planning-tools | pass | df6cba543ebc | bullet 2: pass; bullet 3: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-02.log |
| S16.reactions | pass | df6cba543ebc | bullet 11: pass; bullet 12: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-11.log |
| S16.task-tracker-persistence | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-01.log |
| S16.task-tracker-plan-view | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-01.log |
| S16.tom-consult | pass | df6cba543ebc | bullet 5: pass; bullet 9: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-05.log |
| S16.tom-sleeptime | pass | df6cba543ebc | bullet 5: pass; bullet 9: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-05.log |
| S16.tom-storage-root | pass | df6cba543ebc | bullet 5: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-05.log |
| S16.workflow-errors-and-output | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-06.log |
| S16.workflow-fan-out | pass | df6cba543ebc | bullet 6: pass; bullet 10: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-06.log |
| S16.workflow-lifecycle | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-06.log |
| S16.workflow-pipeline | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-06.log |
| S16.workflow-script-validation | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-06.log |
| S16.workflow-toolset | pass | df6cba543ebc | bullet 6: pass; bullet 10: pass | <scratch>/sdk/full/transcripts/S16-planning-workflow-tools-06.log |
| S17.agent-tool-init | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-06.log |
| S17.annotations-and-resources | pass | df6cba543ebc | bullet 1: pass; bullet 3: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-01.log |
| S17.auto-naming | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-02.log |
| S17.auto-registration | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-02.log |
| S17.catalog | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-02.log |
| S17.client-tool-ack | pass | df6cba543ebc | bullet 7: pass; bullet 10: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-07.log |
| S17.client-tool-registration | pass | df6cba543ebc | bullet 8: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-08.log |
| S17.client-tool-schema | pass | df6cba543ebc | bullet 7: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-07.log |
| S17.client-tool-spec | pass | df6cba543ebc | bullet 8: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-08.log |
| S17.client-tools-conversation | pass | df6cba543ebc | bullet 7: pass; bullet 8: pass; bullet 10: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-07.log |
| S17.custom-tool-definition | pass | df6cba543ebc | bullet 1: pass; bullet 3: pass; bullet 9: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-01.log |
| S17.execute-tool | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-01.log |
| S17.injected-fields | pass | df6cba543ebc | bullet 3: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-03.log |
| S17.llm-schemas | pass | df6cba543ebc | bullet 3: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-03.log |
| S17.module-qualnames | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-02.log |
| S17.output-coercion | pass | df6cba543ebc | bullet 3: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-03.log |
| S17.py-type | pass | df6cba543ebc | bullet 3: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-03.log |
| S17.register-tool | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-02.log |
| S17.resolve-tool | pass | df6cba543ebc | bullet 1: pass; bullet 2: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-01.log |
| S17.schema-serialization | pass | df6cba543ebc | bullet 3: pass; bullet 5: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-03.log |
| S17.tool-set | pass | df6cba543ebc | bullet 1: pass; bullet 9: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-01.log |
| S17.tool-spec | pass | df6cba543ebc | bullet 1: pass; bullet 2: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-01.log |
| S17.usability | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S17-custom-and-client-tools-02.log |
| S18.async-remote | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S18-workspace-backends-02.log |
| S18.cloud-automation-tags | pass | df6cba543ebc | bullet 8: pass | <scratch>/sdk/full/transcripts/S18-workspace-backends-08.log |
| S18.cloud-credentials | pass | df6cba543ebc | bullet 8: pass; bullet 11: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S18-workspace-backends-08.log |
| S18.cloud-local-mode | pass | df6cba543ebc | bullet 8: pass | <scratch>/sdk/full/transcripts/S18-workspace-backends-08.log |
| S18.completion-callback | pass | df6cba543ebc | bullet 1: pass; bullet 6: pass | <scratch>/sdk/full/transcripts/S18-workspace-backends-01.log |
| S18.conversation-binding | pass | df6cba543ebc | bullet 1: pass; bullet 6: pass; bullet 9: pass; bullet 12: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S18-workspace-backends-01.log |
| S18.credential-provider | pass | df6cba543ebc | bullet 3: pass | <scratch>/sdk/full/transcripts/S18-workspace-backends-03.log |
| S18.local-ops | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S18-workspace-backends-01.log |
| S18.local-pause-resume | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S18-workspace-backends-01.log |
| S18.remote-alive | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S18-workspace-backends-02.log |
| S18.remote-client | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S18-workspace-backends-02.log |
| S18.remote-command-exec | pass | df6cba543ebc | bullet 2: pass; bullet 9: pass; bullet 12: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S18-workspace-backends-02.log |
| S18.remote-files-git | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S18-workspace-backends-02.log |
| S18.remote-settings | pass | df6cba543ebc | bullet 5: pass; bullet 9: pass | <scratch>/sdk/full/transcripts/S18-workspace-backends-05.log |
| S18.repos-and-skills | pass | df6cba543ebc | bullet 7: pass | <scratch>/sdk/full/transcripts/S18-workspace-backends-07.log |
| S18.runtime-scope | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S18-workspace-backends-06.log |
| S18.workspace-factory | pass | df6cba543ebc | bullet 1: pass; bullet 4: pass; bullet 12: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S18-workspace-backends-01.log |
| S19.acp-providers-catalog | pass | df6cba543ebc | bullet 4: pass; bullet 5: pass | <scratch>/sdk/full/transcripts/S19-settings-04.log |
| S19.acp-settings | pass | df6cba543ebc | bullet 2: pass; bullet 4: pass | <scratch>/sdk/full/transcripts/S19-settings-02.log |
| S19.apply-diff | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S19-settings-02.log |
| S19.condenser-settings | pass | df6cba543ebc | bullet 1: pass; bullet 14: pass | <scratch>/sdk/full/transcripts/S19-settings-01.log |
| S19.conversation-budget | pass | df6cba543ebc | bullet 10: pass | <scratch>/sdk/full/transcripts/S19-settings-10.log |
| S19.conversation-settings | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S19-settings-02.log |
| S19.credential-binding | pass | df6cba543ebc | bullet 13: pass | <scratch>/sdk/full/transcripts/S19-settings-13.log |
| S19.mcp-config-secrets | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S19-settings-01.log |
| S19.persisted-baselines | pass | df6cba543ebc | bullet 6: pass; bullet 7: pass | <scratch>/sdk/full/transcripts/S19-settings-06.log |
| S19.profile-llm-routes | pass | df6cba543ebc | bullet 9: pass | <scratch>/sdk/full/transcripts/S19-settings-09.log |
| S19.profile-migrations | pass | df6cba543ebc | bullet 8: pass | <scratch>/sdk/full/transcripts/S19-settings-08.log |
| S19.profile-model | pass | df6cba543ebc | bullet 8: pass | <scratch>/sdk/full/transcripts/S19-settings-08.log |
| S19.profile-refs | pass | df6cba543ebc | bullet 8: pass | <scratch>/sdk/full/transcripts/S19-settings-08.log |
| S19.profile-resolve | pass | df6cba543ebc | bullet 8: pass | <scratch>/sdk/full/transcripts/S19-settings-08.log |
| S19.profile-sandbox | pass | df6cba543ebc | bullet 11: pass | <scratch>/sdk/full/transcripts/S19-settings-11.log |
| S19.profile-sandbox-grouping | pass | df6cba543ebc | bullet 12: pass | <scratch>/sdk/full/transcripts/S19-settings-12.log |
| S19.profile-seed | pass | df6cba543ebc | bullet 8: pass | <scratch>/sdk/full/transcripts/S19-settings-08.log |
| S19.profile-store | pass | df6cba543ebc | bullet 8: pass | <scratch>/sdk/full/transcripts/S19-settings-08.log |
| S19.pypi-baseline-gate | pass | df6cba543ebc | bullet 7: pass | <scratch>/sdk/full/transcripts/S19-settings-07.log |
| S19.retired-switches | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S19-settings-01.log |
| S19.schema-export | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S19-settings-02.log |
| S19.schema-migrations | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S19-settings-02.log |
| S19.settings-create-agent | pass | df6cba543ebc | bullet 1: pass; bullet 14: pass | <scratch>/sdk/full/transcripts/S19-settings-01.log |
| S19.settings-roundtrip | pass | df6cba543ebc | bullet 1: pass; bullet 14: pass | <scratch>/sdk/full/transcripts/S19-settings-01.log |
| S19.settings-tools | pass | df6cba543ebc | bullet 1: pass; bullet 14: pass | <scratch>/sdk/full/transcripts/S19-settings-01.log |
| S19.subscription-llm-settings | pass | df6cba543ebc | bullet 2: pass; bullet 3: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S19-settings-02.log |
| S19.tool-concurrency-persona | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S19-settings-01.log |
| S19.validate-dispatch | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S19-settings-02.log |
| S19.verification-settings | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S19-settings-01.log |
| S20.automation-context | pass | df6cba543ebc | bullet 8: pass | <scratch>/sdk/full/transcripts/S20-observability-08.log |
| S20.automation-headers | pass | df6cba543ebc | bullet 8: pass | <scratch>/sdk/full/transcripts/S20-observability-08.log |
| S20.automation-kwargs | pass | df6cba543ebc | bullet 8: pass | <scratch>/sdk/full/transcripts/S20-observability-08.log |
| S20.conversation-args | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S20-observability-01.log |
| S20.delegate-trace | pass | df6cba543ebc | bullet 6: pass | <scratch>/sdk/full/transcripts/S20-observability-06.log |
| S20.enable-gate | pass | df6cba543ebc | bullet 1: pass; bullet 3: pass; bullet 7: pass; bullet 8: pass | <scratch>/sdk/full/transcripts/S20-observability-01.log |
| S20.env-conversation-defaults | pass | df6cba543ebc | bullet 2: pass | <scratch>/sdk/full/transcripts/S20-observability-02.log |
| S20.external-entry | pass | df6cba543ebc | bullet 2: pass; bullet 7: pass | <scratch>/sdk/full/transcripts/S20-observability-02.log |
| S20.gateway-attribution | pass | df6cba543ebc | bullet 11: pass | <scratch>/sdk/full/transcripts/S20-observability-11.log |
| S20.get-env | pass | df6cba543ebc | bullet 8: pass | <scratch>/sdk/full/transcripts/S20-observability-08.log |
| S20.laminar-init | pass | df6cba543ebc | bullet 3: pass; bullet 17: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S20-observability-03.log |
| S20.lazy-import | pass | df6cba543ebc | bullet 7: pass | <scratch>/sdk/full/transcripts/S20-observability-07.log |
| S20.llm-retry-log | pass | df6cba543ebc | bullet 10: pass | <scratch>/sdk/full/transcripts/S20-observability-10.log |
| S20.llm-span | pass | df6cba543ebc | bullet 4: pass; bullet 12: pass | <scratch>/sdk/full/transcripts/S20-observability-04.log |
| S20.llm-span-content | pass | df6cba543ebc | bullet 5: pass; bullet 12: pass | <scratch>/sdk/full/transcripts/S20-observability-05.log |
| S20.logger-config | pass | df6cba543ebc | bullet 9: pass | <scratch>/sdk/full/transcripts/S20-observability-09.log |
| S20.logger-quiet-thirdparty | pass | df6cba543ebc | bullet 9: pass | <scratch>/sdk/full/transcripts/S20-observability-09.log |
| S20.otel-backend | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S20-observability-01.log |
| S20.parallel-span-context | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S20-observability-01.log |
| S20.rolling-log-view | pass | df6cba543ebc | bullet 9: pass | <scratch>/sdk/full/transcripts/S20-observability-09.log |
| S20.root-span | pass | df6cba543ebc | bullet 1: pass; bullet 12: pass; bullet 17: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S20-observability-01.log |
| S20.step-and-tool-spans | pass | df6cba543ebc | bullet 1: pass; bullet 12: pass | <scratch>/sdk/full/transcripts/S20-observability-01.log |
| S20.trajectory-capture | pass | df6cba543ebc | bullet 13: pass; bullet 16: pass | <scratch>/sdk/full/transcripts/S20-observability-13.log |
| S20.trajectory-journal-lost | pass | df6cba543ebc | bullet 15: pass | <scratch>/sdk/full/transcripts/S20-observability-15.log |
| S20.trajectory-model-calls | pass | df6cba543ebc | bullet 16: pass | <scratch>/sdk/full/transcripts/S20-observability-16.log |
| S20.trajectory-resume | pass | df6cba543ebc | bullet 13: pass | <scratch>/sdk/full/transcripts/S20-observability-13.log |
| S20.utility-operation-metadata | pass | df6cba543ebc | bullet 4: pass | <scratch>/sdk/full/transcripts/S20-observability-04.log |
| S21.ask-agent | pass | df6cba543ebc | bullet 2: pass; bullet 17: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S21-acp-agent-02.log |
| S21.auth-selection | pass | df6cba543ebc | bullet 11: pass | <scratch>/sdk/full/transcripts/S21-acp-agent-11.log |
| S21.cancel-pause | pass | df6cba543ebc | bullet 9: pass | <scratch>/sdk/full/transcripts/S21-acp-agent-09.log |
| S21.cleanup | pass | df6cba543ebc | bullet 1: pass; bullet 10: pass | <scratch>/sdk/full/transcripts/S21-acp-agent-01.log |
| S21.construct | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S21-acp-agent-01.log |
| S21.effort | pass | df6cba543ebc | bullet 13: pass | <scratch>/sdk/full/transcripts/S21-acp-agent-13.log |
| S21.effort-switch | pass | df6cba543ebc | bullet 13: pass | <scratch>/sdk/full/transcripts/S21-acp-agent-13.log |
| S21.file-secrets | pass | df6cba543ebc | bullet 11: pass | <scratch>/sdk/full/transcripts/S21-acp-agent-11.log |
| S21.handshake-live | pass | df6cba543ebc | bullet 16: pass | <scratch>/sdk/full/transcripts/S21-acp-agent-16.log |
| S21.init-state | pass | df6cba543ebc | bullet 1: pass; bullet 4: pass | <scratch>/sdk/full/transcripts/S21-acp-agent-01.log |
| S21.masking | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S21-acp-agent-01.log |
| S21.mcp-forwarding | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S21-acp-agent-01.log |
| S21.model-discovery | pass | df6cba543ebc | bullet 12: pass; bullet 13: pass | <scratch>/sdk/full/transcripts/S21-acp-agent-12.log |
| S21.model-selection | pass | df6cba543ebc | bullet 1: pass; bullet 3: pass; bullet 11: pass | <scratch>/sdk/full/transcripts/S21-acp-agent-01.log |
| S21.model-switch | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S21-acp-agent-01.log |
| S21.permissions-auto-approve | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S21-acp-agent-01.log |
| S21.provider-registry | pass | df6cba543ebc | bullet 15: pass; bullet 16: pass | <scratch>/sdk/full/transcripts/S21-acp-agent-15.log |
| S21.secrets-env | pass | df6cba543ebc | bullet 1: pass; bullet 11: pass | <scratch>/sdk/full/transcripts/S21-acp-agent-01.log |
| S21.settings | pass | df6cba543ebc | bullet 12: pass; bullet 13: pass | <scratch>/sdk/full/transcripts/S21-acp-agent-12.log |
| S21.step | pass | df6cba543ebc | bullet 1: pass; bullet 17: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S21-acp-agent-01.log |
| S21.tool-call-events | pass | df6cba543ebc | bullet 1: pass | <scratch>/sdk/full/transcripts/S21-acp-agent-01.log |
| S21.tracing | pass | df6cba543ebc | bullet 14: pass | <scratch>/sdk/full/transcripts/S21-acp-agent-14.log |
| S21.usage-cost | pass | df6cba543ebc | bullet 1: pass; bullet 17: blocked (bullet is labeled blocked) | <scratch>/sdk/full/transcripts/S21-acp-agent-01.log |
