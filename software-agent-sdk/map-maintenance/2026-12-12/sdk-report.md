| Feature | Result | Revision | Note | Transcript |
|---|---|---|---|---|
| S01.context-overflow | fail | 3557d5cb9606 | bullet 22: pass; bullet 23: fail (block 1 exited 1); bullet 27: pass | sdk/verify-S01/transcripts/S01-agent-loop-23.log |
| S01.malformed-tool-call | fail | 3557d5cb9606 | bullet 3: pass; bullet 4: fail (block 1 exited 1) | sdk/verify-S01/transcripts/S01-agent-loop-04.log |
| S02.error-mapping | fail | 8db01dd98619 | bullet 14: pass; bullet 15: fail (block 1 exited 1); bullet 29: pass | sdk/verify-S02/transcripts/S02-llm-core-15.log |
| S02.responses-reasoning | fail | 8db01dd98619 | bullet 2: pass; bullet 4: fail (block 1 exited 1); bullet 30: blocked (bullet is labeled blocked) | sdk/verify-S02/transcripts/S02-llm-core-04.log |
| S02.streaming | fail | 8db01dd98619 | bullet 3: pass; bullet 4: fail (block 1 exited 1); bullet 27: pass; bullet 28: pass | sdk/verify-S02/transcripts/S02-llm-core-04.log |
| S03.model-router-before-first-run | fail | 8db01dd98619 | bullet 10: fail (block 1 exited 1) | sdk/verify-S03/transcripts/S03-llm-routing-profiles-10.log |
| S03.registry-stats-wiring | fail | 8db01dd98619 | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 23: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-02.log |
| S06.soft-vs-hard | fail | 8db01dd98619 | bullet 9: pass; bullet 11: fail (block 1 exited 1); bullet 23: pass | sdk/verify-S06/transcripts/S06-context-condensers-11.log |
| S06.summarizing-size | fail | 8db01dd98619 | bullet 5: pass; bullet 11: fail (block 1 exited 1); bullet 12: fail (block 1 exited 1); bullet 19: pass; bullet 20: pass; bullet 23: pass | sdk/verify-S06/transcripts/S06-context-condensers-11.log |
| S11.task-persistence | fail | e23ef9f7418e | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 9: pass | sdk/lane-S11/transcripts/S11-subagents-delegation-02.log |
| S11.task-resume | fail | e23ef9f7418e | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 13: pass | sdk/lane-S11/transcripts/S11-subagents-delegation-02.log |
| S13.mask-output | fail | 8db01dd98619 | bullet 3: pass; bullet 4: fail (block 1 exited 1); bullet 5: pass; bullet 11: pass | sdk/verify-S13/transcripts/S13-security-confirmation-04.log |
| S13.secret-registry | fail | 8db01dd98619 | bullet 3: pass; bullet 4: fail (block 1 exited 1) | sdk/verify-S13/transcripts/S13-security-confirmation-04.log |
| S18.agent-sandbox | blocked | 8db01dd98619 | bullet 13: blocked (bullet is labeled blocked) |  |
| S18.api-remote-lifecycle | blocked | 8db01dd98619 | bullet 11: blocked (bullet is labeled blocked) |  |
| S18.api-remote-start | blocked | 8db01dd98619 | bullet 11: blocked (bullet is labeled blocked) |  |
| S18.apptainer | blocked | 8db01dd98619 | bullet 13: blocked (bullet is labeled blocked) |  |
| S18.cloud-sandbox | blocked | 8db01dd98619 | bullet 11: blocked (bullet is labeled blocked) |  |
| S18.docker-dev-build | blocked | 8db01dd98619 | bullet 10: blocked (bullet is labeled blocked) |  |
| S18.docker-lifecycle | blocked | 8db01dd98619 | bullet 10: blocked (bullet is labeled blocked) |  |
| S18.docker-start | blocked | 8db01dd98619 | bullet 10: blocked (bullet is labeled blocked) |  |
| S01.ask-agent | pass | 3557d5cb9606 | bullet 20: pass; bullet 24: pass | sdk/verify-S01/transcripts/S01-agent-loop-20.log |
| S01.async-step | pass | 3557d5cb9606 | bullet 18: pass | sdk/verify-S01/transcripts/S01-agent-loop-18.log |
| S01.content-policy | pass | 3557d5cb9606 | bullet 3: pass | sdk/verify-S01/transcripts/S01-agent-loop-03.log |
| S01.empty-reply-nudge | pass | 3557d5cb9606 | bullet 6: pass; bullet 7: pass | sdk/verify-S01/transcripts/S01-agent-loop-06.log |
| S01.finish-truncates-batch | pass | 3557d5cb9606 | bullet 14: pass | sdk/verify-S01/transcripts/S01-agent-loop-14.log |
| S01.image-input | pass | 3557d5cb9606 | bullet 19: pass; bullet 28: blocked (bullet is labeled blocked) | sdk/verify-S01/transcripts/S01-agent-loop-19.log |
| S01.image-non-vision | pass | 3557d5cb9606 | bullet 19: pass | sdk/verify-S01/transcripts/S01-agent-loop-19.log |
| S01.iterative-refinement | pass | 3557d5cb9606 | bullet 26: pass | sdk/verify-S01/transcripts/S01-agent-loop-26.log |
| S01.max-budget | pass | 3557d5cb9606 | bullet 9: pass | sdk/verify-S01/transcripts/S01-agent-loop-09.log |
| S01.max-iterations | pass | 3557d5cb9606 | bullet 8: pass | sdk/verify-S01/transcripts/S01-agent-loop-08.log |
| S01.message-continues-turn | pass | 3557d5cb9606 | bullet 5: pass | sdk/verify-S01/transcripts/S01-agent-loop-05.log |
| S01.message-while-running | pass | 3557d5cb9606 | bullet 17: pass; bullet 18: pass; bullet 25: pass | sdk/verify-S01/transcripts/S01-agent-loop-17.log |
| S01.parallel-resource-locks | pass | 3557d5cb9606 | bullet 15: pass | sdk/verify-S01/transcripts/S01-agent-loop-15.log |
| S01.parallel-tools | pass | 3557d5cb9606 | bullet 14: pass; bullet 25: pass | sdk/verify-S01/transcripts/S01-agent-loop-14.log |
| S01.response-dispatch | pass | 3557d5cb9606 | bullet 1: pass; bullet 2: pass; bullet 5: pass; bullet 24: pass | sdk/verify-S01/transcripts/S01-agent-loop-01.log |
| S01.run-to-finish | pass | 3557d5cb9606 | bullet 1: pass; bullet 24: pass; bullet 27: pass | sdk/verify-S01/transcripts/S01-agent-loop-01.log |
| S01.structured-output | pass | 3557d5cb9606 | bullet 21: pass; bullet 25: pass | sdk/verify-S01/transcripts/S01-agent-loop-21.log |
| S01.stuck-detect | pass | 3557d5cb9606 | bullet 10: pass; bullet 25: pass | sdk/verify-S01/transcripts/S01-agent-loop-10.log |
| S01.stuck-nudge | pass | 3557d5cb9606 | bullet 13: pass | sdk/verify-S01/transcripts/S01-agent-loop-13.log |
| S01.stuck-recover | pass | 3557d5cb9606 | bullet 10: pass; bullet 11: pass | sdk/verify-S01/transcripts/S01-agent-loop-10.log |
| S01.stuck-thresholds | pass | 3557d5cb9606 | bullet 12: pass | sdk/verify-S01/transcripts/S01-agent-loop-12.log |
| S01.tool-exception | pass | 3557d5cb9606 | bullet 16: pass | sdk/verify-S01/transcripts/S01-agent-loop-16.log |
| S01.unknown-tool | pass | 3557d5cb9606 | bullet 3: pass | sdk/verify-S01/transcripts/S01-agent-loop-03.log |
| S02.anthropic-thinking | pass | 8db01dd98619 | bullet 7: pass; bullet 30: blocked (bullet is labeled blocked) | sdk/verify-S02/transcripts/S02-llm-core-07.log |
| S02.api-mode | pass | 8db01dd98619 | bullet 1: pass; bullet 2: pass; bullet 27: pass | sdk/verify-S02/transcripts/S02-llm-core-01.log |
| S02.combined-metrics-model | pass | 8db01dd98619 | bullet 26: pass | sdk/verify-S02/transcripts/S02-llm-core-26.log |
| S02.completion | pass | 8db01dd98619 | bullet 1: pass; bullet 27: pass | sdk/verify-S02/transcripts/S02-llm-core-01.log |
| S02.context-window-guard | pass | 8db01dd98619 | bullet 18: pass | sdk/verify-S02/transcripts/S02-llm-core-18.log |
| S02.conversation-stats | pass | 8db01dd98619 | bullet 25: pass; bullet 28: pass | sdk/verify-S02/transcripts/S02-llm-core-25.log |
| S02.image-adapter-loss | pass | 8db01dd98619 | bullet 22: pass | sdk/verify-S02/transcripts/S02-llm-core-22.log |
| S02.image-inline | pass | 8db01dd98619 | bullet 20: pass | sdk/verify-S02/transcripts/S02-llm-core-20.log |
| S02.image-request-guard | pass | 8db01dd98619 | bullet 21: pass | sdk/verify-S02/transcripts/S02-llm-core-21.log |
| S02.log-completions | pass | 8db01dd98619 | bullet 1: pass; bullet 23: pass | sdk/verify-S02/transcripts/S02-llm-core-01.log |
| S02.message-formatting | pass | 8db01dd98619 | bullet 19: pass; bullet 28: pass | sdk/verify-S02/transcripts/S02-llm-core-19.log |
| S02.metrics | pass | 8db01dd98619 | bullet 1: pass; bullet 5: pass; bullet 25: pass; bullet 27: pass; bullet 28: pass | sdk/verify-S02/transcripts/S02-llm-core-01.log |
| S02.model-features | pass | 8db01dd98619 | bullet 9: pass; bullet 10: pass | sdk/verify-S02/transcripts/S02-llm-core-09.log |
| S02.native-tool-calling | pass | 8db01dd98619 | bullet 1: pass; bullet 11: pass | sdk/verify-S02/transcripts/S02-llm-core-01.log |
| S02.no-response-retry | pass | 8db01dd98619 | bullet 13: pass | sdk/verify-S02/transcripts/S02-llm-core-13.log |
| S02.pricing-override | pass | 8db01dd98619 | bullet 1: pass | sdk/verify-S02/transcripts/S02-llm-core-01.log |
| S02.prompt-caching | pass | 8db01dd98619 | bullet 7: pass; bullet 16: pass; bullet 17: pass | sdk/verify-S02/transcripts/S02-llm-core-07.log |
| S02.prompted-tool-calling | pass | 8db01dd98619 | bullet 11: pass | sdk/verify-S02/transcripts/S02-llm-core-11.log |
| S02.reasoning-content | pass | 8db01dd98619 | bullet 1: pass; bullet 3: pass | sdk/verify-S02/transcripts/S02-llm-core-01.log |
| S02.reasoning-options | pass | 8db01dd98619 | bullet 9: pass | sdk/verify-S02/transcripts/S02-llm-core-09.log |
| S02.retries | pass | 8db01dd98619 | bullet 12: pass | sdk/verify-S02/transcripts/S02-llm-core-12.log |
| S02.serialization | pass | 8db01dd98619 | bullet 24: pass | sdk/verify-S02/transcripts/S02-llm-core-24.log |
| S02.stream-no-callback | pass | 8db01dd98619 | bullet 3: pass | sdk/verify-S02/transcripts/S02-llm-core-03.log |
| S02.thinking-text-reply | pass | 8db01dd98619 | bullet 8: pass | sdk/verify-S02/transcripts/S02-llm-core-08.log |
| S02.timeouts | pass | 8db01dd98619 | bullet 6: pass | sdk/verify-S02/transcripts/S02-llm-core-06.log |
| S02.token-count | pass | 8db01dd98619 | bullet 18: pass | sdk/verify-S02/transcripts/S02-llm-core-18.log |
| S03.agent-llm-discovery | pass | 8db01dd98619 | bullet 4: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-04.log |
| S03.fallback-metrics | pass | 8db01dd98619 | bullet 11: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-11.log |
| S03.fallback-profile-resolution | pass | 8db01dd98619 | bullet 11: pass; bullet 12: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-11.log |
| S03.fallback-skip | pass | 8db01dd98619 | bullet 11: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-11.log |
| S03.fallback-transient | pass | 8db01dd98619 | bullet 11: pass; bullet 24: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-11.log |
| S03.meta-profile-store | pass | 8db01dd98619 | bullet 21: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-21.log |
| S03.model-router-add-route | pass | 8db01dd98619 | bullet 8: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-08.log |
| S03.model-router-selection | pass | 8db01dd98619 | bullet 7: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-07.log |
| S03.model-router-switch-replaces | pass | 8db01dd98619 | bullet 9: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-09.log |
| S03.multimodal-router-images | pass | 8db01dd98619 | bullet 5: pass; bullet 25: blocked (bullet is labeled blocked) | sdk/verify-S03/transcripts/S03-llm-routing-profiles-05.log |
| S03.multimodal-router-text | pass | 8db01dd98619 | bullet 5: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-05.log |
| S03.profile-concurrency-limits | pass | 8db01dd98619 | bullet 13: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-13.log |
| S03.profile-migration | pass | 8db01dd98619 | bullet 13: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-13.log |
| S03.profile-save-load | pass | 8db01dd98619 | bullet 13: pass; bullet 24: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-13.log |
| S03.profile-secrets | pass | 8db01dd98619 | bullet 12: pass; bullet 13: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-12.log |
| S03.provider-connections | pass | 8db01dd98619 | bullet 14: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-14.log |
| S03.random-router | pass | 8db01dd98619 | bullet 6: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-06.log |
| S03.registry-crud | pass | 8db01dd98619 | bullet 1: pass; bullet 24: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-01.log |
| S03.registry-independent-metrics | pass | 8db01dd98619 | bullet 1: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-01.log |
| S03.route-task-to-model | pass | 8db01dd98619 | bullet 19: pass; bullet 20: pass; bullet 25: blocked (bullet is labeled blocked) | sdk/verify-S03/transcripts/S03-llm-routing-profiles-19.log |
| S03.router-validation | pass | 8db01dd98619 | bullet 6: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-06.log |
| S03.session-per-conversation | pass | 8db01dd98619 | bullet 3: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-03.log |
| S03.subscription-login | pass | 8db01dd98619 | bullet 22: pass; bullet 26: blocked (bullet is labeled blocked) | sdk/verify-S03/transcripts/S03-llm-routing-profiles-22.log |
| S03.subscription-requests | pass | 8db01dd98619 | bullet 22: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-22.log |
| S03.switch-keeps-usage | pass | 8db01dd98619 | bullet 17: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-17.log |
| S03.switch-llm-object | pass | 8db01dd98619 | bullet 16: pass | sdk/verify-S03/transcripts/S03-llm-routing-profiles-16.log |
| S03.switch-llm-tool | pass | 8db01dd98619 | bullet 18: pass; bullet 25: blocked (bullet is labeled blocked) | sdk/verify-S03/transcripts/S03-llm-routing-profiles-18.log |
| S03.switch-profile | pass | 8db01dd98619 | bullet 15: pass; bullet 23: pass; bullet 25: blocked (bullet is labeled blocked) | sdk/verify-S03/transcripts/S03-llm-routing-profiles-15.log |
| S06.condense-pending-action | pass | 8db01dd98619 | bullet 15: pass | sdk/verify-S06/transcripts/S06-context-condensers-15.log |
| S06.condenser-resume | pass | 8db01dd98619 | bullet 17: pass; bullet 20: pass | sdk/verify-S06/transcripts/S06-context-condensers-17.log |
| S06.context-datetime | pass | 8db01dd98619 | bullet 1: pass | sdk/verify-S06/transcripts/S06-context-condensers-01.log |
| S06.context-overflow-request | pass | 8db01dd98619 | bullet 16: pass; bullet 23: pass | sdk/verify-S06/transcripts/S06-context-condensers-16.log |
| S06.context-secrets | pass | 8db01dd98619 | bullet 1: pass | sdk/verify-S06/transcripts/S06-context-condensers-01.log |
| S06.context-skills | pass | 8db01dd98619 | bullet 1: pass; bullet 22: pass | sdk/verify-S06/transcripts/S06-context-condensers-01.log |
| S06.context-suffixes | pass | 8db01dd98619 | bullet 1: pass; bullet 22: pass | sdk/verify-S06/transcripts/S06-context-condensers-01.log |
| S06.hard-reset | pass | 8db01dd98619 | bullet 13: pass; bullet 23: pass | sdk/verify-S06/transcripts/S06-context-condensers-13.log |
| S06.manual-condense | pass | 8db01dd98619 | bullet 14: pass; bullet 19: pass | sdk/verify-S06/transcripts/S06-context-condensers-14.log |
| S06.memory-load | pass | 8db01dd98619 | bullet 4: pass; bullet 21: pass | sdk/verify-S06/transcripts/S06-context-condensers-04.log |
| S06.memory-write-path | pass | 8db01dd98619 | bullet 4: pass; bullet 21: pass | sdk/verify-S06/transcripts/S06-context-condensers-04.log |
| S06.noop-condenser | pass | 8db01dd98619 | bullet 7: pass; bullet 18: pass | sdk/verify-S06/transcripts/S06-context-condensers-07.log |
| S06.observation-dispositions | pass | 8db01dd98619 | bullet 8: pass | sdk/verify-S06/transcripts/S06-context-condensers-08.log |
| S06.persona-soul | pass | 8db01dd98619 | bullet 2: pass | sdk/verify-S06/transcripts/S06-context-condensers-02.log |
| S06.pipeline-condenser | pass | 8db01dd98619 | bullet 18: pass | sdk/verify-S06/transcripts/S06-context-condensers-18.log |
| S06.project-prompt-edits | pass | 8db01dd98619 | bullet 3: pass | sdk/verify-S06/transcripts/S06-context-condensers-03.log |
| S06.summarizing-reasons | pass | 8db01dd98619 | bullet 7: pass | sdk/verify-S06/transcripts/S06-context-condensers-07.log |
| S06.summarizing-tokens | pass | 8db01dd98619 | bullet 6: pass; bullet 10: pass; bullet 23: pass | sdk/verify-S06/transcripts/S06-context-condensers-06.log |
| S06.summary-llm-streaming | pass | 8db01dd98619 | bullet 5: pass; bullet 20: pass | sdk/verify-S06/transcripts/S06-context-condensers-05.log |
| S06.summary-only-reset | pass | 8db01dd98619 | bullet 10: pass | sdk/verify-S06/transcripts/S06-context-condensers-10.log |
| S06.system-prompt-custom | pass | 8db01dd98619 | bullet 2: pass | sdk/verify-S06/transcripts/S06-context-condensers-02.log |
| S06.system-prompt-model-specific | pass | 8db01dd98619 | bullet 2: pass | sdk/verify-S06/transcripts/S06-context-condensers-02.log |
| S06.system-prompt-registry | pass | 8db01dd98619 | bullet 2: pass | sdk/verify-S06/transcripts/S06-context-condensers-02.log |
| S06.view | pass | 8db01dd98619 | bullet 5: pass; bullet 7: pass | sdk/verify-S06/transcripts/S06-context-condensers-05.log |
| S06.view-atomicity | pass | 8db01dd98619 | bullet 5: pass; bullet 19: pass; bullet 24: blocked (bullet is labeled blocked) | sdk/verify-S06/transcripts/S06-context-condensers-05.log |
| S11.builtin-agents | pass | e23ef9f7418e | bullet 7: pass; bullet 9: pass; bullet 14: pass | sdk/lane-S11/transcripts/S11-subagents-delegation-07.log |
| S11.conversation-autoregister | pass | e23ef9f7418e | bullet 9: pass | sdk/lane-S11/transcripts/S11-subagents-delegation-09.log |
| S11.definition-factory | pass | e23ef9f7418e | bullet 6: pass; bullet 15: pass | sdk/lane-S11/transcripts/S11-subagents-delegation-06.log |
| S11.definition-model | pass | e23ef9f7418e | bullet 6: pass | sdk/lane-S11/transcripts/S11-subagents-delegation-06.log |
| S11.delegation-visualizer | pass | e23ef9f7418e | bullet 13: pass | sdk/lane-S11/transcripts/S11-subagents-delegation-13.log |
| S11.factory-info | pass | e23ef9f7418e | bullet 7: pass; bullet 8: pass | sdk/lane-S11/transcripts/S11-subagents-delegation-07.log |
| S11.file-discovery | pass | e23ef9f7418e | bullet 6: pass | sdk/lane-S11/transcripts/S11-subagents-delegation-06.log |
| S11.file-precedence | pass | e23ef9f7418e | bullet 6: pass | sdk/lane-S11/transcripts/S11-subagents-delegation-06.log |
| S11.markdown-schema | pass | e23ef9f7418e | bullet 6: pass | sdk/lane-S11/transcripts/S11-subagents-delegation-06.log |
| S11.plugin-agents | pass | e23ef9f7418e | bullet 6: pass | sdk/lane-S11/transcripts/S11-subagents-delegation-06.log |
| S11.register-if-absent | pass | e23ef9f7418e | bullet 6: pass | sdk/lane-S11/transcripts/S11-subagents-delegation-06.log |
| S11.register-programmatic | pass | e23ef9f7418e | bullet 1: pass; bullet 6: pass; bullet 14: pass | sdk/lane-S11/transcripts/S11-subagents-delegation-01.log |
| S11.sub-agent-scope | pass | e23ef9f7418e | bullet 12: pass | sdk/lane-S11/transcripts/S11-subagents-delegation-12.log |
| S11.task-confirmation | pass | e23ef9f7418e | bullet 10: pass; bullet 11: pass | sdk/lane-S11/transcripts/S11-subagents-delegation-10.log |
| S11.task-errors | pass | e23ef9f7418e | bullet 1: pass | sdk/lane-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-hooks | pass | e23ef9f7418e | bullet 1: pass | sdk/lane-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-limits | pass | e23ef9f7418e | bullet 1: pass | sdk/lane-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-metrics | pass | e23ef9f7418e | bullet 1: pass; bullet 14: pass | sdk/lane-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-observability | pass | e23ef9f7418e | bullet 3: pass; bullet 5: blocked (bullet is labeled blocked) | sdk/lane-S11/transcripts/S11-subagents-delegation-03.log |
| S11.task-run | pass | e23ef9f7418e | bullet 1: pass; bullet 13: pass | sdk/lane-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-secrets | pass | e23ef9f7418e | bullet 4: pass | sdk/lane-S11/transcripts/S11-subagents-delegation-04.log |
| S13.analysis-event | pass | 8db01dd98619 | bullet 1: pass | sdk/verify-S13/transcripts/S13-security-confirmation-01.log |
| S13.confirm-approve-reject | pass | 8db01dd98619 | bullet 1: pass; bullet 8: pass; bullet 12: blocked (bullet is labeled blocked) | sdk/verify-S13/transcripts/S13-security-confirmation-01.log |
| S13.confirm-wait | pass | 8db01dd98619 | bullet 1: pass; bullet 8: pass | sdk/verify-S13/transcripts/S13-security-confirmation-01.log |
| S13.ensemble | pass | 8db01dd98619 | bullet 2: pass; bullet 10: pass | sdk/verify-S13/transcripts/S13-security-confirmation-02.log |
| S13.grayswan | pass | 8db01dd98619 | bullet 2: pass | sdk/verify-S13/transcripts/S13-security-confirmation-02.log |
| S13.llm-analyzer | pass | 8db01dd98619 | bullet 1: pass; bullet 8: pass; bullet 12: blocked (bullet is labeled blocked) | sdk/verify-S13/transcripts/S13-security-confirmation-01.log |
| S13.mask-async | pass | 8db01dd98619 | bullet 6: pass | sdk/verify-S13/transcripts/S13-security-confirmation-06.log |
| S13.mask-models | pass | 8db01dd98619 | bullet 3: pass | sdk/verify-S13/transcripts/S13-security-confirmation-03.log |
| S13.mask-thinking | pass | 8db01dd98619 | bullet 7: pass | sdk/verify-S13/transcripts/S13-security-confirmation-07.log |
| S13.mask-tool-output | pass | 8db01dd98619 | bullet 3: pass | sdk/verify-S13/transcripts/S13-security-confirmation-03.log |
| S13.pattern-analyzer | pass | 8db01dd98619 | bullet 2: pass | sdk/verify-S13/transcripts/S13-security-confirmation-02.log |
| S13.policies | pass | 8db01dd98619 | bullet 2: pass; bullet 10: pass | sdk/verify-S13/transcripts/S13-security-confirmation-02.log |
| S13.policy-rails | pass | 8db01dd98619 | bullet 2: pass | sdk/verify-S13/transcripts/S13-security-confirmation-02.log |
| S13.risk-extraction | pass | 8db01dd98619 | bullet 1: pass | sdk/verify-S13/transcripts/S13-security-confirmation-01.log |
| S13.risk-levels | pass | 8db01dd98619 | bullet 2: pass | sdk/verify-S13/transcripts/S13-security-confirmation-02.log |
| S13.secret-injection | pass | 8db01dd98619 | bullet 3: pass; bullet 11: pass | sdk/verify-S13/transcripts/S13-security-confirmation-03.log |
| S13.secret-sources | pass | 8db01dd98619 | bullet 3: pass | sdk/verify-S13/transcripts/S13-security-confirmation-03.log |
| S13.security-policy-prompt | pass | 8db01dd98619 | bullet 1: pass; bullet 9: pass | sdk/verify-S13/transcripts/S13-security-confirmation-01.log |
| S13.settings-security | pass | 8db01dd98619 | bullet 2: pass | sdk/verify-S13/transcripts/S13-security-confirmation-02.log |
| S13.toolshield | pass | 8db01dd98619 | bullet 2: pass | sdk/verify-S13/transcripts/S13-security-confirmation-02.log |
| S18.async-remote | pass | 8db01dd98619 | bullet 2: pass | sdk/verify-S18/transcripts/S18-workspace-backends-02.log |
| S18.cloud-automation-tags | pass | 8db01dd98619 | bullet 8: pass | sdk/verify-S18/transcripts/S18-workspace-backends-08.log |
| S18.cloud-credentials | pass | 8db01dd98619 | bullet 8: pass; bullet 11: blocked (bullet is labeled blocked) | sdk/verify-S18/transcripts/S18-workspace-backends-08.log |
| S18.cloud-local-mode | pass | 8db01dd98619 | bullet 8: pass | sdk/verify-S18/transcripts/S18-workspace-backends-08.log |
| S18.completion-callback | pass | 8db01dd98619 | bullet 1: pass; bullet 6: pass | sdk/verify-S18/transcripts/S18-workspace-backends-01.log |
| S18.conversation-binding | pass | 8db01dd98619 | bullet 1: pass; bullet 6: pass; bullet 9: pass; bullet 12: blocked (bullet is labeled blocked) | sdk/verify-S18/transcripts/S18-workspace-backends-01.log |
| S18.credential-provider | pass | 8db01dd98619 | bullet 3: pass | sdk/verify-S18/transcripts/S18-workspace-backends-03.log |
| S18.local-ops | pass | 8db01dd98619 | bullet 1: pass | sdk/verify-S18/transcripts/S18-workspace-backends-01.log |
| S18.local-pause-resume | pass | 8db01dd98619 | bullet 1: pass | sdk/verify-S18/transcripts/S18-workspace-backends-01.log |
| S18.remote-alive | pass | 8db01dd98619 | bullet 2: pass | sdk/verify-S18/transcripts/S18-workspace-backends-02.log |
| S18.remote-client | pass | 8db01dd98619 | bullet 2: pass | sdk/verify-S18/transcripts/S18-workspace-backends-02.log |
| S18.remote-command-exec | pass | 8db01dd98619 | bullet 2: pass; bullet 9: pass; bullet 12: blocked (bullet is labeled blocked) | sdk/verify-S18/transcripts/S18-workspace-backends-02.log |
| S18.remote-files-git | pass | 8db01dd98619 | bullet 2: pass | sdk/verify-S18/transcripts/S18-workspace-backends-02.log |
| S18.remote-settings | pass | 8db01dd98619 | bullet 5: pass; bullet 9: pass | sdk/verify-S18/transcripts/S18-workspace-backends-05.log |
| S18.repos-and-skills | pass | 8db01dd98619 | bullet 7: pass | sdk/verify-S18/transcripts/S18-workspace-backends-07.log |
| S18.runtime-scope | pass | 8db01dd98619 | bullet 6: pass | sdk/verify-S18/transcripts/S18-workspace-backends-06.log |
| S18.workspace-factory | pass | 8db01dd98619 | bullet 1: pass; bullet 4: pass; bullet 12: blocked (bullet is labeled blocked) | sdk/verify-S18/transcripts/S18-workspace-backends-01.log |
| S20.automation-context | pass | 8db01dd98619 | bullet 8: pass | sdk/verify-S20/transcripts/S20-observability-08.log |
| S20.automation-headers | pass | 8db01dd98619 | bullet 8: pass | sdk/verify-S20/transcripts/S20-observability-08.log |
| S20.automation-kwargs | pass | 8db01dd98619 | bullet 8: pass | sdk/verify-S20/transcripts/S20-observability-08.log |
| S20.conversation-args | pass | 8db01dd98619 | bullet 1: pass | sdk/verify-S20/transcripts/S20-observability-01.log |
| S20.delegate-trace | pass | 8db01dd98619 | bullet 6: pass | sdk/verify-S20/transcripts/S20-observability-06.log |
| S20.enable-gate | pass | 8db01dd98619 | bullet 1: pass; bullet 3: pass; bullet 7: pass; bullet 8: pass | sdk/verify-S20/transcripts/S20-observability-01.log |
| S20.env-conversation-defaults | pass | 8db01dd98619 | bullet 2: pass | sdk/verify-S20/transcripts/S20-observability-02.log |
| S20.external-entry | pass | 8db01dd98619 | bullet 2: pass; bullet 7: pass | sdk/verify-S20/transcripts/S20-observability-02.log |
| S20.gateway-attribution | pass | 8db01dd98619 | bullet 11: pass | sdk/verify-S20/transcripts/S20-observability-11.log |
| S20.get-env | pass | 8db01dd98619 | bullet 8: pass | sdk/verify-S20/transcripts/S20-observability-08.log |
| S20.laminar-init | pass | 8db01dd98619 | bullet 3: pass; bullet 16: blocked (bullet is labeled blocked) | sdk/verify-S20/transcripts/S20-observability-03.log |
| S20.lazy-import | pass | 8db01dd98619 | bullet 7: pass | sdk/verify-S20/transcripts/S20-observability-07.log |
| S20.llm-retry-log | pass | 8db01dd98619 | bullet 10: pass | sdk/verify-S20/transcripts/S20-observability-10.log |
| S20.llm-span | pass | 8db01dd98619 | bullet 4: pass; bullet 12: pass | sdk/verify-S20/transcripts/S20-observability-04.log |
| S20.llm-span-content | pass | 8db01dd98619 | bullet 5: pass; bullet 12: pass | sdk/verify-S20/transcripts/S20-observability-05.log |
| S20.logger-config | pass | 8db01dd98619 | bullet 9: pass | sdk/verify-S20/transcripts/S20-observability-09.log |
| S20.logger-quiet-thirdparty | pass | 8db01dd98619 | bullet 9: pass | sdk/verify-S20/transcripts/S20-observability-09.log |
| S20.otel-backend | pass | 8db01dd98619 | bullet 1: pass | sdk/verify-S20/transcripts/S20-observability-01.log |
| S20.parallel-span-context | pass | 8db01dd98619 | bullet 1: pass | sdk/verify-S20/transcripts/S20-observability-01.log |
| S20.rolling-log-view | pass | 8db01dd98619 | bullet 9: pass | sdk/verify-S20/transcripts/S20-observability-09.log |
| S20.root-span | pass | 8db01dd98619 | bullet 1: pass; bullet 12: pass; bullet 16: blocked (bullet is labeled blocked) | sdk/verify-S20/transcripts/S20-observability-01.log |
| S20.step-and-tool-spans | pass | 8db01dd98619 | bullet 1: pass; bullet 12: pass | sdk/verify-S20/transcripts/S20-observability-01.log |
| S20.trajectory-capture | pass | 8db01dd98619 | bullet 13: pass; bullet 15: pass | sdk/verify-S20/transcripts/S20-observability-13.log |
| S20.trajectory-export | pass | 8db01dd98619 | bullet 13: pass | sdk/verify-S20/transcripts/S20-observability-13.log |
| S20.trajectory-journal-lost | pass | 8db01dd98619 | bullet 14: pass | sdk/verify-S20/transcripts/S20-observability-14.log |
| S20.trajectory-model-calls | pass | 8db01dd98619 | bullet 15: pass | sdk/verify-S20/transcripts/S20-observability-15.log |
| S20.trajectory-resume | pass | 8db01dd98619 | bullet 13: pass | sdk/verify-S20/transcripts/S20-observability-13.log |
| S20.utility-operation-metadata | pass | 8db01dd98619 | bullet 4: pass | sdk/verify-S20/transcripts/S20-observability-04.log |
