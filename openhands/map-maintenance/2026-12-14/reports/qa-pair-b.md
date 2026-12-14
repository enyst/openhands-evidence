# Verification ledger — run qa-pair-b

Revision `d90a147bba5ee52171b9f40fbc606a2136b0a339`, local mode, Agent Server 1.69.0, base http://127.0.0.1:18830.

Checks: 6 — pass 2, fail 4, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F25 | 2 | 4 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F25.add-device-docker-link | Docker -p 127.0.0.1:19612:8000 MARS_WEB=1 > backend selector > Add another device | A link another device can open → Link http://172.17.0.2:19612/canvas/pair#<44-char fragment> (container bridge IP 172.17.0.2 from docker inspect + host's published port 19612). Fresh-profile browser goto: net::ERR_CONNECTION_REFUSED; curl to 172.17.0.2:19612 also refused. Same secret at http://172.17.0.2:8000/canvas/pair redeemed: landed on /canvas/ Choose your agent (key accepted); second redemption shows 'That link was already used or has expired...'. createPairingLink 200. | fail | Defect A reproduced | `evidence/F25.add-device-docker-link/dialog-after-redeem.png` `evidence/F25.add-device-docker-link/link-conn-refused.png` `evidence/F25.add-device-docker-link/redeemed-at-container-8000.png` `evidence/F25.add-device-docker-link/second-redeem-refused.png` |
| F25.add-device-docker-link-allif | Docker -p 19613:8000 (all interfaces) MARS_WEB=1 > Add another device | A link another device can open (host LAN address) → Link http://172.17.0.2:19613/canvas/pair#<fragment> - still container IP + published port; fresh-profile goto ERR_CONNECTION_REFUSED. Same secret rewritten to host address 192.0.2.2:19613 redeemed (Choose your agent). No alternative link offered. | fail | All-interfaces publish no better | `evidence/F25.add-device-docker-link-allif/dialog-after-redeem.png` `evidence/F25.add-device-docker-link-allif/link-conn-refused.png` `evidence/F25.add-device-docker-link-allif/redeemed-at-host-lan-ip.png` |
| F25.add-device-separate-key | Backend selector > Add another device (launcher-env MARS_WEB_KEY=dummy, 127.0.0.1) | Claim: menu item present and dialog shows raw 'session key required' → Menu item present (add-device-menu-item visible). Dialog shows DEVICES$LOOPBACK_ONLY text ('Canvas only listens on this computer...'), not 'session key required'. POST /mars/rpc/createPairingLink 200. /mars/health {ok:true,authRequired:true}. Ingress process env MARS_WEB_KEY = stack key, not the dummy: dev-with-automation buildMarsWebEnv overrides MARS_WEB_KEY with sessionApiKey, so the separate-key state is not reachable via agent-canvas launcher. | fail | Claim not reproduced via launcher arrangement (MARS_WEB_KEY ignored by ingress) | `evidence/F25.add-device-separate-key/menu.png` `evidence/F25.add-device-separate-key/dialog-launcher.png` |
| F25.add-device-separate-key | Docker main image -e MARS_WEB=1 -e MARS_WEB_KEY=qa-separate-dummy-key -p 127.0.0.1:19614:8000 > backend selector > Add another device | No Add another device, or an explanation → add-device-menu-item count 1; dialog text: 'Add another device / Scan this code ... Canvas key. / session key required / Close'. POST /mars/rpc/createPairingLink 401. /mars/health {ok:true,authRequired:true} (no canPair). | fail | Defect B reproduced (Docker only; launcher overrides MARS_WEB_KEY) | `evidence/F25.add-device-separate-key/docker-dialog-session-key-required.png` |
| F25.add-device-separate-key-fix | Docker fix image (oh-fix2 c30a7db) -e MARS_WEB=1 -e MARS_WEB_KEY=qa-separate-dummy-key -p 127.0.0.1:19615:8000 > backend selector | health canPair:false; add-device-menu-item count 0 → health {ok:true,authRequired:true,canPair:false}; add-device-menu-item count 0; add-backend-menu-item count 1 | pass |  | `evidence/F25.add-device-separate-key-fix/docker-fix-menu-no-add-device.png` |
| F25.add-device-separate-key-fix | Docker fix image, no MARS_WEB_KEY, -p 127.0.0.1:19616:8000 > Add another device | Add another device present; link created → health canPair:true; add-device-menu-item count 1; link created (host 172.17.0.2:19616 - Defect A still present in the fix image, out of the fix's scope) | pass |  | `evidence/F25.add-device-separate-key-fix/docker-fix-no-separate-key-link-hidden.png` |
