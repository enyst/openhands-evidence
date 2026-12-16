# Verification ledger — run 2026-12-16T0921-b250ec

Revision `899db5ffb2125a7e663ed731e271c4c8aacfeb81`, local mode, Agent Server 1.71.1, base http://127.0.0.1:18840.

Checks: 2 — pass 2, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F31 | 2 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F31.description | Factory nav > Description (automation main f01633e, factory-spec install with FACTORY.md) | preflight valid with description; spec 201; nav Name/Description/Automations with Automations aria-current; heading ids user-content-*, -1 dedupe; bold/code; toc hrefs; external _blank; TOC click scrolls top 0 desktop / 60 phone, no hash, one tab; phone strip Description/Automations; scrollWidth 390 → all as expected; automation enabled with cron 0 0 1 1 *; POST /factories with description -> 422 extra_forbidden; plain POST factory description null | pass |  | `evidence/F31.description/toc-scrolled.png` |
| F31.description-missing | /factories/<plain id>/description on automation main | description null; no nav item; no-description text → description null; nav-description 0; 'This factory has no description.'; navbar 'QA Plain\nAutomations' | pass |  | `evidence/F31.description-missing/null-description-main.png` |
