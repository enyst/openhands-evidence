# Verification ledger — run pair-default

Revision `1764dbd018ac2b681f6f2b57c2858b89916a7e6f`, local mode, Agent Server 1.69.0, base http://127.0.0.1:18810.

Checks: 3 — pass 3, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F25 | 3 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F25.add-device | backend-selector on default (non --mars-web) run, desktop+phone | add-device-menu-item absent → count 0 at desktop and phone (drawer selector); only add-backend-menu-item and manage-backends-menu-item | pass |  | `evidence/F25.phone/default-menu-phone.png` |
| F25.phone | Phone drawer backend-selector > Add Backend > Agent Server | modal inside viewport, no overflow, focus back on drawer selector → footer Add Backend/Manage Backends unchanged; bbox insideViewport true, pageHorizontalOverflow false; after add-backend-close drawer count 1, focus on drawer selector true | pass |  | `evidence/F25.phone/add-modal.png` `evidence/F25.phone/default-menu-phone.png` |
| F25.selector-dropdown | Sidebar backend-selector (default non-bridge run, desktop) | Local option, separator, Add Backend, Manage Backends; no Add another device → snapshot: option 'Connected Local', separator, button 'Add Backend', button 'Manage Backends'; count testid=add-device-menu-item = 0 | pass |  | `evidence/F25.selector-dropdown/default-open.png` |
