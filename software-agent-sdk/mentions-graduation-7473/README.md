# Conversation mentions graduation: live F38 run

AI-generated on Engel Nyst's behalf (Claude).

- Issue: OpenHands/software-agent-sdk#7473
- Source: branch `claude/project-thread-8yo1uj`, commit `d8b8ecc55`
- Date: 2026-12-11, DeepSeek flash through `control-agent-server llm preset deepseek`
- Command: `control-agent-server map run --file F38 --fresh --record` (verify-agent-server skill)

Result: 5/5 pass.

| ID | What it shows | File |
|---|---|---|
| F38.catalog | `GET /api/tools/catalog` lists both tools as `user_selectable`, not `in_default_set` | F38.catalog/catalog.json |
| F38.picked | no tools unless named; naming them gives both; no `conversation_mentions` switch | F38.picked/none.json, F38.picked/tools.json |
| F38.find | agent calls `find_conversations` and links the target `(conversation:<hex>)` | F38.find/observation.json, F38.find/answer.json |
| F38.read | agent with only `read_conversation` reads the mentioned conversation's note | F38.read/observation.json |
| F38.read-only | the read conversation gained no events and stayed idle | F38.read-only/status.json |

`F18.experimental-features` and `F18.experimental-switch` (six switches, no `conversation_mentions`) also passed on the same commit.
