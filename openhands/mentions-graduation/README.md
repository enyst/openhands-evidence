# Conversation mentions graduation in Canvas: live run

AI-generated on Engel Nyst's behalf (Claude).

- Canvas: branch `claude/project-thread-8yo1uj` (commit 64f0427cd), OpenHands/OpenHands
- Agent Server: software-agent-sdk main `512d977f2` (the merge of OpenHands/software-agent-sdk#7474), via `control-openhands launch --sdk-path`
- LLM: DeepSeek flash; Paper theme; 2026-12-14

1. Settings → Experimental: no Conversation mentions switch.
2. Agents → default → Agent behavior → Tools → Choose tools: `find_conversations` and `read_conversation` listed, off by default, switched on here and saved.
3. Composer: `#kitch` lists "Kitchen timer widget sketch" (the switch no longer exists).
4. The sent mention renders as a link; the agent called `read_conversation` and answered with the codeword MAGENTA-OTTER that only the other conversation holds. Clicking the link opened it in place.
