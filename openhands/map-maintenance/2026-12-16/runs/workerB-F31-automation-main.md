# Verification ledger — run 2026-12-16T0900-00e0a3

Revision `899db5ffb2125a7e663ed731e271c4c8aacfeb81`, local mode, Agent Server 1.71.1, base http://127.0.0.1:18840.

Checks: 2 — pass 2, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F31 | 2 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F31.description | factory page side menu > Description (automation main f01633e, factory installed from a local factory plugin with FACTORY.md via POST /api/automation/v1/factory-spec) | Description item before Automations; opens /factories/<id>/description; markdown renders; TOC #links scroll in place, URL unchanged, no new tab; repeated heading id -1; desktop+phone → navbar 'QA Described Factory / Description / Automations'; factory opens on Automations (aria-current); Description -> /description; h1/h2 with ids user-content-qa-factory-description, -setup, -usage-notes, -setup-1; bold+code rendered; clicking 'Second setup' scrolls user-content-setup-1 to top (0px desktop, 60px under phone header), pathname unchanged, hash empty, tabs stays 1; external link target _blank; phone strip 'Description / Automations', no horizontal overflow | pass | toc /tmp/claude-0/ohv/2026-12-16T0900-00e0a3/evidence/F31.description/toc-scrolled.png; phone /tmp/claude-0/ohv/2026-12-16T0900-00e0a3/evidence/F31.description/phone-description.png, /tmp/claude-0/ohv/2026-12-16T0900-00e0a3/evidence/F31.description/phone-toc.png; automation OpenHands/automation@main f01633e805cacdd4f4cff46cb5b54ef97c0417dc (#898) | `evidence/F31.description/description.png` |
| F31.description-missing | /factories/<id>/description for a factory made with New factory/API (automation main) | no Description item; factory-no-description → description null; count 0; 'This factory has no description.' | pass | automation main f01633e; POST /factories rejects description (422 extra_forbidden) | `evidence/F31.description-missing/main-manual.png` |
