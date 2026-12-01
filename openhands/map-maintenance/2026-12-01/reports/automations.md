# Verification ledger — run 2026-12-01T0901-99ec5b

Revision `9aa6c2c3643b27ba617797cef9a51527dcef4330`, local mode, Agent Server 1.65.0, base http://127.0.0.1:18820.

Checks: 17 — pass 12, fail 3, blocked 1, not-run 0, xfail 1, xpass 0. Families: 6.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F03 | 0 | 1 | 0 | 0 | 0 | 0 |
| F21 | 5 | 0 | 1 | 0 | 0 | 0 |
| F22 | 1 | 1 | 0 | 0 | 1 | 0 |
| F23 | 1 | 1 | 0 | 0 | 0 | 0 |
| F28 | 1 | 0 | 0 | 0 | 0 | 0 |
| F31 | 4 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F03.recommended-automations-rail | Home rail card github-pr-reviewer (desktop) | card lands on /automations/new/github-pr-reviewer setup → responder choice dialog first; Continue with local setup saves OPENHANDS_URL, no GitHub MCP dialog (filter works), then Before you start with Continue disabled | fail | Same defect as F22.setup-prerequisites; responder-choice step for scheduled GitHub workers is also new since #20182 | `evidence/F03.recommended-automations-rail/pr-reviewer-before-you-start.png` |
| F22.setup-prerequisites | /automations/new/github-pr-reviewer deep link; Templates card github-issue-triage > Continue with local setup (desktop) | GitHub worker templates (token from secret) open the setup form with Continue enabled → Before you start lists GitHub, Continue disabled; bug run xfail x3; with arranged qa-github MCP entry the form opens | fail | Regression from #20182 (extensions 0.44.0 -> 0.45.0 adds requires.integrations.github to 5 worker templates; launcher filter added but prerequisites gate not). Not filed. | `evidence/F22.setup-prerequisites/pr-reviewer-deeplink-blocked.png` |
| F23.script-section | Automation detail, UTF-8 USTAR member café.py (desktop) | café.py keeps its name, Entrypoint badge, sorts first → automation-script-entrypoint 'python3 café.py' correct; file heading 'cafÃ©.py' without badge, also after reload; ASCII main.py normal | fail | Known failure, #17704 still open (#20169 closed as its duplicate); note refreshed to 2026-12-01 | `evidence/F23.script-section/utf8-member.png` |
| F21.group-by-owner | Automate > Group by owner (Cloud team workspace) | one section per owner, '<name> (you)', service accounts → not reachable on a local backend | blocked | Prerequisite: OpenHands Cloud team workspace with automations owned by several members and a service account; attempted on local run (option absent by design). |  |
| F22.setup-prerequisites | known bug: github-worker | true → false | xfail | known bug reproduced at its marked assertion | `evidence/known-bugs/F22.setup-prerequisites-github-worker-1796116441184-1.json` |
| F21.change-factory | Automate card kebab and list-row kebab > Change factory (desktop, phone) | dialog, Save disabled until change, toasts, factory_id updated, card leaves hidden list → menu lists Change factory; dialog options No factory/Two/One; 'QA_F21 FacC is now in QA Factory Two.' then 'is no longer in a factory.'; factory_id set/null; Cancel closes; phone dialog inside viewport | pass |  | `evidence/F21.change-factory/dialog-picked-2.png` |
| F21.factory-automations-hidden | Automate > Filters > Show automations in factories (desktop) | factory automations hidden (in_factory=false), switch in Filters off by default, badge, Reset all, all-in-factories message, absent when Factories off → only FacC listed, tile 1, query in_factory=false; switch on lists 3 / Filters 1 / tile 3; Reset all off; reload off; all-in-factories text shown; Factories off: 5 rows, no in_factory, no switch | pass |  | `evidence/F21.factory-automations-hidden/switch-on-2.png` |
| F21.factory-automations-hidden | Automate > Filters (phone 390x844) | switch inside popover, no horizontal overflow → switch scrolls into view inside open popover, no overflow; toggling filters rows | pass |  | `evidence/F21.factory-automations-hidden/phone-filters-3.png` |
| F21.factory-pill | Automate grid/list (desktop, phone) and factory page | pill with factory name on cards/rows; none on factory's own page → rows read 'QA Factory One'/'QA Factory Two'; grid card pill text QA Factory One (plus aria-hidden copy); factory page pill count 0 | pass |  | `evidence/F21.factory-pill/list-rows-2.png` |
| F21.group-by-owner | Automate > Group by (local backend, desktop) | no owner option locally; stored owner falls back to status → menu: Group by status, Group by tag only; localStorage owner -> trigger 'Group by status', status sections | pass |  | `evidence/F21.group-by-owner/local-owner-fallback-2.png` |
| F22.template-launch-setup | Templates card github-issue-triage (desktop) | card launch reaches /automations/new/<id> without GitHub install dialog → responder choice -> Continue local -> /automations/new/github-issue-triage, no GitHub MCP install dialog | pass | Map updated: GitHub worker cards now ask the responder choice first on local | `evidence/F22.setup-prerequisites/issue-triage-blocked.png` |
| F23.factory-field | Automation detail > Settings > Factory / Change factory (desktop, phone) | No factory or link, Change factory updates, ?factory= added, Back to factory; absent when Factories off → No factory -> QA Factory Two link /factories/<f2>, toast, URL ?factory=, Back href factory, Factories aria-current page; phone no overflow; off: field absent | pass |  | `evidence/F23.factory-field/in-factory-2.png` |
| F28.factory-picker | Add Automation > Create (Automate and factory page), desktop+phone | Factory select, default by origin, factory_id sent, toast, draft restore, absent in edit mode/off → default No factory from Automate, <f2> from factory (Back /factories/<f2>); create sent factory_id, 'Automation created in QA Factory One.', ?factory=; draft POST factory_id, reload+Resume restore; edit mode count 0; off count 0; phone fits | pass |  | `evidence/F28.factory-picker/created-in-factory-2.png` |
| F31.add-automations | Factory page > actions > Add automations (desktop) | lists only unassigned automations, filter, select all on filtered, add N, none state → 3 listed; zzz -> no-match; beta+Select all -> 1; Add selected (2) -> 'Added 2 to QA Factory One.', count 2; other factory lists only Gamma; Cancel adds nothing; 'No other automations to add.' | pass |  | `evidence/F31.add-automations/added.png` |
| F31.add-automations | Factory page > Add automations (phone) | dialog fits → insideViewport true, no overflow; Escape closes | pass |  | `evidence/F31.add-automations/phone.png` |
| F31.create | Factories > New factory | factory created, page opened → 4 factories created through the dialog, each opened /factories/<id> | pass |  |  |
| F31.turn-on | Settings > Experimental > Factories | switch saves, sidebar Factories after reload → enabled true/false via switch each time; sidebar link shown | pass |  |  |
