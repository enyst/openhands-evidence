# Decision cards graduation: live evidence

AI-generated on Engel Nyst's behalf (Claude, 2026-12-14).

- Canvas: OpenHands/OpenHands#20702 at 65b30f5 (screens 1-5); Canvas `main` at 8a94685 (screen 0, before).
- Agent Server: OpenHands/software-agent-sdk#7553 at 904bd15, launched with `control-openhands launch --new --sdk-path <sdk checkout>`.
- Model: DeepSeek flash (`control-openhands llm preset deepseek`). Paper theme.

| File | What it shows |
| --- | --- |
| 0-before-main-canvas.png | Canvas `main` against the graduated server: the card is read-only, "Decision cards are off". |
| 1-experimental.png | Settings > Experimental lists no Decision cards switch. |
| 2-choose-tools.png | Agents > default > Agent behavior > Choose tools: `ask_user` switched on, with its catalog description. |
| 3-asked.png | With #20702, the agent's question is an answerable card (options, text box, Send answer). |
| 4-answered.png | After tapping notes-b.md: the card reads Answered and the agent created notes-b.md. |
| 5-answered-in-chat.png | A second question answered by a chat reply: the card reads "Answered in chat" and the agent went on. |
