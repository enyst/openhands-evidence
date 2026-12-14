# Verification ledger — run qa-pair-b-fix

Revision `c30a7dbc272862ca94f66409a6ee2ef0dfb47953`, local mode, Agent Server 1.69.0, base http://127.0.0.1:18800.

Checks: 2 — pass 1, fail 1, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F25 | 1 | 1 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F25.add-device-separate-key-fix | Fix run: launcher-env MARS_WEB_KEY=dummy, backend selector | health canPair:false, add-device-menu-item count 0 → health {ok:true,authRequired:true,canPair:true}; add-device-menu-item count 1. Ingress env MARS_WEB_KEY is the stack key (buildMarsWebEnv overrides the launcher env), so the separate-key state never exists in a launcher stack; ingress.mjs also mounts the bridge without sessionApiKey (canPair = Boolean(key)). | fail | Arrangement does not reach the defect state; fix not exercised here (needs Docker MARS_WEB_KEY) | `evidence/F25.add-device-separate-key-fix/menu-launcher-dummy-key.png` |
| F25.add-device-separate-key-fix | Fix run: no MARS_WEB_KEY, LAN origin > backend selector > Add another device | Add another device present; link created at OH_VERIFY_LAN_URL → health canPair:true; add-device-menu-item count 1; dialog shows QR + link http://lan.openhands.test:18800/pair#<43-char secret>, 'Works once. Expires in 5 minutes.', plain-HTTP warning (QR/link hidden in screenshot) | pass |  | `evidence/F25.add-device-separate-key-fix/dialog-no-separate-key-link-hidden.png` |
