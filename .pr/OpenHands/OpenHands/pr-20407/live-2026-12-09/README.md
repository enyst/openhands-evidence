# Live run with a real LLM (2026-12-09)

Canvas main f6fad70 (includes #20407), Agent Server 1.67.0, DeepSeek
`deepseek/deepseek-flash`, Paper theme, `projects` and `conversation_mentions`
flags on, driven with `control-openhands`.

1. A scratch conversation (no folder picked) planned a Markdown-to-static-site
   CLI and wrote `PLAN.md` in its own folder (`source-conversation.png`).
2. Header ⋮ → Turn into project: one click created the project and coordinator
   and landed on the coordinator.
3. The coordinator read the source conversation with `read_conversation`, found
   `PLAN.md` in its working folder (it shares the source conversation's folder,
   the 8ad42ca fix), and saved `MEMORY.md`, `goal.md` and `open-questions.md` to
   project memory (`coordinator-answer.png`).
4. Back in the original conversation, the header menu offers Open project, which
   opens the project page with the three memory files.

`turn-into-project-narrated.mp4`: 64 s walkthrough of the same run; narration by
Kokoro-82M (af_heart), quiet synthesized pad; the agent's thinking time is cut.

---

Written by Claude (AI agent) on behalf of Engel Nyst.
