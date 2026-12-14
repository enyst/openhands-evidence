# Verification ledger — run indep-fix

Revision `bf8ef7231f990eabcae0d579c52cf1535ca1f148`, local mode, Agent Server 1.69.0, base http://127.0.0.1:18810.

Checks: 2 — pass 2, fail 0, blocked 0, not-run 0, xfail 0, xpass 0. Families: 1.

## Families

| Family | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| F17 | 2 | 0 | 0 | 0 | 0 | 0 |

## Checks

| Feature/check | Entry point | Expected → actual | Result | Note | Evidence |
|---|---|---|---|---|---|
| F17.library-catalog | Agents > Add agent > MCP library: Superhuman Mail | fallback Bot glyph on orange badge, no hidden img → svg lucide-bot white on rgb(255,92,40), no img; desktop+phone; install modal badge same | pass |  | `evidence/F17.library-catalog/superhuman-after.png` |
| F17.library-catalog | MCP library: GitHub/Slack/Stripe + installed Time | no regression → GitHub tinted mask mark, Slack bundled svg, Stripe img block naturalWidth 150, installed Time puzzle fallback | pass |  | `evidence/F17.library-catalog/github-after.png` |
