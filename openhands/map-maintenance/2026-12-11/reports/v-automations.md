# Verification ledger — run 2026-12-11T0908-b16362

Revision `b3627e008a2bacd347d402a8916919ecb77e3dcc`, local mode, Agent Server 1.68.0, base http://127.0.0.1:18810.

Checks: 27 — pass 21, fail 6, blocked 0, not-run 0, xfail 0, xpass 0. Families: 3.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F21 | 12 | 6 | 0 | 0 | 0 | 0 |
| F22 | 5 | 0 | 0 | 0 | 0 | 0 |
| F28 | 4 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F21.events-edit | Automate > Events > card Edit (desktop) | Dialog 'Edit event source' prefilled; URL term reads 'Webhook URL' → Dialog prefilled as written, focus on Webhook name; URL term reads raw 'Webhook URL: {{url}}' (known failure #TBD-edit-url-label reproduced) | fail |  | `evidence/F21.events-edit/edit-open.png` |
| F21.events-edit | Edit dialog at phone 390 | dialog insideViewport, label 'Webhook URL' → dialog fits (bbox of role=dialog is the full-screen 390x844 wrapper, insideViewport true, no overflow); label still 'Webhook URL: {{url}}' | fail |  | `evidence/F21.events-edit/edit-phone.png` |
| F21.events-edit | Task B1: Edit dialog URL label (desktop + phone) | term 'Webhook URL' → term 'Webhook URL: {{url}}' - modal calls t(AUTOMATION_SETUP$CUSTOM_WEBHOOK_URL) with no {url} param (introduced by #20455, 16f62ad) | fail |  | `evidence/F21.events-edit/edit-open.png` `evidence/F21.events-edit/edit-phone.png` |
| F21.events-phone | Events at phone 390/320 (recipe) | aria-current page; no overflow with form/list; strip labels scrollWidth==clientWidth → aria-current page; main 380/380 no page overflow with form open and closed; labels Dashboard 72/69 at 390, Dashboard 72/46 Templates 68/46 at 320 (#19362 still reproduces) | fail |  | `evidence/F21.events-phone/form.png` `evidence/F21.events-phone/list.png` |
| F21.events-phone | Events: 255-char no-space source name (desktop 1440) | name wraps inside its card → name div (font-semibold) scrollWidth 4120 vs clientWidth 742; main scrollWidth 4137 vs clientWidth 790 (main scrolls sideways); document 1440/1440 (page not overflowing) | fail |  | `evidence/F21.events-phone/long-name-desktop.png` |
| F21.events-phone | Events: 255-char no-space source name (phone 390) | name wraps inside its card → name div 4120/314; main 4153/380; document 390/390; text runs past card border | fail |  | `evidence/F21.events-phone/long-name-phone.png` |
| F21.events-delete | Events card Delete > confirm dialog (desktop) | dialog 'Delete event source', Close, text 'Delete QA Events delete me? Automations ...', Cancel focused → as expected; activeElement Cancel | pass |  | `evidence/F21.events-delete/confirm.png` |
| F21.events-delete | Delete dialog Cancel/Escape/Close/backdrop | dialog closes, no webhooks/ request, focus back on card Delete → dialog 0 each time, 0 webhooks/ requests, focus on QA Events delete me card's Delete; cards 3 not 2 (recipe count wrong: QA own secret from Register still listed) | pass |  |  |
| F21.events-delete | Delete dialog > Delete | DELETE 204, card goes, gone after reload → DELETE /webhooks/<uuid> 204 + GET refetch; count text 0 after reload | pass |  | `evidence/F21.events-delete/deleted-after-reload.png` |
| F21.events-delete | Delete in-use source at phone 390 | dialog insideViewport; automation keeps trigger → insideViewport true, no page overflow; trigger source qa-events-hook kept; trigger section 'Qa-Events-Hook · qa.never'; empty state only after also deleting QA own secret | pass |  | `evidence/F21.events-delete/confirm-phone.png` |
| F21.events-delete | Delete/Edit with automation service stopped | 'Could not delete the event source. Try again.' dialog stays; Save shows 'Could not save the event source. Check the fields and try again.' → both messages shown, dialog stays; after restart Delete removed it, total 0 | pass |  | `evidence/F21.events-delete/delete-error.png` `evidence/F21.events-delete/save-error.png` |
| F21.events-edit | Edit > Cancel/Escape/backdrop/unchanged Save | close with no webhooks request → dialog count 0, card unchanged, network filter 0 requests for all four | pass |  |  |
| F21.events-edit | Edit > validation | spaces-only patternMismatch, empty valueMissing, maxlength 255, no request → [true,'Please match the requested format.',true]; valueMissing 'Please fill out this field.'; 300 chars -> 255; 0 requests | pass |  |  |
| F21.events-edit | Edit > invalid JMESPath ((( | 422, service message in dialog alert, dialog stays → PATCH 422, alert 'Value error, Invalid JMESPath expression: ...', dialog open | pass |  | `evidence/F21.events-edit/invalid-expr-422.png` |
| F21.events-edit | Edit > Save 4 fields, reload, trimmed partial | one PATCH 200 with 4 fields + refetch; card renamed/Inactive; persists; trimmed only-changed body → PATCH 200 {name,event_key_expr,signature_header,enabled:false} (harness redacts 2 values) + GET; card 'QA Events hook renamed / qa-events-hook · Inactive'; reload kept; second PATCH body {"name":"QA Events hook","enabled":true} | pass |  | `evidence/F21.events-edit/saved-after-reload.png` |
| F21.events-edit | Edit > source deleted elsewhere | dialog closes, PATCH 404, list refreshes, status 'This event source is no longer available.' → as expected; 2 cards left | pass |  |  |
| F21.events-edit | Edit save spaced long name, phone 390 | saved name with spaces wraps in its card → name div 314/314, 72px tall (3 lines) | pass |  | `evidence/F21.events-edit/spaced-name-phone.png` |
| F21.events-error | Events with automation service stopped > Retry | alert 'Could not load event sources.', no Add toggle; Retry lists sources → as expected (sources re-arranged first: after the Delete recipe none of 'the two sources from above' remain) | pass |  | `evidence/F21.events-error/error.png` |
| F22.setup-agent-profile | Templates > Custom automation > Continue > Action kinds | selector only for Upload tarball; Default + default; Escape closes listbox only → count 0 Prompt/Plugin, 1 Upload tarball; value Default; options Default[selected], default; Escape leaves dialog open | pass |  |  |
| F22.setup-agent-profile | Upload tarball agent profile, Projects off vs on (desktop) | Projects off lists project-coordinator; on hides it → off: Default, default, project-coordinator; on: Default, default | pass |  | `evidence/F22.setup-agent-profile/projects-off-lists-coordinator.png` `evidence/F22.setup-agent-profile/projects-on-hides-coordinator.png` |
| F22.setup-agent-profile | Upload tarball agent profile, Projects on (phone 390) | project-coordinator hidden → Default, default only (first click on the combobox after 'browser choose' at 390 px did not open the listbox; a second click did) | pass |  | `evidence/F22.setup-agent-profile/projects-on-hides-coordinator-phone-2.png` |
| F22.setup-agent-profile | Agent profile choice hides LLM profile, cleared on Prompt | default -> model 0; Default -> 1; Prompt clears; back to Upload tarball reads Default → 0;1;selector 0 model 1;Default | pass |  |  |
| F22.templates-page | Sidebar > Automate > Templates | h1 Templates, 29 cards, More templates 22, Suggested 7, filter chips → Templates; 29; beta section 22, heading 'More templates\n22'; Suggested 7; 12 chips as listed | pass |  | `evidence/F22.templates-page/grid.png` |
| F28.custom-agent-profile | Setup page Custom kind agent pill, Projects on | project-coordinator left out → None, QA_F28_Profile deepseek-pro, default deepseek-flash | pass |  | `evidence/F28.custom-agent-profile/projects-on-hides-coordinator.png` |
| F28.preset-agent-profile | Setup page Prompt kind agent pill, Projects off | None, QA_F28_Profile deepseek-pro, default …, project-coordinator deepseek-flash → exactly those 4 (default deepseek-flash) | pass |  | `evidence/F28.preset-agent-profile/projects-off-lists-coordinator.png` |
| F28.preset-agent-profile | Setup page Prompt kind agent pill, Projects on (desktop + phone) | project-coordinator left out; popover insideViewport at 390 → None, QA_F28_Profile, default only; phone insideViewport true, no page overflow | pass |  | `evidence/F28.preset-agent-profile/projects-on-hides-coordinator.png` `evidence/F28.preset-agent-profile/projects-on-phone.png` |
| F28.preset-agent-profile | Draft with project-coordinator chosen, Projects on | pill still project-coordinato…, listed until another picked → pill 'project-coordinato…', listed; after picking QA_F28_Profile it is gone | pass |  | `evidence/F28.preset-agent-profile/projects-on-chosen-still-shows.png` |
