# Verification ledger — run 2026-12-20T0900-794cbd

Revision `18857ac85f06c3901f345e810e735a4589dd272b`, local mode, Agent Server 1.73.1, base http://127.0.0.1:18810.

Checks: 5 — pass 1, fail 4, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F31 | 1 | 4 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F31.overview-metric-card | Factories > QA Two Card Factory > Overview (attempt 1) | factory with metric_cards [merged-prs, open-prs] shows both cards; reads POST lists both card_ids → grid li = [factory-card-merged-prs] only; reads body {"window":"7d","cards":[{"card_id":"merged-prs"}]} | fail | Known bug #20933: factoryCardsFor .slice(0,1) keeps only the first installed metric card; API metric_cards lists both and the reads endpoint answers open-prs (value 2) when asked directly | `evidence/F31.overview-metric-card/two-card-overview.png` |
| F31.overview-metric-card | Factories > QA Two Card Factory > Overview > Edit layout > Add cards (attempt 1) | Open PRs offered under From automations → From automations lists only the 7 sample cards; Add Open PRs count 0; Cancel sent no PUT | fail | Known bug #20933: second installed card is neither shown nor offered | `evidence/F31.overview-metric-card/two-card-edit-picker.png` |
| F31.overview-metric-card | Factories > QA Two Card Factory > Overview (attempt 2, fresh browser profile) | both installed cards (merged-prs, open-prs) shown; reads POST lists both → grid li = [factory-card-merged-prs] only (Merged PRs 1 PRs); reads body {"window":"7d","cards":[{"card_id":"merged-prs"}]} x2; open_prs=2 stored but no card | fail | Known bug #20933 reproduced again (factoryCardsFor .slice(0,1)) | `evidence/F31.overview-metric-card/two-card-overview-2.png` |
| F31.overview-metric-card | Factories > QA Two Card Factory > Overview > Edit layout > Add cards (attempt 2) | Open PRs offered under From automations → From automations = 7 sample cards only; Add Open PRs count 0 | fail | Known bug #20933 | `evidence/F31.overview-metric-card/two-card-edit-picker-2.png` |
| F31.overview-metric-card | Factories > QA Metric Factory > Overview (single-card recipe as written) | Merged PRs / — / No data yet; reads {"window":"7d","cards":[{"card_id":"merged-prs"}]}; after outcome live 1 PRs n = 1 · last 7 days; after reload value 1; Built-in lists 5 run cards → as expected: no-data then live update within ~2 s, value 1 after reload, Built-in Runs/Completed/Failed/Success rate/Runs per day | pass |  | `evidence/F31.overview-metric-card/no-data.png` `evidence/F31.overview-metric-card/live-1.png` |
