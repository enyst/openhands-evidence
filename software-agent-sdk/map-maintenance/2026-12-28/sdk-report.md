## Conflicting attempts

- S12.end-to-end-refinement: fail at 2026-12-28T08:25:40+00:00, pass at 2026-12-28T08:27:22+00:00, pass at 2026-12-28T08:39:08+00:00
- S12.result-on-events: fail at 2026-12-28T08:25:40+00:00, pass at 2026-12-28T08:27:22+00:00, pass at 2026-12-28T08:39:08+00:00

## Checks

| Feature | Result | Revision | Note | Transcript |
|---|---|---|---|---|
| S03.router-cipher-resume | fail | 29b3f1b7f596 | bullet 11: fail (block 1 exited 1) | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-verify2/s03/transcripts/S03-llm-routing-profiles-11.log |
| S06.keeps-new-user-message | fail | 29b3f1b7f596 | bullet 12: fail (block 1 exited 1) | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-verify2/s06/transcripts/S06-context-condensers-12.log |
| S06.manual-condense | fail | 29b3f1b7f596 | bullet 16: pass; bullet 17: fail (block 1 exited 1); bullet 22: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-17.log |
| S06.soft-vs-hard | fail | 29b3f1b7f596 | bullet 10: pass; bullet 13: fail (block 1 exited 1); bullet 17: fail (block 1 exited 1); bullet 26: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-13.log |
| S06.summarizing-size | fail | 29b3f1b7f596 | bullet 5: pass; bullet 13: fail (block 1 exited 1); bullet 14: fail (block 1 exited 1); bullet 22: pass; bullet 23: pass; bullet 26: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-13.log |
| S06.summarizing-tokens | fail | 29b3f1b7f596 | bullet 7: pass; bullet 11: pass; bullet 12: fail (block 1 exited 1); bullet 26: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-12.log |
| S06.summary-llm-router | fail | 29b3f1b7f596 | bullet 6: fail (block 1 exited 1) | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-06.log |
| S12.refinement-per-request | fail | 29b3f1b7f596 | bullet 3: fail (block 1 exited 1) | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-verify2/s12/transcripts/S12-critic-03.log |
| S06.condense-pending-action | pass | 29b3f1b7f596 | bullet 18: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-18.log |
| S06.condenser-resume | pass | 29b3f1b7f596 | bullet 20: pass; bullet 23: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-20.log |
| S06.context-datetime | pass | 29b3f1b7f596 | bullet 1: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-01.log |
| S06.context-overflow-request | pass | 29b3f1b7f596 | bullet 19: pass; bullet 26: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-19.log |
| S06.context-secrets | pass | 29b3f1b7f596 | bullet 1: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-01.log |
| S06.context-skills | pass | 29b3f1b7f596 | bullet 1: pass; bullet 25: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-01.log |
| S06.context-suffixes | pass | 29b3f1b7f596 | bullet 1: pass; bullet 25: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-01.log |
| S06.hard-reset | pass | 29b3f1b7f596 | bullet 15: pass; bullet 26: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-15.log |
| S06.memory-load | pass | 29b3f1b7f596 | bullet 4: pass; bullet 24: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-04.log |
| S06.memory-write-path | pass | 29b3f1b7f596 | bullet 4: pass; bullet 24: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-04.log |
| S06.noop-condenser | pass | 29b3f1b7f596 | bullet 8: pass; bullet 21: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-08.log |
| S06.observation-dispositions | pass | 29b3f1b7f596 | bullet 9: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-09.log |
| S06.persona-soul | pass | 29b3f1b7f596 | bullet 2: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-02.log |
| S06.pipeline-condenser | pass | 29b3f1b7f596 | bullet 21: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-21.log |
| S06.project-prompt-edits | pass | 29b3f1b7f596 | bullet 3: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-03.log |
| S06.summarizing-reasons | pass | 29b3f1b7f596 | bullet 8: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-08.log |
| S06.summary-llm-streaming | pass | 29b3f1b7f596 | bullet 5: pass; bullet 23: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-05.log |
| S06.summary-only-reset | pass | 29b3f1b7f596 | bullet 11: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-11.log |
| S06.system-prompt-custom | pass | 29b3f1b7f596 | bullet 2: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-02.log |
| S06.system-prompt-model-specific | pass | 29b3f1b7f596 | bullet 2: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-02.log |
| S06.system-prompt-registry | pass | 29b3f1b7f596 | bullet 2: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-02.log |
| S06.view | pass | 29b3f1b7f596 | bullet 5: pass; bullet 8: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-05.log |
| S06.view-atomicity | pass | 29b3f1b7f596 | bullet 5: pass; bullet 22: pass; bullet 27: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-s06/s06/transcripts/S06-context-condensers-05.log |
| S12.api-evaluate | pass | 29b3f1b7f596 | bullet 4: pass; bullet 6: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-verify2/s12/transcripts/S12-critic-04.log |
| S12.api-followup-prompt | pass | 29b3f1b7f596 | bullet 1: pass; bullet 4: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-verify2/s12/transcripts/S12-critic-01.log |
| S12.api-key-handling | pass | 29b3f1b7f596 | bullet 1: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-verify2/s12/transcripts/S12-critic-01.log |
| S12.chat-template | pass | 29b3f1b7f596 | bullet 1: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-verify2/s12/transcripts/S12-critic-01.log |
| S12.critic-display | pass | 29b3f1b7f596 | bullet 1: pass; bullet 4: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-verify2/s12/transcripts/S12-critic-01.log |
| S12.critic-result | pass | 29b3f1b7f596 | bullet 1: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-verify2/s12/transcripts/S12-critic-01.log |
| S12.custom-refine-policy | pass | 29b3f1b7f596 | bullet 1: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-verify2/s12/transcripts/S12-critic-01.log |
| S12.end-to-end-refinement | pass | 29b3f1b7f596 | bullet 4: pass; bullet 5: pass; bullet 6: blocked (bullet is labeled blocked) | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-verify2/s12/transcripts/S12-critic-04.log |
| S12.eval-mode | pass | 29b3f1b7f596 | bullet 2: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-verify2/s12/transcripts/S12-critic-02.log |
| S12.refinement-config | pass | 29b3f1b7f596 | bullet 1: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-verify2/s12/transcripts/S12-critic-01.log |
| S12.refinement-decision | pass | 29b3f1b7f596 | bullet 2: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-verify2/s12/transcripts/S12-critic-02.log |
| S12.refinement-followup | pass | 29b3f1b7f596 | bullet 2: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-verify2/s12/transcripts/S12-critic-02.log |
| S12.result-on-events | pass | 29b3f1b7f596 | bullet 2: pass; bullet 5: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-verify2/s12/transcripts/S12-critic-02.log |
| S12.rule-critics | pass | 29b3f1b7f596 | bullet 1: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-verify2/s12/transcripts/S12-critic-01.log |
| S12.settings-critic | pass | 29b3f1b7f596 | bullet 1: pass; bullet 4: pass | /tmp/claude-0/-home-user/f211ac09-3dc6-57b9-ae28-9717b13d73c9/scratchpad/sdk-verify2/s12/transcripts/S12-critic-01.log |
