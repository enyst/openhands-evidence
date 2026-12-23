## Conflicting attempts

- S13.llm-analyzer: fail at 2026-12-23T08:29:07+00:00, pass at 2026-12-23T08:43:04+00:00

## Checks

| Feature | Result | Revision | Note | Transcript |
|---|---|---|---|---|
| S13.confirm-approve-reject | fail | 030faaab061e | bullet 1: pass; bullet 4: fail (block 1 exited 1); bullet 11: fail (block 1 exited 1); bullet 15: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/V-S13-rerun/transcripts/S13-security-confirmation-04.log |
| S13.confirm-wait | fail | 030faaab061e | bullet 1: pass; bullet 10: fail (block 1 exited 1) | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-10.log |
| S13.mask-output | fail | 030faaab061e | bullet 5: pass; bullet 6: fail (block 1 exited 1); bullet 7: pass; bullet 13: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-06.log |
| S13.secret-registry | fail | 030faaab061e | bullet 5: pass; bullet 6: fail (block 1 exited 1) | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-06.log |
| S20.trajectory-export | fail | 030faaab061e | bullet 13: pass; bullet 14: fail (block 1 exited 1) | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-14.log |
| S21.npx-cache-warm | fail | 030faaab061e | bullet 7: fail (block 1 exited 1) | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-07.log |
| S21.remote-tool-call-merge | fail | 030faaab061e | bullet 20: fail (block 1 exited 1) | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-20.log |
| S19.profile-store-case-variant | blocked | 030faaab061e | bullet 10: blocked (block 1 is blocked (exit 3: a missing prerequisite)) | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-10.log |
| S21.live-turn | blocked | 030faaab061e | bullet 19: blocked (bullet is labeled blocked) |  |
| S03.switch-reasoning-effort | pass | 030faaab061e | bullet 19: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S03/transcripts/S03-llm-routing-profiles-19.log |
| S12.api-evaluate | pass | 030faaab061e | bullet 3: pass; bullet 5: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S12/transcripts/S12-critic-03.log |
| S12.api-followup-prompt | pass | 030faaab061e | bullet 1: pass; bullet 3: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S12/transcripts/S12-critic-01.log |
| S12.api-key-handling | pass | 030faaab061e | bullet 1: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S12/transcripts/S12-critic-01.log |
| S12.chat-template | pass | 030faaab061e | bullet 1: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S12/transcripts/S12-critic-01.log |
| S12.critic-display | pass | 030faaab061e | bullet 1: pass; bullet 3: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S12/transcripts/S12-critic-01.log |
| S12.critic-result | pass | 030faaab061e | bullet 1: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S12/transcripts/S12-critic-01.log |
| S12.custom-refine-policy | pass | 030faaab061e | bullet 1: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S12/transcripts/S12-critic-01.log |
| S12.end-to-end-refinement | pass | 030faaab061e | bullet 3: pass; bullet 4: pass; bullet 5: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S12/transcripts/S12-critic-03.log |
| S12.eval-mode | pass | 030faaab061e | bullet 2: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S12/transcripts/S12-critic-02.log |
| S12.refinement-config | pass | 030faaab061e | bullet 1: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S12/transcripts/S12-critic-01.log |
| S12.refinement-decision | pass | 030faaab061e | bullet 2: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S12/transcripts/S12-critic-02.log |
| S12.refinement-followup | pass | 030faaab061e | bullet 2: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S12/transcripts/S12-critic-02.log |
| S12.result-on-events | pass | 030faaab061e | bullet 2: pass; bullet 4: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S12/transcripts/S12-critic-02.log |
| S12.rule-critics | pass | 030faaab061e | bullet 1: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S12/transcripts/S12-critic-01.log |
| S12.settings-critic | pass | 030faaab061e | bullet 1: pass; bullet 3: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S12/transcripts/S12-critic-01.log |
| S13.analysis-event | pass | 030faaab061e | bullet 1: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-01.log |
| S13.confirm-decision-approve | pass | 030faaab061e | bullet 2: pass; bullet 3: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-02.log |
| S13.confirm-decision-none | pass | 030faaab061e | bullet 2: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-02.log |
| S13.confirm-decision-reject | pass | 030faaab061e | bullet 2: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-02.log |
| S13.confirm-decision-reload | pass | 030faaab061e | bullet 2: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-02.log |
| S13.ensemble | pass | 030faaab061e | bullet 4: pass; bullet 12: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-04.log |
| S13.grayswan | pass | 030faaab061e | bullet 4: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-04.log |
| S13.llm-analyzer | pass | 030faaab061e | bullet 1: pass; bullet 10: pass; bullet 14: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13-rerun/transcripts/S13-security-confirmation-01.log |
| S13.mask-async | pass | 030faaab061e | bullet 8: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-08.log |
| S13.mask-models | pass | 030faaab061e | bullet 5: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-05.log |
| S13.mask-thinking | pass | 030faaab061e | bullet 9: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-09.log |
| S13.mask-tool-output | pass | 030faaab061e | bullet 5: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-05.log |
| S13.pattern-analyzer | pass | 030faaab061e | bullet 4: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-04.log |
| S13.policies | pass | 030faaab061e | bullet 4: pass; bullet 12: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-04.log |
| S13.policy-rails | pass | 030faaab061e | bullet 4: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-04.log |
| S13.risk-extraction | pass | 030faaab061e | bullet 1: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-01.log |
| S13.risk-levels | pass | 030faaab061e | bullet 4: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-04.log |
| S13.secret-injection | pass | 030faaab061e | bullet 5: pass; bullet 13: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-05.log |
| S13.secret-sources | pass | 030faaab061e | bullet 5: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-05.log |
| S13.security-policy-prompt | pass | 030faaab061e | bullet 1: pass; bullet 11: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-01.log |
| S13.settings-security | pass | 030faaab061e | bullet 4: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-04.log |
| S13.toolshield | pass | 030faaab061e | bullet 4: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S13/transcripts/S13-security-confirmation-04.log |
| S17.schema-opt-out | pass | 030faaab061e | bullet 4: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S17/transcripts/S17-custom-and-client-tools-04.log |
| S19.acp-providers-catalog | pass | 030faaab061e | bullet 4: pass; bullet 5: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-04.log |
| S19.acp-settings | pass | 030faaab061e | bullet 2: pass; bullet 4: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-02.log |
| S19.apply-diff | pass | 030faaab061e | bullet 2: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-02.log |
| S19.condenser-settings | pass | 030faaab061e | bullet 1: pass; bullet 17: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-01.log |
| S19.conversation-budget | pass | 030faaab061e | bullet 12: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-12.log |
| S19.conversation-settings | pass | 030faaab061e | bullet 2: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-02.log |
| S19.credential-binding | pass | 030faaab061e | bullet 16: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-16.log |
| S19.mcp-config-secrets | pass | 030faaab061e | bullet 1: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-01.log |
| S19.persisted-baselines | pass | 030faaab061e | bullet 6: pass; bullet 7: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-06.log |
| S19.profile-llm-routes | pass | 030faaab061e | bullet 11: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-11.log |
| S19.profile-migrations | pass | 030faaab061e | bullet 8: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-08.log |
| S19.profile-model | pass | 030faaab061e | bullet 8: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-08.log |
| S19.profile-refs | pass | 030faaab061e | bullet 8: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-08.log |
| S19.profile-resolve | pass | 030faaab061e | bullet 8: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-08.log |
| S19.profile-sandbox | pass | 030faaab061e | bullet 13: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-13.log |
| S19.profile-sandbox-grouping | pass | 030faaab061e | bullet 14: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-14.log |
| S19.profile-sandbox-permission-level | pass | 030faaab061e | bullet 15: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-15.log |
| S19.profile-seed | pass | 030faaab061e | bullet 8: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-08.log |
| S19.profile-store | pass | 030faaab061e | bullet 8: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-08.log |
| S19.profile-store-case-names | pass | 030faaab061e | bullet 9: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-09.log |
| S19.pypi-baseline-gate | pass | 030faaab061e | bullet 7: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-07.log |
| S19.retired-switches | pass | 030faaab061e | bullet 1: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-01.log |
| S19.schema-export | pass | 030faaab061e | bullet 2: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-02.log |
| S19.schema-migrations | pass | 030faaab061e | bullet 2: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-02.log |
| S19.settings-create-agent | pass | 030faaab061e | bullet 1: pass; bullet 17: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-01.log |
| S19.settings-roundtrip | pass | 030faaab061e | bullet 1: pass; bullet 17: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-01.log |
| S19.settings-tools | pass | 030faaab061e | bullet 1: pass; bullet 17: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-01.log |
| S19.subscription-llm-settings | pass | 030faaab061e | bullet 2: pass; bullet 3: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-02.log |
| S19.tool-concurrency-persona | pass | 030faaab061e | bullet 1: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-01.log |
| S19.validate-dispatch | pass | 030faaab061e | bullet 2: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-02.log |
| S19.verification-settings | pass | 030faaab061e | bullet 1: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S19/transcripts/S19-settings-01.log |
| S20.automation-context | pass | 030faaab061e | bullet 8: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-08.log |
| S20.automation-headers | pass | 030faaab061e | bullet 8: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-08.log |
| S20.automation-kwargs | pass | 030faaab061e | bullet 8: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-08.log |
| S20.conversation-args | pass | 030faaab061e | bullet 1: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-01.log |
| S20.delegate-trace | pass | 030faaab061e | bullet 6: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-06.log |
| S20.enable-gate | pass | 030faaab061e | bullet 1: pass; bullet 3: pass; bullet 7: pass; bullet 8: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-01.log |
| S20.env-conversation-defaults | pass | 030faaab061e | bullet 2: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-02.log |
| S20.external-entry | pass | 030faaab061e | bullet 2: pass; bullet 7: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-02.log |
| S20.gateway-attribution | pass | 030faaab061e | bullet 11: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-11.log |
| S20.get-env | pass | 030faaab061e | bullet 8: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-08.log |
| S20.laminar-init | pass | 030faaab061e | bullet 3: pass; bullet 17: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-03.log |
| S20.lazy-import | pass | 030faaab061e | bullet 7: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-07.log |
| S20.llm-retry-log | pass | 030faaab061e | bullet 10: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-10.log |
| S20.llm-span | pass | 030faaab061e | bullet 4: pass; bullet 12: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-04.log |
| S20.llm-span-content | pass | 030faaab061e | bullet 5: pass; bullet 12: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-05.log |
| S20.logger-config | pass | 030faaab061e | bullet 9: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-09.log |
| S20.logger-quiet-thirdparty | pass | 030faaab061e | bullet 9: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-09.log |
| S20.otel-backend | pass | 030faaab061e | bullet 1: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-01.log |
| S20.parallel-span-context | pass | 030faaab061e | bullet 1: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-01.log |
| S20.rolling-log-view | pass | 030faaab061e | bullet 9: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-09.log |
| S20.root-span | pass | 030faaab061e | bullet 1: pass; bullet 12: pass; bullet 17: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-01.log |
| S20.step-and-tool-spans | pass | 030faaab061e | bullet 1: pass; bullet 12: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-01.log |
| S20.trajectory-capture | pass | 030faaab061e | bullet 13: pass; bullet 16: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-13.log |
| S20.trajectory-journal-lost | pass | 030faaab061e | bullet 15: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-15.log |
| S20.trajectory-model-calls | pass | 030faaab061e | bullet 16: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-16.log |
| S20.trajectory-resume | pass | 030faaab061e | bullet 13: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-13.log |
| S20.utility-operation-metadata | pass | 030faaab061e | bullet 4: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S20/transcripts/S20-observability-04.log |
| S21.ask-agent | pass | 030faaab061e | bullet 2: pass; bullet 19: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-02.log |
| S21.auth-selection | pass | 030faaab061e | bullet 13: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-13.log |
| S21.cancel-pause | pass | 030faaab061e | bullet 11: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-11.log |
| S21.cleanup | pass | 030faaab061e | bullet 1: pass; bullet 12: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-01.log |
| S21.close-mid-prompt | pass | 030faaab061e | bullet 13: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/V-S21/transcripts/S21-acp-agent-13.log |
| S21.construct | pass | 030faaab061e | bullet 1: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-01.log |
| S21.effort | pass | 030faaab061e | bullet 15: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-15.log |
| S21.effort-switch | pass | 030faaab061e | bullet 15: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-15.log |
| S21.file-secrets | pass | 030faaab061e | bullet 13: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-13.log |
| S21.handshake-live | pass | 030faaab061e | bullet 19: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/V-S21/transcripts/S21-acp-agent-19.log |
| S21.init-state | pass | 030faaab061e | bullet 1: pass; bullet 6: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-01.log |
| S21.masking | pass | 030faaab061e | bullet 1: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-01.log |
| S21.mcp-forwarding | pass | 030faaab061e | bullet 1: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-01.log |
| S21.model-discovery | pass | 030faaab061e | bullet 14: pass; bullet 15: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-14.log |
| S21.model-selection | pass | 030faaab061e | bullet 1: pass; bullet 5: pass; bullet 13: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-01.log |
| S21.model-switch | pass | 030faaab061e | bullet 1: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-01.log |
| S21.permissions-auto-approve | pass | 030faaab061e | bullet 1: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-01.log |
| S21.provider-registry | pass | 030faaab061e | bullet 17: pass; bullet 18: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-17.log |
| S21.secrets-env | pass | 030faaab061e | bullet 1: pass; bullet 13: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-01.log |
| S21.session-resume | pass | 030faaab061e | bullet 5: pass; bullet 10: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-05.log |
| S21.settings | pass | 030faaab061e | bullet 14: pass; bullet 15: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-14.log |
| S21.step | pass | 030faaab061e | bullet 1: pass; bullet 19: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-01.log |
| S21.timeouts-retry | pass | 030faaab061e | bullet 6: pass; bullet 8: pass; bullet 9: pass; bullet 10: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-06.log |
| S21.tool-call-events | pass | 030faaab061e | bullet 1: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-01.log |
| S21.tracing | pass | 030faaab061e | bullet 16: pass | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-16.log |
| S21.usage-cost | pass | 030faaab061e | bullet 1: pass; bullet 3: pass; bullet 4: pass; bullet 19: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/sdk/F-S21/transcripts/S21-acp-agent-01.log |