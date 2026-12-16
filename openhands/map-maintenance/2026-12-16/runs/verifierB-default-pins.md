# Verification ledger — run 2026-12-16T0921-53b61d

Revision `899db5ffb2125a7e663ed731e271c4c8aacfeb81`, local mode, Agent Server 1.71.1, base http://127.0.0.1:18800.

Checks: 5 — pass 5, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 3.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F31 | 3 | 0 | 0 | 0 | 0 | 0 |
| F32 | 1 | 0 | 0 | 0 | 0 | 0 |
| F33 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F31.change-factory | Automation detail kebab > Change factory | bare role name matches twice (Settings card + menu); role=listitem-scoped selector opens dialog; options No factory/QA Factory Renamed; move out works → bare count 1 before menu, 2 with menu open; listitem-scoped count 1, dialog visible; options matched, value=<factory id>; toast, url no ?factory=, factory_id null, automation_count 0 | pass |  | `evidence/F31.change-factory/after.png` |
| F31.description-missing | /factories/<id>/description on automation 1.41.1 pin | no description in API; no nav item; factory-no-description 'This factory has no description.'; navbar name+Automations; phone text under Automations strip → GET factories/<id> has no description key; nav-description 0, factory-description 0; text matched; navbar 'QA Factory One\nAutomations'; phone strip y=92..137, text y=221, no overflow | pass |  | `evidence/F31.description-missing/direct-url.png` |
| F31.scoped-dashboard | /factories/<id> and /automations + Filters | factory page: in=1,out=0; /automations: in=0,out=1; after Show automations in factories: both 1 → factory: 1/0; /automations: 0/1; after switch: 1/1; heading click closes popover | pass |  | `evidence/F31.scoped-dashboard/automations-show-all.png` |
| F32.sidebar | /projects/<id> page Back link vs sidebar Back, 1440/collapsed/768/767/phone | desktop expanded/collapsed and 768: page Back [0], sidebar Back visible (collapsed chevron aria-label Back); 767 and phone: [1], sidebar Back hidden, page Back insideViewport above title; tap -> Home after direct goto → 1440 expanded [0], sidebar back visible; collapsed [0], chevron A testid=sidebar-projects-back aria-label Back visible; 768 [0]/sidebar 1; 767 and 390 [1]/sidebar 0, Back y=92 insideViewport, h1 top 136; tap -> / | pass |  | `evidence/F32.sidebar/phone-page-back.png` |
| F33.gate | Settings > Experimental > Marketplace switch | body.4 is marketplace (fifth on Agent Server 1.71.1); on: /marketplace shows marketplace-screen; off: body.4.enabled false, /marketplace->/agents, /customize->/apps, navbar Customize/Plugins/Apps+synced, no /api/marketplaces → body.4 key=marketplace enabled true then false; marketplace-screen count 1; off redirects /agents and /apps; navbar text matched; network filter total 0 | pass |  | `evidence/F33.gate/off-apps.png` |
