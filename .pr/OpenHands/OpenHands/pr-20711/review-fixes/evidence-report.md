# Verification ledger — run 2026-12-14T1237-cd5563

Revision `65b30f5c4ecadb0fc8a1dd7e4f3d4bc2aba527e2`, local mode, Agent Server 1.69.0, base http://127.0.0.1:18800.

Checks: 7 — pass 7, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 4.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F06 | 3 | 0 | 0 | 0 | 0 | 0 |
| F17 | 1 | 0 | 0 | 0 | 0 | 0 |
| F30 | 2 | 0 | 0 | 0 | 0 | 0 |
| F33 | 1 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F06.decision-card | Agents > Edit default > Agent behavior > Tools; conversation | run 1 from Standard tools (profile.tools null): pick ask_user, card, answer, Answered after reload, phone fit, restore to null → all steps ok; profile.tools null again. Card had no Recommended label: the model's AskUserAction omitted recommended (model variance, UI correct) | pass | run1 c43a64a2; Recommended not exercised in this run | `evidence/F06.decision-card/asked-run1.png` `evidence/F06.decision-card/answered-run1.png` `evidence/F06.decision-card/answered-phone-run1.png` |
| F06.decision-card | same, second consecutive run | repeatable: starts from null again, same result → START null; Recommended beside alpha.txt; answer message, no bubble; Answered after reload; phone insideViewport, no overflow; restored to null | pass | run2 f96816cb | `evidence/F06.decision-card/asked-run2.png` `evidence/F06.decision-card/answered-run2.png` `evidence/F06.decision-card/answered-phone-run2.png` |
| F06.decision-card | same, starting with ask_user already picked | no click (checkbox read true), save disabled so Back; card works; profile left as it was → mode Choose tools, checked true, save disabled, Back; Recommended beside alpha.txt; Answered after reload; profile.tools identical before/after | pass | run3 852ef988 | `evidence/F06.decision-card/asked-run3.png` `evidence/F06.decision-card/answered-run3.png` `evidence/F06.decision-card/answered-phone-run3.png` |
| F17.marketplace-nav | sidebar Customize, /customize, Command menu, tablet selector, phone back | keyed eval of experimental-switch-marketplace true (already on, no click); all entry points reach /marketplace at desktop/tablet/phone → all 30 steps ok | pass |  | `evidence/F17.marketplace-nav/phone-back.png` |
| F30.open | /settings/experimental | five server switches with labels/descriptions, no ask_user switch, notice → Conversation reactions, Message edits, Factories, Projects, Marketplace; count experimental-switch-ask_user 0; notice shown | pass |  | `evidence/F30.open/desktop.png` |
| F30.toggle | /settings/experimental | keyed eval checked false -> click -> PATCH 200 /api/settings/experimental/conversation_reactions; after reload keyed eval true → false; PATCH 200; true after reload | pass |  | `evidence/F30.toggle/on-after-reload.png` |
| F33.gate | /settings/experimental -> /marketplace, /customize | keyed eval false->click->reload->true; /marketplace shows marketplace-screen; off: keyed eval false, /marketplace->/agents, /customize->/apps, no /api/marketplaces requests → as expected | pass |  | `evidence/F33.gate/on-marketplace.png` `evidence/F33.gate/off-apps.png` |
