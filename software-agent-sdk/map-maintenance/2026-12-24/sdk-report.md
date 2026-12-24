## Conflicting attempts

- S05.error-classification: pass at 2026-12-24T09:09:39+00:00, fail at 2026-12-24T10:21:50+00:00, pass at 2026-12-24T10:24:36+00:00
- S08.ambient-plugins: pass at 2026-12-24T09:02:03+00:00, fail at 2026-12-24T09:29:18+00:00
- S08.conversation-attach: pass at 2026-12-24T09:02:03+00:00, fail at 2026-12-24T09:29:18+00:00
- S11.definition-factory: fail at 2026-12-24T09:17:35+00:00, pass at 2026-12-24T09:26:51+00:00

## Checks

| Feature | Result | Revision | Note | Transcript |
|---|---|---|---|---|
| S01.context-overflow | fail | 124beb3f214c | bullet 23: pass; bullet 24: fail (block 1 exited 1); bullet 28: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-24.log |
| S01.malformed-tool-call | fail | 124beb3f214c | bullet 3: pass; bullet 4: fail (block 1 exited 1) | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-04.log |
| S03.model-router-before-first-run | fail | 124beb3f214c | bullet 10: fail (block 1 exited 1) | /tmp/claude-0/scratch/sdk/sdk2-S03-rerun/transcripts/S03-llm-routing-profiles-10.log |
| S03.registry-stats-wiring | fail | 124beb3f214c | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 25: pass | /tmp/claude-0/scratch/sdk/sdk2-S03-rerun/transcripts/S03-llm-routing-profiles-02.log |
| S03.router-cipher-resume | fail | 124beb3f214c | bullet 11: fail (block 1 exited 1) | /tmp/claude-0/scratch/sdk/sdk2-S03-rerun/transcripts/S03-llm-routing-profiles-11.log |
| S04.title-prompt | fail | 124beb3f214c | bullet 32: fail (block 1 exited 1) | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-32.log |
| S06.soft-vs-hard | fail | 124beb3f214c | bullet 10: pass; bullet 12: fail (block 1 exited 1); bullet 24: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-12.log |
| S06.summarizing-size | fail | 124beb3f214c | bullet 5: pass; bullet 12: fail (block 1 exited 1); bullet 13: fail (block 1 exited 1); bullet 20: pass; bullet 21: pass; bullet 24: pass | /tmp/claude-0/scratch/sdk/sdk2-S06-rerun/transcripts/S06-context-condensers-12.log |
| S06.summary-llm-router | fail | 124beb3f214c | bullet 6: fail (block 1 exited 1) | /tmp/claude-0/scratch/sdk/sdk2-S06-rerun/transcripts/S06-context-condensers-06.log |
| S07.disabled-skills | fail | 124beb3f214c | bullet 5: pass; bullet 6: fail (block 1 exited 1) | /tmp/claude-0/scratch/sdk/sdk1-rerun-S07/transcripts/S07-skills-06.log |
| S07.installed-lifecycle | fail | 124beb3f214c | bullet 7: pass; bullet 15: fail (block 1 exited 1) | /tmp/claude-0/scratch/sdk/sdk1-rerun-S07/transcripts/S07-skills-15.log |
| S08.ambient-plugins | fail | 124beb3f214c | bullet 6: fail (block 1 exited 1) | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-06.log |
| S08.conversation-attach | fail | 124beb3f214c | bullet 6: fail (block 1 exited 1) | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-06.log |
| S09.observation | fail | 124beb3f214c | bullet 1: pass; bullet 14: pass; bullet 15: fail (block 1 exited 1); bullet 16: pass; bullet 17: pass | /tmp/claude-0/scratch/sdk/sdk2-S09-rerun/transcripts/S09-mcp-15.log |
| S09.session-recovery | fail | 124beb3f214c | bullet 12: pass; bullet 13: fail (block 1 exited 1) | /tmp/claude-0/scratch/sdk/sdk2-S09-rerun/transcripts/S09-mcp-13.log |
| S09.startup-failure-tolerated | fail | 124beb3f214c | bullet 3: pass; bullet 4: fail (block 1 exited 1) | /tmp/claude-0/scratch/sdk/sdk2-S09-rerun/transcripts/S09-mcp-04.log |
| S10.command-exec | fail | 124beb3f214c | bullet 1: pass; bullet 5: fail (block 1 exited 1); bullet 6: pass; bullet 10: pass | /tmp/claude-0/scratch/sdk/v-sdk-S10/transcripts/S10-hooks-05.log |
| S11.task-persistence | fail | 124beb3f214c | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 9: pass | /tmp/claude-0/scratch/sdk/sdk2-S11/transcripts/S11-subagents-delegation-02.log |
| S11.task-resume | fail | 124beb3f214c | bullet 1: pass; bullet 2: fail (block 1 exited 1); bullet 13: pass | /tmp/claude-0/scratch/sdk/sdk2-S11-rerun/transcripts/S11-subagents-delegation-02.log |
| S13.confirm-approve-reject | fail | 124beb3f214c | bullet 1: pass; bullet 4: fail (block 1 exited 1); bullet 11: pass; bullet 15: blocked (bullet is labeled blocked) | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-04.log |
| S13.confirm-decision-approve | fail | 124beb3f214c | bullet 2: pass; bullet 3: pass; bullet 4: fail (block 1 exited 1) | /tmp/claude-0/scratch/sdk/sdk2-S13-rerun/transcripts/S13-security-confirmation-04.log |
| S13.mask-output | fail | 124beb3f214c | bullet 6: pass; bullet 7: fail (block 1 exited 1); bullet 8: pass; bullet 14: pass | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-07.log |
| S13.secret-registry | fail | 124beb3f214c | bullet 6: pass; bullet 7: fail (block 1 exited 1) | /tmp/claude-0/scratch/sdk/sdk2-S13-rerun/transcripts/S13-security-confirmation-07.log |
| S17.schema-constraints | fail | 124beb3f214c | bullet 5: fail (block 1 exited 1) | /tmp/claude-0/scratch/sdk/sdk2-S17-rerun/transcripts/S17-custom-and-client-tools-05.log |
| S20.trajectory-export | fail | 124beb3f214c | bullet 13: pass; bullet 14: fail (block 1 exited 1) | /tmp/claude-0/scratch/sdk/sdk2-S20-rerun/transcripts/S20-observability-14.log |
| S21.npx-cache-warm | fail | 124beb3f214c | bullet 7: fail (block 1 exited 1) | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-07.log |
| S21.remote-tool-call-merge | fail | 124beb3f214c | bullet 22: fail (block 1 exited 1) | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-22.log |
| S05.token-event | blocked | 124beb3f214c | bullet 15: blocked (bullet is labeled blocked) |  |
| S19.profile-store-case-variant | blocked | 124beb3f214c | bullet 10: blocked (block 1 is blocked (exit 3: a missing prerequisite)) | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-10.log |
| S21.live-turn | blocked | 124beb3f214c | bullet 21: blocked (bullet is labeled blocked) |  |
| S01.ask-agent | pass | 124beb3f214c | bullet 21: pass; bullet 25: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-21.log |
| S01.async-step | pass | 124beb3f214c | bullet 19: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-19.log |
| S01.content-policy | pass | 124beb3f214c | bullet 3: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-03.log |
| S01.empty-reply-nudge | pass | 124beb3f214c | bullet 6: pass; bullet 7: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-06.log |
| S01.finish-truncates-batch | pass | 124beb3f214c | bullet 14: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-14.log |
| S01.image-input | pass | 124beb3f214c | bullet 20: pass; bullet 29: blocked (bullet is labeled blocked) | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-20.log |
| S01.image-non-vision | pass | 124beb3f214c | bullet 20: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-20.log |
| S01.iterative-refinement | pass | 124beb3f214c | bullet 27: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-27.log |
| S01.max-budget | pass | 124beb3f214c | bullet 9: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-09.log |
| S01.max-iterations | pass | 124beb3f214c | bullet 8: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-08.log |
| S01.message-continues-turn | pass | 124beb3f214c | bullet 5: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-05.log |
| S01.message-while-running | pass | 124beb3f214c | bullet 18: pass; bullet 19: pass; bullet 26: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-18.log |
| S01.parallel-resource-locks | pass | 124beb3f214c | bullet 16: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-16.log |
| S01.parallel-tools | pass | 124beb3f214c | bullet 14: pass; bullet 26: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-14.log |
| S01.response-dispatch | pass | 124beb3f214c | bullet 1: pass; bullet 2: pass; bullet 5: pass; bullet 25: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-01.log |
| S01.resume-after-navigate | pass | 124beb3f214c | bullet 15: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-15.log |
| S01.run-to-finish | pass | 124beb3f214c | bullet 1: pass; bullet 25: pass; bullet 28: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-01.log |
| S01.structured-output | pass | 124beb3f214c | bullet 22: pass; bullet 26: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-22.log |
| S01.stuck-detect | pass | 124beb3f214c | bullet 10: pass; bullet 26: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-10.log |
| S01.stuck-nudge | pass | 124beb3f214c | bullet 13: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-13.log |
| S01.stuck-recover | pass | 124beb3f214c | bullet 10: pass; bullet 11: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-10.log |
| S01.stuck-thresholds | pass | 124beb3f214c | bullet 12: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-12.log |
| S01.tool-exception | pass | 124beb3f214c | bullet 17: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-17.log |
| S01.unknown-tool | pass | 124beb3f214c | bullet 3: pass | /tmp/claude-0/scratch/sdk/v-sdk-S01/transcripts/S01-agent-loop-03.log |
| S02.error-mapping | pass | 124beb3f214c | bullet 13: pass | /tmp/claude-0/scratch/sdk/v-sdk-S05/transcripts/S05-events-13.log |
| S03.agent-llm-discovery | pass | 124beb3f214c | bullet 4: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-04.log |
| S03.fallback-metrics | pass | 124beb3f214c | bullet 12: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-12.log |
| S03.fallback-profile-resolution | pass | 124beb3f214c | bullet 12: pass; bullet 13: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-12.log |
| S03.fallback-skip | pass | 124beb3f214c | bullet 12: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-12.log |
| S03.fallback-transient | pass | 124beb3f214c | bullet 12: pass; bullet 26: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-12.log |
| S03.meta-profile-store | pass | 124beb3f214c | bullet 23: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-23.log |
| S03.model-router-add-route | pass | 124beb3f214c | bullet 8: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-08.log |
| S03.model-router-selection | pass | 124beb3f214c | bullet 7: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-07.log |
| S03.model-router-switch-replaces | pass | 124beb3f214c | bullet 9: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-09.log |
| S03.multimodal-router-images | pass | 124beb3f214c | bullet 5: pass; bullet 27: blocked (bullet is labeled blocked) | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-05.log |
| S03.multimodal-router-text | pass | 124beb3f214c | bullet 5: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-05.log |
| S03.profile-concurrency-limits | pass | 124beb3f214c | bullet 14: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-14.log |
| S03.profile-migration | pass | 124beb3f214c | bullet 14: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-14.log |
| S03.profile-save-load | pass | 124beb3f214c | bullet 14: pass; bullet 26: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-14.log |
| S03.profile-secrets | pass | 124beb3f214c | bullet 13: pass; bullet 14: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-13.log |
| S03.provider-connections | pass | 124beb3f214c | bullet 15: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-15.log |
| S03.random-router | pass | 124beb3f214c | bullet 6: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-06.log |
| S03.registry-crud | pass | 124beb3f214c | bullet 1: pass; bullet 26: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-01.log |
| S03.registry-independent-metrics | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-01.log |
| S03.route-task-to-model | pass | 124beb3f214c | bullet 21: pass; bullet 22: pass; bullet 27: blocked (bullet is labeled blocked) | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-21.log |
| S03.router-validation | pass | 124beb3f214c | bullet 6: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-06.log |
| S03.session-per-conversation | pass | 124beb3f214c | bullet 3: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-03.log |
| S03.subscription-login | pass | 124beb3f214c | bullet 24: pass; bullet 28: blocked (bullet is labeled blocked) | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-24.log |
| S03.subscription-requests | pass | 124beb3f214c | bullet 24: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-24.log |
| S03.switch-keeps-usage | pass | 124beb3f214c | bullet 18: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-18.log |
| S03.switch-llm-object | pass | 124beb3f214c | bullet 17: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-17.log |
| S03.switch-llm-tool | pass | 124beb3f214c | bullet 20: pass; bullet 27: blocked (bullet is labeled blocked) | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-20.log |
| S03.switch-profile | pass | 124beb3f214c | bullet 16: pass; bullet 25: pass; bullet 27: blocked (bullet is labeled blocked) | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-16.log |
| S03.switch-reasoning-effort | pass | 124beb3f214c | bullet 19: pass | /tmp/claude-0/scratch/sdk/sdk2-S03/transcripts/S03-llm-routing-profiles-19.log |
| S04.arun-interrupt | pass | 124beb3f214c | bullet 16: pass; bullet 41: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-16.log |
| S04.arun-pause-persisted | pass | 124beb3f214c | bullet 17: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-17.log |
| S04.ask-agent-usage-saved | pass | 124beb3f214c | bullet 5: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-05.log |
| S04.async-callback | pass | 124beb3f214c | bullet 15: pass; bullet 40: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-15.log |
| S04.callbacks | pass | 124beb3f214c | bullet 2: pass; bullet 8: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-02.log |
| S04.cancel-token | pass | 124beb3f214c | bullet 18: pass; bullet 41: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-18.log |
| S04.cipher-any-key | pass | 124beb3f214c | bullet 23: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-23.log |
| S04.close | pass | 124beb3f214c | bullet 11: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-11.log |
| S04.conversation-id | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-01.log |
| S04.conversation-sender | pass | 124beb3f214c | bullet 34: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-34.log |
| S04.custom-file-store | pass | 124beb3f214c | bullet 7: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-07.log |
| S04.factory | pass | 124beb3f214c | bullet 1: pass; bullet 39: pass; bullet 43: blocked (bullet is labeled blocked) | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-01.log |
| S04.final-response | pass | 124beb3f214c | bullet 31: pass; bullet 39: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-31.log |
| S04.fork | pass | 124beb3f214c | bullet 21: pass; bullet 41: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-21.log |
| S04.fork-branch | pass | 124beb3f214c | bullet 24: pass; bullet 41: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-24.log |
| S04.fork-keeps-secrets | pass | 124beb3f214c | bullet 22: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-22.log |
| S04.goal-asked | pass | 124beb3f214c | bullet 28: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-28.log |
| S04.goal-asked-branch | pass | 124beb3f214c | bullet 29: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-29.log |
| S04.goal-check | pass | 124beb3f214c | bullet 26: pass | /tmp/claude-0/scratch/sdk/coord-S04-lint/transcripts/S04-local-conversation-26.log |
| S04.goal-guards | pass | 124beb3f214c | bullet 27: pass | /tmp/claude-0/scratch/sdk/coord-S04-lint/transcripts/S04-local-conversation-27.log |
| S04.goal-loop | pass | 124beb3f214c | bullet 25: pass; bullet 41: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-25.log |
| S04.interactive-terminal | pass | 124beb3f214c | bullet 30: pass; bullet 42: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-30.log |
| S04.pause | pass | 124beb3f214c | bullet 12: pass; bullet 13: pass; bullet 40: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-12.log |
| S04.pause-during-startup | pass | 124beb3f214c | bullet 14: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-14.log |
| S04.persist-events | pass | 124beb3f214c | bullet 2: pass; bullet 3: pass; bullet 40: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-02.log |
| S04.resolution-judge | pass | 124beb3f214c | bullet 38: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-38.log |
| S04.resolution-verdict | pass | 124beb3f214c | bullet 37: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-37.log |
| S04.resume | pass | 124beb3f214c | bullet 2: pass; bullet 4: pass; bullet 39: pass; bullet 40: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-02.log |
| S04.resume-agent-compat | pass | 124beb3f214c | bullet 6: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-06.log |
| S04.run-error | pass | 124beb3f214c | bullet 9: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-09.log |
| S04.run-full-disk | pass | 124beb3f214c | bullet 10: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-10.log |
| S04.secrets-constructor | pass | 124beb3f214c | bullet 19: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-19.log |
| S04.secrets-masking | pass | 124beb3f214c | bullet 19: pass; bullet 40: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-19.log |
| S04.secrets-update | pass | 124beb3f214c | bullet 19: pass; bullet 40: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-19.log |
| S04.send-message-id | pass | 124beb3f214c | bullet 35: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-35.log |
| S04.stats | pass | 124beb3f214c | bullet 33: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-33.log |
| S04.title-and-tags | pass | 124beb3f214c | bullet 31: pass; bullet 41: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-31.log |
| S04.turn-pickup | pass | 124beb3f214c | bullet 36: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-36.log |
| S04.visualizer-custom | pass | 124beb3f214c | bullet 20: pass; bullet 41: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-20.log |
| S04.visualizer-default | pass | 124beb3f214c | bullet 20: pass; bullet 40: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-20.log |
| S05.batch-user-input | pass | 124beb3f214c | bullet 3: pass | /tmp/claude-0/scratch/sdk/v-sdk-S05/transcripts/S05-events-03.log |
| S05.completion-log-event | pass | 124beb3f214c | bullet 5: pass | /tmp/claude-0/scratch/sdk/v-sdk-S05/transcripts/S05-events-05.log |
| S05.error-classification | pass | 124beb3f214c | bullet 5: pass; bullet 6: pass; bullet 7: pass | /tmp/claude-0/scratch/sdk/v-sdk-S05-rerun/transcripts/S05-events-05.log |
| S05.event-base | pass | 124beb3f214c | bullet 1: pass; bullet 4: pass | /tmp/claude-0/scratch/sdk/v-sdk-S05/transcripts/S05-events-01.log |
| S05.event-cache | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/v-sdk-S05/transcripts/S05-events-01.log |
| S05.event-log-append | pass | 124beb3f214c | bullet 8: pass | /tmp/claude-0/scratch/sdk/v-sdk-S05/transcripts/S05-events-08.log |
| S05.event-log-files | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/v-sdk-S05/transcripts/S05-events-01.log |
| S05.event-log-recovery | pass | 124beb3f214c | bullet 3: pass | /tmp/claude-0/scratch/sdk/v-sdk-S04/transcripts/S04-local-conversation-03.log |
| S05.event-tree | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/v-sdk-S05/transcripts/S05-events-01.log |
| S05.events-to-messages | pass | 124beb3f214c | bullet 1: pass; bullet 2: pass; bullet 11: pass; bullet 13: pass | /tmp/claude-0/scratch/sdk/v-sdk-S05/transcripts/S05-events-01.log |
| S05.json-roundtrip | pass | 124beb3f214c | bullet 1: pass; bullet 11: pass; bullet 12: pass | /tmp/claude-0/scratch/sdk/v-sdk-S05/transcripts/S05-events-01.log |
| S05.naive-stored-timestamp | pass | 124beb3f214c | bullet 4: pass | /tmp/claude-0/scratch/sdk/v-sdk-S05/transcripts/S05-events-04.log |
| S05.openai-format | pass | 124beb3f214c | bullet 1: pass; bullet 11: pass; bullet 12: pass | /tmp/claude-0/scratch/sdk/v-sdk-S05/transcripts/S05-events-01.log |
| S05.resume-tool-gone | pass | 124beb3f214c | bullet 10: pass | /tmp/claude-0/scratch/sdk/v-sdk-S05/transcripts/S05-events-10.log |
| S05.resume-transcript | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/v-sdk-S05/transcripts/S05-events-01.log |
| S05.streaming-delta | pass | 124beb3f214c | bullet 5: pass | /tmp/claude-0/scratch/sdk/v-sdk-S05/transcripts/S05-events-05.log |
| S05.system-prompt-blocks | pass | 124beb3f214c | bullet 14: pass | /tmp/claude-0/scratch/sdk/v-sdk-S05/transcripts/S05-events-14.log |
| S05.to-llm-message | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/v-sdk-S05/transcripts/S05-events-01.log |
| S05.unmatched-actions | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/v-sdk-S05/transcripts/S05-events-01.log |
| S05.visualize | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/v-sdk-S05/transcripts/S05-events-01.log |
| S06.condense-pending-action | pass | 124beb3f214c | bullet 16: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-16.log |
| S06.condenser-resume | pass | 124beb3f214c | bullet 18: pass; bullet 21: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-18.log |
| S06.context-datetime | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-01.log |
| S06.context-overflow-request | pass | 124beb3f214c | bullet 17: pass; bullet 24: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-17.log |
| S06.context-secrets | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-01.log |
| S06.context-skills | pass | 124beb3f214c | bullet 1: pass; bullet 23: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-01.log |
| S06.context-suffixes | pass | 124beb3f214c | bullet 1: pass; bullet 23: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-01.log |
| S06.hard-reset | pass | 124beb3f214c | bullet 14: pass; bullet 24: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-14.log |
| S06.manual-condense | pass | 124beb3f214c | bullet 15: pass; bullet 20: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-15.log |
| S06.memory-load | pass | 124beb3f214c | bullet 4: pass; bullet 22: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-04.log |
| S06.memory-write-path | pass | 124beb3f214c | bullet 4: pass; bullet 22: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-04.log |
| S06.noop-condenser | pass | 124beb3f214c | bullet 8: pass; bullet 19: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-08.log |
| S06.observation-dispositions | pass | 124beb3f214c | bullet 9: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-09.log |
| S06.persona-soul | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-02.log |
| S06.pipeline-condenser | pass | 124beb3f214c | bullet 19: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-19.log |
| S06.project-prompt-edits | pass | 124beb3f214c | bullet 3: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-03.log |
| S06.summarizing-reasons | pass | 124beb3f214c | bullet 8: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-08.log |
| S06.summarizing-tokens | pass | 124beb3f214c | bullet 7: pass; bullet 11: pass; bullet 24: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-07.log |
| S06.summary-llm-streaming | pass | 124beb3f214c | bullet 5: pass; bullet 21: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-05.log |
| S06.summary-only-reset | pass | 124beb3f214c | bullet 11: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-11.log |
| S06.system-prompt-custom | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-02.log |
| S06.system-prompt-model-specific | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-02.log |
| S06.system-prompt-registry | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-02.log |
| S06.view | pass | 124beb3f214c | bullet 5: pass; bullet 8: pass | /tmp/claude-0/scratch/sdk/sdk2-S06/transcripts/S06-context-condensers-05.log |
| S06.view-atomicity | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/v-sdk-S05/transcripts/S05-events-02.log |
| S07.agentskills-load | pass | 124beb3f214c | bullet 2: pass; bullet 14: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-02.log |
| S07.agentskills-trigger | pass | 124beb3f214c | bullet 2: pass; bullet 14: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-02.log |
| S07.available-skills-prompt | pass | 124beb3f214c | bullet 2: pass; bullet 3: pass; bullet 12: pass; bullet 17: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-02.log |
| S07.disable-model-invocation | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-02.log |
| S07.inline-commands | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-02.log |
| S07.invoke-skill-autoattach | pass | 124beb3f214c | bullet 2: pass; bullet 12: pass; bullet 14: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-02.log |
| S07.invoke-skill-run | pass | 124beb3f214c | bullet 2: pass; bullet 12: pass; bullet 17: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-02.log |
| S07.keyword-trigger | pass | 124beb3f214c | bullet 1: pass; bullet 13: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-01.log |
| S07.load-project-flag | pass | 124beb3f214c | bullet 5: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-05.log |
| S07.marketplace-install | pass | 124beb3f214c | bullet 7: pass; bullet 8: pass; bullet 16: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-07.log |
| S07.merge-precedence | pass | 124beb3f214c | bullet 5: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-05.log |
| S07.message-suffixes | pass | 124beb3f214c | bullet 1: pass; bullet 13: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-01.log |
| S07.path-rules | pass | 124beb3f214c | bullet 4: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-04.log |
| S07.project-skills | pass | 124beb3f214c | bullet 5: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-05.log |
| S07.public-skills | pass | 124beb3f214c | bullet 9: pass; bullet 10: pass; bullet 13: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-09.log |
| S07.public-skills-switch | pass | 124beb3f214c | bullet 11: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-11.log |
| S07.repo-skill-always-on | pass | 124beb3f214c | bullet 1: pass; bullet 13: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-01.log |
| S07.resources | pass | 124beb3f214c | bullet 2: pass; bullet 14: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-02.log |
| S07.serialization | pass | 124beb3f214c | bullet 1: pass; bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-01.log |
| S07.skill-mcp-json | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-02.log |
| S07.task-trigger | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-01.log |
| S07.trigger-once | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-01.log |
| S07.user-skills | pass | 124beb3f214c | bullet 5: pass | /tmp/claude-0/scratch/sdk/sdk1-S07/transcripts/S07-skills-05.log |
| S08.agent-plugins-layout | pass | 124beb3f214c | bullet 1: pass; bullet 21: pass | /tmp/claude-0/scratch/sdk/sdk2-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.agent-plugins-mcp | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.claude-code-layout | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.commands-as-skills | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.fetch-cache | pass | 124beb3f214c | bullet 4: pass; bullet 5: pass; bullet 6: pass; bullet 20: pass | /tmp/claude-0/scratch/sdk/sdk2-S08/transcripts/S08-plugins-marketplace-04.log |
| S08.installation-manager | pass | 124beb3f214c | bullet 10: pass | /tmp/claude-0/scratch/sdk/sdk2-S08/transcripts/S08-plugins-marketplace-10.log |
| S08.installed-plugins | pass | 124beb3f214c | bullet 7: pass; bullet 9: pass; bullet 20: pass | /tmp/claude-0/scratch/sdk/sdk2-S08/transcripts/S08-plugins-marketplace-07.log |
| S08.load-plugin-runtime | pass | 124beb3f214c | bullet 14: pass | /tmp/claude-0/scratch/sdk/sdk2-S08/transcripts/S08-plugins-marketplace-14.log |
| S08.marketplace-auto-load | pass | 124beb3f214c | bullet 13: pass | /tmp/claude-0/scratch/sdk/sdk2-S08/transcripts/S08-plugins-marketplace-13.log |
| S08.marketplace-catalog | pass | 124beb3f214c | bullet 15: pass; bullet 16: pass | /tmp/claude-0/scratch/sdk/sdk2-S08/transcripts/S08-plugins-marketplace-15.log |
| S08.marketplace-catalog-kinds | pass | 124beb3f214c | bullet 15: pass | /tmp/claude-0/scratch/sdk/sdk2-S08/transcripts/S08-plugins-marketplace-15.log |
| S08.marketplace-import-path | pass | 124beb3f214c | bullet 19: pass | /tmp/claude-0/scratch/sdk/sdk2-S08/transcripts/S08-plugins-marketplace-19.log |
| S08.marketplace-manifest | pass | 124beb3f214c | bullet 11: pass; bullet 22: pass | /tmp/claude-0/scratch/sdk/sdk2-S08/transcripts/S08-plugins-marketplace-11.log |
| S08.marketplace-registry | pass | 124beb3f214c | bullet 12: pass | /tmp/claude-0/scratch/sdk/sdk2-S08/transcripts/S08-plugins-marketplace-12.log |
| S08.merge-semantics | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.path-containment | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.plugin-agents | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk2-S08/transcripts/S08-plugins-marketplace-02.log |
| S08.resolved-refs | pass | 124beb3f214c | bullet 2: pass; bullet 20: pass | /tmp/claude-0/scratch/sdk/sdk2-S08/transcripts/S08-plugins-marketplace-02.log |
| S08.secret-expansion | pass | 124beb3f214c | bullet 3: pass | /tmp/claude-0/scratch/sdk/sdk2-S08/transcripts/S08-plugins-marketplace-03.log |
| S08.source-parsing | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S08/transcripts/S08-plugins-marketplace-01.log |
| S08.strict-fetch | pass | 124beb3f214c | bullet 17: pass; bullet 18: pass | /tmp/claude-0/scratch/sdk/sdk2-S08/transcripts/S08-plugins-marketplace-17.log |
| S09.argument-validation | pass | 124beb3f214c | bullet 1: pass; bullet 14: pass | /tmp/claude-0/scratch/sdk/sdk2-S09/transcripts/S09-mcp-01.log |
| S09.config-model | pass | 124beb3f214c | bullet 14: pass | /tmp/claude-0/scratch/sdk/sdk2-S09/transcripts/S09-mcp-14.log |
| S09.config-secrets | pass | 124beb3f214c | bullet 1: pass; bullet 14: pass | /tmp/claude-0/scratch/sdk/sdk2-S09/transcripts/S09-mcp-01.log |
| S09.config-var-expansion | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S09/transcripts/S09-mcp-01.log |
| S09.enabled-flag | pass | 124beb3f214c | bullet 5: pass | /tmp/claude-0/scratch/sdk/sdk2-S09/transcripts/S09-mcp-05.log |
| S09.filter-tools-regex | pass | 124beb3f214c | bullet 2: pass; bullet 17: pass | /tmp/claude-0/scratch/sdk/sdk2-S09/transcripts/S09-mcp-02.log |
| S09.http-sse-server | pass | 124beb3f214c | bullet 7: pass | /tmp/claude-0/scratch/sdk/sdk2-S09/transcripts/S09-mcp-07.log |
| S09.listing-timeout | pass | 124beb3f214c | bullet 6: pass | /tmp/claude-0/scratch/sdk/sdk2-S09/transcripts/S09-mcp-06.log |
| S09.oauth | pass | 124beb3f214c | bullet 10: pass; bullet 11: blocked (bullet is labeled blocked) | /tmp/claude-0/scratch/sdk/sdk2-S09/transcripts/S09-mcp-10.log |
| S09.protocol-negotiation | pass | 124beb3f214c | bullet 8: pass | /tmp/claude-0/scratch/sdk/sdk2-S09/transcripts/S09-mcp-08.log |
| S09.runtime-add-resume | pass | 124beb3f214c | bullet 20: pass | /tmp/claude-0/scratch/sdk/sdk2-S09/transcripts/S09-mcp-20.log |
| S09.runtime-add-retry-failed | pass | 124beb3f214c | bullet 19: pass | /tmp/claude-0/scratch/sdk/sdk2-S09/transcripts/S09-mcp-19.log |
| S09.runtime-add-servers | pass | 124beb3f214c | bullet 18: pass | /tmp/claude-0/scratch/sdk/sdk2-S09/transcripts/S09-mcp-18.log |
| S09.schema-conversion | pass | 124beb3f214c | bullet 1: pass; bullet 14: pass; bullet 16: pass | /tmp/claude-0/scratch/sdk/sdk2-S09/transcripts/S09-mcp-01.log |
| S09.secret-refs-in-calls | pass | 124beb3f214c | bullet 1: pass; bullet 16: pass | /tmp/claude-0/scratch/sdk/sdk2-S09/transcripts/S09-mcp-01.log |
| S09.session-reuse | pass | 124beb3f214c | bullet 1: pass; bullet 8: pass | /tmp/claude-0/scratch/sdk/sdk2-S09/transcripts/S09-mcp-01.log |
| S09.startup-budget | pass | 124beb3f214c | bullet 21: pass | /tmp/claude-0/scratch/sdk/sdk2-S09/transcripts/S09-mcp-21.log |
| S09.static-auth | pass | 124beb3f214c | bullet 9: pass | /tmp/claude-0/scratch/sdk/sdk2-S09/transcripts/S09-mcp-09.log |
| S09.stdio-server | pass | 124beb3f214c | bullet 1: pass; bullet 7: pass; bullet 16: pass; bullet 17: pass | /tmp/claude-0/scratch/sdk/sdk2-S09/transcripts/S09-mcp-01.log |
| S09.tool-serialization | pass | 124beb3f214c | bullet 14: pass | /tmp/claude-0/scratch/sdk/sdk2-S09/transcripts/S09-mcp-14.log |
| S09.tools-list-changed | pass | 124beb3f214c | bullet 1: pass; bullet 8: pass | /tmp/claude-0/scratch/sdk/sdk2-S09/transcripts/S09-mcp-01.log |
| S10.agent-hook | pass | 124beb3f214c | bullet 7: pass; bullet 11: pass | /tmp/claude-0/scratch/sdk/v-sdk-S10/transcripts/S10-hooks-07.log |
| S10.async-hooks | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/v-sdk-S10/transcripts/S10-hooks-01.log |
| S10.blocked-state-persistence | pass | 124beb3f214c | bullet 3: pass | /tmp/claude-0/scratch/sdk/v-sdk-S10/transcripts/S10-hooks-03.log |
| S10.config-discovery | pass | 124beb3f214c | bullet 1: pass; bullet 6: pass | /tmp/claude-0/scratch/sdk/v-sdk-S10/transcripts/S10-hooks-01.log |
| S10.config-format | pass | 124beb3f214c | bullet 6: pass | /tmp/claude-0/scratch/sdk/v-sdk-S10/transcripts/S10-hooks-06.log |
| S10.definition-validation | pass | 124beb3f214c | bullet 6: pass | /tmp/claude-0/scratch/sdk/v-sdk-S10/transcripts/S10-hooks-06.log |
| S10.execution-events | pass | 124beb3f214c | bullet 1: pass; bullet 11: pass | /tmp/claude-0/scratch/sdk/v-sdk-S10/transcripts/S10-hooks-01.log |
| S10.exit-codes | pass | 124beb3f214c | bullet 1: pass; bullet 6: pass | /tmp/claude-0/scratch/sdk/v-sdk-S10/transcripts/S10-hooks-01.log |
| S10.llm-follows-switch | pass | 124beb3f214c | bullet 7: pass | /tmp/claude-0/scratch/sdk/v-sdk-S10/transcripts/S10-hooks-07.log |
| S10.matcher | pass | 124beb3f214c | bullet 1: pass; bullet 6: pass | /tmp/claude-0/scratch/sdk/v-sdk-S10/transcripts/S10-hooks-01.log |
| S10.plugin-hooks-merge | pass | 124beb3f214c | bullet 8: pass | /tmp/claude-0/scratch/sdk/v-sdk-S10/transcripts/S10-hooks-08.log |
| S10.plugin-hooks-reload-once | pass | 124beb3f214c | bullet 9: pass | /tmp/claude-0/scratch/sdk/v-sdk-S10/transcripts/S10-hooks-09.log |
| S10.post-tool-use | pass | 124beb3f214c | bullet 1: pass; bullet 10: pass | /tmp/claude-0/scratch/sdk/v-sdk-S10/transcripts/S10-hooks-01.log |
| S10.pre-tool-use-block | pass | 124beb3f214c | bullet 1: pass; bullet 10: pass | /tmp/claude-0/scratch/sdk/v-sdk-S10/transcripts/S10-hooks-01.log |
| S10.prompt-hook | pass | 124beb3f214c | bullet 7: pass; bullet 12: pass | /tmp/claude-0/scratch/sdk/v-sdk-S10/transcripts/S10-hooks-07.log |
| S10.session-end-on-close | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/v-sdk-S10/transcripts/S10-hooks-01.log |
| S10.session-start | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/v-sdk-S10/transcripts/S10-hooks-01.log |
| S10.stop-hook | pass | 124beb3f214c | bullet 1: pass; bullet 2: pass; bullet 10: pass; bullet 11: pass | /tmp/claude-0/scratch/sdk/v-sdk-S10/transcripts/S10-hooks-01.log |
| S10.user-prompt-block | pass | 124beb3f214c | bullet 3: pass; bullet 4: pass | /tmp/claude-0/scratch/sdk/v-sdk-S10/transcripts/S10-hooks-03.log |
| S10.user-prompt-context | pass | 124beb3f214c | bullet 1: pass; bullet 4: pass; bullet 10: pass | /tmp/claude-0/scratch/sdk/v-sdk-S10/transcripts/S10-hooks-01.log |
| S11.builtin-agents | pass | 124beb3f214c | bullet 7: pass; bullet 9: pass; bullet 14: pass | /tmp/claude-0/scratch/sdk/sdk2-S11/transcripts/S11-subagents-delegation-07.log |
| S11.conversation-autoregister | pass | 124beb3f214c | bullet 9: pass | /tmp/claude-0/scratch/sdk/sdk2-S11/transcripts/S11-subagents-delegation-09.log |
| S11.definition-factory | pass | 124beb3f214c | bullet 6: pass; bullet 15: pass | /tmp/claude-0/scratch/sdk/sdk2-S11-rerun/transcripts/S11-subagents-delegation-06.log |
| S11.definition-model | pass | 124beb3f214c | bullet 6: pass | /tmp/claude-0/scratch/sdk/sdk2-S11/transcripts/S11-subagents-delegation-06.log |
| S11.delegation-visualizer | pass | 124beb3f214c | bullet 13: pass | /tmp/claude-0/scratch/sdk/sdk2-S11/transcripts/S11-subagents-delegation-13.log |
| S11.factory-info | pass | 124beb3f214c | bullet 7: pass; bullet 8: pass | /tmp/claude-0/scratch/sdk/sdk2-S11/transcripts/S11-subagents-delegation-07.log |
| S11.file-discovery | pass | 124beb3f214c | bullet 6: pass | /tmp/claude-0/scratch/sdk/sdk2-S11/transcripts/S11-subagents-delegation-06.log |
| S11.file-precedence | pass | 124beb3f214c | bullet 6: pass | /tmp/claude-0/scratch/sdk/sdk2-S11/transcripts/S11-subagents-delegation-06.log |
| S11.markdown-schema | pass | 124beb3f214c | bullet 6: pass | /tmp/claude-0/scratch/sdk/sdk2-S11/transcripts/S11-subagents-delegation-06.log |
| S11.plugin-agents | pass | 124beb3f214c | bullet 6: pass | /tmp/claude-0/scratch/sdk/sdk2-S11/transcripts/S11-subagents-delegation-06.log |
| S11.register-if-absent | pass | 124beb3f214c | bullet 6: pass | /tmp/claude-0/scratch/sdk/sdk2-S11/transcripts/S11-subagents-delegation-06.log |
| S11.register-programmatic | pass | 124beb3f214c | bullet 1: pass; bullet 6: pass; bullet 14: pass | /tmp/claude-0/scratch/sdk/sdk2-S11/transcripts/S11-subagents-delegation-01.log |
| S11.sub-agent-scope | pass | 124beb3f214c | bullet 12: pass | /tmp/claude-0/scratch/sdk/sdk2-S11/transcripts/S11-subagents-delegation-12.log |
| S11.task-confirmation | pass | 124beb3f214c | bullet 10: pass; bullet 11: pass | /tmp/claude-0/scratch/sdk/sdk2-S11/transcripts/S11-subagents-delegation-10.log |
| S11.task-errors | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-hooks | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-limits | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-metrics | pass | 124beb3f214c | bullet 1: pass; bullet 14: pass | /tmp/claude-0/scratch/sdk/sdk2-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-observability | pass | 124beb3f214c | bullet 3: pass; bullet 5: blocked (bullet is labeled blocked) | /tmp/claude-0/scratch/sdk/sdk2-S11/transcripts/S11-subagents-delegation-03.log |
| S11.task-run | pass | 124beb3f214c | bullet 1: pass; bullet 13: pass | /tmp/claude-0/scratch/sdk/sdk2-S11/transcripts/S11-subagents-delegation-01.log |
| S11.task-secrets | pass | 124beb3f214c | bullet 4: pass | /tmp/claude-0/scratch/sdk/sdk2-S11/transcripts/S11-subagents-delegation-04.log |
| S12.api-evaluate | pass | 124beb3f214c | bullet 3: pass; bullet 5: blocked (bullet is labeled blocked) | /tmp/claude-0/scratch/sdk/sdk2-S12/transcripts/S12-critic-03.log |
| S12.api-followup-prompt | pass | 124beb3f214c | bullet 1: pass; bullet 3: pass | /tmp/claude-0/scratch/sdk/sdk2-S12/transcripts/S12-critic-01.log |
| S12.api-key-handling | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S12/transcripts/S12-critic-01.log |
| S12.chat-template | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S12/transcripts/S12-critic-01.log |
| S12.critic-display | pass | 124beb3f214c | bullet 1: pass; bullet 3: pass | /tmp/claude-0/scratch/sdk/sdk2-S12/transcripts/S12-critic-01.log |
| S12.critic-result | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S12/transcripts/S12-critic-01.log |
| S12.custom-refine-policy | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S12/transcripts/S12-critic-01.log |
| S12.end-to-end-refinement | pass | 124beb3f214c | bullet 3: pass; bullet 4: pass; bullet 5: blocked (bullet is labeled blocked) | /tmp/claude-0/scratch/sdk/sdk2-S12/transcripts/S12-critic-03.log |
| S12.eval-mode | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk2-S12/transcripts/S12-critic-02.log |
| S12.refinement-config | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S12/transcripts/S12-critic-01.log |
| S12.refinement-decision | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk2-S12/transcripts/S12-critic-02.log |
| S12.refinement-followup | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk2-S12/transcripts/S12-critic-02.log |
| S12.result-on-events | pass | 124beb3f214c | bullet 2: pass; bullet 4: pass | /tmp/claude-0/scratch/sdk/sdk2-S12/transcripts/S12-critic-02.log |
| S12.rule-critics | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S12/transcripts/S12-critic-01.log |
| S12.settings-critic | pass | 124beb3f214c | bullet 1: pass; bullet 3: pass | /tmp/claude-0/scratch/sdk/sdk2-S12/transcripts/S12-critic-01.log |
| S13.analysis-event | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-01.log |
| S13.confirm-decision-none | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-02.log |
| S13.confirm-decision-reject | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-02.log |
| S13.confirm-decision-reload | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-02.log |
| S13.confirm-wait | pass | 124beb3f214c | bullet 1: pass; bullet 11: pass | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-01.log |
| S13.ensemble | pass | 124beb3f214c | bullet 5: pass; bullet 13: pass | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-05.log |
| S13.grayswan | pass | 124beb3f214c | bullet 5: pass | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-05.log |
| S13.llm-analyzer | pass | 124beb3f214c | bullet 1: pass; bullet 11: pass; bullet 15: blocked (bullet is labeled blocked) | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-01.log |
| S13.mask-async | pass | 124beb3f214c | bullet 9: pass | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-09.log |
| S13.mask-models | pass | 124beb3f214c | bullet 6: pass | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-06.log |
| S13.mask-thinking | pass | 124beb3f214c | bullet 10: pass | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-10.log |
| S13.mask-tool-output | pass | 124beb3f214c | bullet 6: pass | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-06.log |
| S13.pattern-analyzer | pass | 124beb3f214c | bullet 5: pass | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-05.log |
| S13.policies | pass | 124beb3f214c | bullet 5: pass; bullet 13: pass | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-05.log |
| S13.policy-rails | pass | 124beb3f214c | bullet 5: pass | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-05.log |
| S13.risk-extraction | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-01.log |
| S13.risk-levels | pass | 124beb3f214c | bullet 5: pass | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-05.log |
| S13.secret-injection | pass | 124beb3f214c | bullet 6: pass; bullet 14: pass | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-06.log |
| S13.secret-sources | pass | 124beb3f214c | bullet 6: pass | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-06.log |
| S13.security-policy-prompt | pass | 124beb3f214c | bullet 1: pass; bullet 12: pass | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-01.log |
| S13.settings-security | pass | 124beb3f214c | bullet 5: pass | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-05.log |
| S13.toolshield | pass | 124beb3f214c | bullet 5: pass | /tmp/claude-0/scratch/sdk/sdk2-S13/transcripts/S13-security-confirmation-05.log |
| S16.ask-user-answer | pass | 124beb3f214c | bullet 16: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-16.log |
| S16.ask-user-chat-reply | pass | 124beb3f214c | bullet 16: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-16.log |
| S16.ask-user-holds-completion | pass | 124beb3f214c | bullet 16: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-16.log |
| S16.ask-user-tool | pass | 124beb3f214c | bullet 16: pass; bullet 18: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-16.log |
| S16.conversation-mention-link | pass | 124beb3f214c | bullet 15: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-15.log |
| S16.conversation-mention-tools | pass | 124beb3f214c | bullet 15: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-15.log |
| S16.message-edit-event | pass | 124beb3f214c | bullet 13: pass; bullet 14: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-13.log |
| S16.message-edit-llm-view | pass | 124beb3f214c | bullet 13: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-13.log |
| S16.message-edit-tool | pass | 124beb3f214c | bullet 13: pass; bullet 14: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-13.log |
| S16.oracle-consult | pass | 124beb3f214c | bullet 4: pass; bullet 8: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-04.log |
| S16.oracle-errors | pass | 124beb3f214c | bullet 4: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-04.log |
| S16.oracle-tool | pass | 124beb3f214c | bullet 4: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-04.log |
| S16.plan-edit-restriction | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-02.log |
| S16.plan-file-headers | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-02.log |
| S16.plan-file-location | pass | 124beb3f214c | bullet 2: pass; bullet 3: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-02.log |
| S16.plan-then-execute | pass | 124beb3f214c | bullet 2: pass; bullet 7: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-02.log |
| S16.planning-agent | pass | 124beb3f214c | bullet 2: pass; bullet 7: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-02.log |
| S16.planning-tools | pass | 124beb3f214c | bullet 2: pass; bullet 3: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-02.log |
| S16.reactions | pass | 124beb3f214c | bullet 11: pass; bullet 12: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-11.log |
| S16.task-tracker-persistence | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-01.log |
| S16.task-tracker-plan-view | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-01.log |
| S16.tom-consult | pass | 124beb3f214c | bullet 5: pass; bullet 9: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-05.log |
| S16.tom-sleeptime | pass | 124beb3f214c | bullet 5: pass; bullet 9: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-05.log |
| S16.tom-storage-root | pass | 124beb3f214c | bullet 5: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-05.log |
| S16.user-input-schema | pass | 124beb3f214c | bullet 17: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-17.log |
| S16.workflow-errors-and-output | pass | 124beb3f214c | bullet 6: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-06.log |
| S16.workflow-fan-out | pass | 124beb3f214c | bullet 6: pass; bullet 10: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-06.log |
| S16.workflow-lifecycle | pass | 124beb3f214c | bullet 6: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-06.log |
| S16.workflow-pipeline | pass | 124beb3f214c | bullet 6: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-06.log |
| S16.workflow-script-validation | pass | 124beb3f214c | bullet 6: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-06.log |
| S16.workflow-toolset | pass | 124beb3f214c | bullet 6: pass; bullet 10: pass | /tmp/claude-0/scratch/sdk/v-sdk-S16/transcripts/S16-planning-workflow-tools-06.log |
| S17.agent-tool-init | pass | 124beb3f214c | bullet 7: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-07.log |
| S17.annotations-and-resources | pass | 124beb3f214c | bullet 1: pass; bullet 3: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.auto-naming | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.auto-registration | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.catalog | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.client-tool-ack | pass | 124beb3f214c | bullet 8: pass; bullet 11: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-08.log |
| S17.client-tool-registration | pass | 124beb3f214c | bullet 9: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-09.log |
| S17.client-tool-schema | pass | 124beb3f214c | bullet 8: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-08.log |
| S17.client-tool-spec | pass | 124beb3f214c | bullet 9: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-09.log |
| S17.client-tools-conversation | pass | 124beb3f214c | bullet 8: pass; bullet 9: pass; bullet 11: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-08.log |
| S17.custom-tool-definition | pass | 124beb3f214c | bullet 1: pass; bullet 3: pass; bullet 10: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.execute-tool | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.injected-fields | pass | 124beb3f214c | bullet 3: pass; bullet 4: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.llm-schemas | pass | 124beb3f214c | bullet 3: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.module-qualnames | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.output-coercion | pass | 124beb3f214c | bullet 3: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.py-type | pass | 124beb3f214c | bullet 3: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.register-tool | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-02.log |
| S17.resolve-tool | pass | 124beb3f214c | bullet 1: pass; bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.schema-opt-out | pass | 124beb3f214c | bullet 4: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-04.log |
| S17.schema-serialization | pass | 124beb3f214c | bullet 3: pass; bullet 6: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-03.log |
| S17.tool-set | pass | 124beb3f214c | bullet 1: pass; bullet 10: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.tool-spec | pass | 124beb3f214c | bullet 1: pass; bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-01.log |
| S17.usability | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk2-S17/transcripts/S17-custom-and-client-tools-02.log |
| S19.acp-providers-catalog | pass | 124beb3f214c | bullet 4: pass; bullet 5: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-04.log |
| S19.acp-settings | pass | 124beb3f214c | bullet 2: pass; bullet 4: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-02.log |
| S19.apply-diff | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-02.log |
| S19.condenser-settings | pass | 124beb3f214c | bullet 1: pass; bullet 18: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-01.log |
| S19.conversation-budget | pass | 124beb3f214c | bullet 12: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-12.log |
| S19.conversation-settings | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-02.log |
| S19.credential-binding | pass | 124beb3f214c | bullet 17: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-17.log |
| S19.mcp-config-secrets | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-01.log |
| S19.persisted-baselines | pass | 124beb3f214c | bullet 6: pass; bullet 7: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-06.log |
| S19.profile-llm-routes | pass | 124beb3f214c | bullet 11: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-11.log |
| S19.profile-migrations | pass | 124beb3f214c | bullet 8: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-08.log |
| S19.profile-model | pass | 124beb3f214c | bullet 8: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-08.log |
| S19.profile-refs | pass | 124beb3f214c | bullet 8: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-08.log |
| S19.profile-resolve | pass | 124beb3f214c | bullet 8: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-08.log |
| S19.profile-sandbox | pass | 124beb3f214c | bullet 14: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-14.log |
| S19.profile-sandbox-grouping | pass | 124beb3f214c | bullet 15: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-15.log |
| S19.profile-sandbox-permission-level | pass | 124beb3f214c | bullet 16: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-16.log |
| S19.profile-seed | pass | 124beb3f214c | bullet 8: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-08.log |
| S19.profile-store | pass | 124beb3f214c | bullet 8: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-08.log |
| S19.profile-store-case-names | pass | 124beb3f214c | bullet 9: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-09.log |
| S19.pypi-baseline-gate | pass | 124beb3f214c | bullet 7: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-07.log |
| S19.retired-switches | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-01.log |
| S19.schema-export | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-02.log |
| S19.schema-migrations | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-02.log |
| S19.send-message-request | pass | 124beb3f214c | bullet 13: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-13.log |
| S19.settings-create-agent | pass | 124beb3f214c | bullet 1: pass; bullet 18: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-01.log |
| S19.settings-roundtrip | pass | 124beb3f214c | bullet 1: pass; bullet 18: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-01.log |
| S19.settings-tools | pass | 124beb3f214c | bullet 1: pass; bullet 18: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-01.log |
| S19.subscription-llm-settings | pass | 124beb3f214c | bullet 2: pass; bullet 3: blocked (bullet is labeled blocked) | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-02.log |
| S19.tool-concurrency-persona | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-01.log |
| S19.validate-dispatch | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-02.log |
| S19.verification-settings | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/v-sdk-S19/transcripts/S19-settings-01.log |
| S20.automation-context | pass | 124beb3f214c | bullet 8: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-08.log |
| S20.automation-headers | pass | 124beb3f214c | bullet 8: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-08.log |
| S20.automation-kwargs | pass | 124beb3f214c | bullet 8: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-08.log |
| S20.conversation-args | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-01.log |
| S20.delegate-trace | pass | 124beb3f214c | bullet 6: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-06.log |
| S20.enable-gate | pass | 124beb3f214c | bullet 1: pass; bullet 3: pass; bullet 7: pass; bullet 8: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-01.log |
| S20.env-conversation-defaults | pass | 124beb3f214c | bullet 2: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-02.log |
| S20.external-entry | pass | 124beb3f214c | bullet 2: pass; bullet 7: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-02.log |
| S20.gateway-attribution | pass | 124beb3f214c | bullet 11: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-11.log |
| S20.get-env | pass | 124beb3f214c | bullet 8: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-08.log |
| S20.laminar-init | pass | 124beb3f214c | bullet 3: pass; bullet 17: blocked (bullet is labeled blocked) | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-03.log |
| S20.lazy-import | pass | 124beb3f214c | bullet 7: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-07.log |
| S20.llm-retry-log | pass | 124beb3f214c | bullet 10: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-10.log |
| S20.llm-span | pass | 124beb3f214c | bullet 4: pass; bullet 12: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-04.log |
| S20.llm-span-content | pass | 124beb3f214c | bullet 5: pass; bullet 12: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-05.log |
| S20.logger-config | pass | 124beb3f214c | bullet 9: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-09.log |
| S20.logger-quiet-thirdparty | pass | 124beb3f214c | bullet 9: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-09.log |
| S20.otel-backend | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-01.log |
| S20.parallel-span-context | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-01.log |
| S20.rolling-log-view | pass | 124beb3f214c | bullet 9: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-09.log |
| S20.root-span | pass | 124beb3f214c | bullet 1: pass; bullet 12: pass; bullet 17: blocked (bullet is labeled blocked) | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-01.log |
| S20.step-and-tool-spans | pass | 124beb3f214c | bullet 1: pass; bullet 12: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-01.log |
| S20.trajectory-capture | pass | 124beb3f214c | bullet 13: pass; bullet 16: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-13.log |
| S20.trajectory-journal-lost | pass | 124beb3f214c | bullet 15: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-15.log |
| S20.trajectory-model-calls | pass | 124beb3f214c | bullet 16: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-16.log |
| S20.trajectory-resume | pass | 124beb3f214c | bullet 13: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-13.log |
| S20.utility-operation-metadata | pass | 124beb3f214c | bullet 4: pass | /tmp/claude-0/scratch/sdk/sdk2-S20/transcripts/S20-observability-04.log |
| S21.ask-agent | pass | 124beb3f214c | bullet 2: pass; bullet 21: blocked (bullet is labeled blocked) | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-02.log |
| S21.auth-selection | pass | 124beb3f214c | bullet 14: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-14.log |
| S21.cancel-pause | pass | 124beb3f214c | bullet 11: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-11.log |
| S21.cleanup | pass | 124beb3f214c | bullet 1: pass; bullet 12: pass; bullet 13: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-01.log |
| S21.close-mid-prompt | pass | 124beb3f214c | bullet 13: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-13.log |
| S21.construct | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-01.log |
| S21.effort | pass | 124beb3f214c | bullet 16: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-16.log |
| S21.effort-switch | pass | 124beb3f214c | bullet 16: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-16.log |
| S21.file-secrets | pass | 124beb3f214c | bullet 14: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-14.log |
| S21.handshake-live | pass | 124beb3f214c | bullet 20: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-20.log |
| S21.init-state | pass | 124beb3f214c | bullet 1: pass; bullet 6: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-01.log |
| S21.masking | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-01.log |
| S21.mcp-forwarding | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-01.log |
| S21.model-discovery | pass | 124beb3f214c | bullet 15: pass; bullet 16: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-15.log |
| S21.model-selection | pass | 124beb3f214c | bullet 1: pass; bullet 5: pass; bullet 14: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-01.log |
| S21.model-switch | pass | 124beb3f214c | bullet 1: pass; bullet 17: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-01.log |
| S21.model-switch-refusal | pass | 124beb3f214c | bullet 17: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-17.log |
| S21.permissions-auto-approve | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-01.log |
| S21.provider-registry | pass | 124beb3f214c | bullet 19: pass; bullet 20: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-19.log |
| S21.secrets-env | pass | 124beb3f214c | bullet 1: pass; bullet 14: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-01.log |
| S21.session-resume | pass | 124beb3f214c | bullet 5: pass; bullet 10: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-05.log |
| S21.settings | pass | 124beb3f214c | bullet 15: pass; bullet 16: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-15.log |
| S21.step | pass | 124beb3f214c | bullet 1: pass; bullet 21: blocked (bullet is labeled blocked) | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-01.log |
| S21.timeouts-retry | pass | 124beb3f214c | bullet 6: pass; bullet 8: pass; bullet 9: pass; bullet 10: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-06.log |
| S21.tool-call-events | pass | 124beb3f214c | bullet 1: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-01.log |
| S21.tracing | pass | 124beb3f214c | bullet 18: pass | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-18.log |
| S21.usage-cost | pass | 124beb3f214c | bullet 1: pass; bullet 3: pass; bullet 4: pass; bullet 21: blocked (bullet is labeled blocked) | /tmp/claude-0/scratch/sdk/v-sdk-S21/transcripts/S21-acp-agent-01.log |
