# Map maintenance 2026-12-14: delta pass main@720355c → main@cfae46f

AI-generated on behalf of Engel Nyst by the daily verify-openhands routine. Agent Server 1.69.0, automation 1.40.0, model deepseek-flash. Per-run ledgers (rendered by `control-openhands evidence report`) are in `reports/`.

| Run | Scope | checks | pass | fail | blocked | xfail |
|---|---|---|---|---|---|---|
| w20688a | #20688 repro, tier-3 smoke F01–F33, F26.lan-http-origin | 37 | 33 | 2 | 1 | 1 |
| pair-default / pair-bridge / pair-public | F25 selector, add-device, pair-redeem, DigitalOcean stand-in, F01 | 17 | 15 | 1 | 1 | 0 |
| f26-docker | F26.docker-image, MARS_WEB=1, /canvas pairing | 6 | 4 | 2 | 0 | 0 |
| indep-main / indep-fix | independent F06 re-run, logo bug before/after fix | 7 | 5 | 1 | 0 | 1 |
| vf-def / vf-bridge / vf-public | independent re-run of edited F25 rows | 10 | 10 | 0 | 0 | 0 |
| qa-pair-b / qa-pair-b-fix | independent repro of #20705/#20706, fix check | 8 | 3 | 5 | 0 | 0 |
| **Total** | | **85** | **70** | **11** | **2** | **2** |

Fails: F17 Superhuman Mail empty badge (#20703, ×2), F25 Docker pairing link (#20706, ×3), separate MARS_WEB_KEY (#20705, ×3), F25 DigitalOcean "sandbox prepared" sentence (map drift, fixed), launcher cannot reach the separate-key state (harness: the launcher overrides MARS_WEB_KEY), F06 recipe step that counted before hover (harness, fixed in the recipe). Blocked: F29 (needs an approved Codex/ACP login), `control-openhands login` on the LAN origin (harness gap).
