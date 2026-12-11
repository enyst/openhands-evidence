# Verification ledger — run 2026-12-11T0931-4fff6e

Revision `3fec016747fb6ee19a8e64e4458dd5add0da7df9`, local mode, Agent Server 1.68.0, base http://127.0.0.1:18800.

Checks: 6 — pass 6, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 2.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F13 | 5 | 0 | 0 | 0 | 0 | 0 |
| F14 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F13.available-llms | desktop: Edit QA_launch, All LLM profiles off after All on (pro default) | per source (#20525 setAllLlmProfilesAvailable): only the first LLM stays on and becomes launch LLM → unticking All: available-llm-deepseek-flash=true, deepseek-pro=false, no radios; Save -> llm_profile_ref deepseek-flash, available [deepseek-flash]; re-enable pro + its radio -> pro; pro off -> flash; restored pro; Home pill QL/deepseek-pro | pass |  | `evidence/F13.available-llms/untick-all.png` |
| F13.available-llms | phone 390/320: Edit QA_launch geometry eval, name-click toggles, default pick at 390 | names end before radios; no overflow; name click toggles its switch; radio pick saves and reopens → 390 {names:[230x4],radios:[242-258x2],sw:390}; 320 {160, 172-188, 320}; flash toggle restores, pro (default) name click moves default to flash, restored via its radio (Save disabled); flash radio at 390 -> Save enabled, reopen default-llm-deepseek-flash=true; restored pro | pass |  | `evidence/F13.available-llms/phone-default-radio.png` `evidence/F13.available-llms/phone-320-default-radio.png` `evidence/F13.available-llms/phone-default-reopened.png` |
| F13.instance-availability | local: / chat-input-home-agent-icon, + Switch agent profile, web-client/config, sidebar Agents | 1; submenu lists profiles; 0 requests; sidebar-agents-link 1 → 1; AVAILABLE PROFILES QA_launch default Manage agent profiles; total 0; 1 | pass |  |  |
| F13.llm-pill-precedence | desktop: conversation start -> sidebar-conversations-link (edited block) | home agent icon 1; popover SWITCH AGENT PROFILE, no add-llm-profile-to-conversation → block ran green (11 commands) | pass |  | `evidence/F13.llm-pill-precedence/new-chat-after-conversation.png` |
| F13.project-profiles | desktop: + > Switch agent profile and refused launch, Projects on/off | submenu omits reserved profiles when on; refused launch keeps draft, which fill '' clears → off: default, project-coordinator, project-worker; on: default only; pill PC; toast 'project-coordinator is kept for Projects...'; conversations 1 -> 1; draft cleared (empty after reload); badge 2, Set as active disabled with reason; restored default, Projects off, profiles deleted | pass |  | `evidence/F13.project-profiles/plus-switch-reserved-hidden.png` `evidence/F13.project-profiles/launch-refused.png` |
| F14.phone | phone 390: edited recipe (Add secret closes form, name-span bbox, delete by testid) | form x37 w306; name span ellipsis; scrollWidth 390; delete removes it → as expected: 222/479 ellipsis 390; agent-settings-secret-delete-<name> + dialog Delete -> secret gone | pass |  | `evidence/F14.phone/agent-card.png` `evidence/F14.phone/agent-card-long-name.png` |
