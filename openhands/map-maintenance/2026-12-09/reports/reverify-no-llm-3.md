# Verification ledger — run 2026-12-09T0932-4d7483

Revision `8f161507917be83e90b553cf1d2cf7ec74843617`, local mode, Agent Server 1.67.0, base http://127.0.0.1:18840.

Checks: 3 — pass 3, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 2.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F10 | 2 | 0 | 0 | 0 | 0 | 0 |
| F13 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F10.create | /agents > Add agent profile > Add LLM Profile (inline modal) | modal Add LLM Profile, OpenAI/gpt-5.6-sol; deepseek flash autofills name; save creates QA_flash, switched on, active → as expected; card QA_flash=true, active_profile QA_flash; agent QA_inline saved with llm_profile_ref QA_flash | pass | reverify | `evidence/F10.create/rv-inline-created-selected.png` |
| F10.edit | agent form LLM card pencil (QA_inline using QA_flash) | rename follows in agent profiles → QA_inline llm_profile_ref became QA_flash_r | pass | reverify |  |
| F13.editor-no-llm | /agents > Add agent profile (no LLM profiles) | no-llm note + Add LLM Profile; Save toasts 'Select an LLM profile for this agent.'; nothing created → as expected; QA_NoLlm absent from API | pass | reverify | `evidence/F13.editor-no-llm/rv-form.png` |
