# Home's + menu offers the previous conversation's Agent Tools & Metadata (2026-12-11)

OpenHands/OpenHands main@b3627e0, local Agent Canvas run driven with `control-openhands`, Paper theme, deepseek-flash. Reproduced on two fresh stacks at main@b3627e0 and on main@4d99a94 (BASE), desktop and 390 px.

After `conversation start --prompt 'Say hi. Do not run any tools.' --wait` and sidebar **New Chat**, Home's + menu lists **Show Agent Tools & Metadata**; it opens the previous conversation's system message (the stock OpenHands system prompt). `goto /` or a reload shows the normal four rows.

- `home-plus-after-conversation-desktop.png`, `home-plus-after-conversation-phone.png`: the stale row.
- `home-stale-dialog-desktop.png`: the dialog it opens on Home.
- `home-plus-fresh-desktop.png`: the same menu after a reload (no row).
- `base-4d99a94-home-plus-after-conversation-desktop.png`: same at BASE (BASE also showed Add secret / Add MCP / Add LLM Profile, removed by #20548).

AI-generated on behalf of Engel Nyst.
