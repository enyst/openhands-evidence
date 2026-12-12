# Composer git chips link to gitlab.com for a self-hosted GitLab remote

AI-generated evidence (an agent helping Engel Nyst), from the daily verify-openhands
feature-map pass on OpenHands/OpenHands main@4efdeed (2026-12-12), Agent Server 1.68.0,
Chromium, Paper theme.

Setup: local backend, a workspace git repo with
`origin = https://gitlab.example.test/acme/widgets.git` (branch `main`), and the secrets
`GITLAB_HOST=gitlab.example.test` and a dummy `GITLAB_TOKEN`, added in Agents > Secrets.

| File | Revision | What it shows |
|---|---|---|
| `target-desktop-full.png` | main@4efdeed | Overview links to `https://gitlab.example.test/acme/widgets`; the composer chips `acme/widgets` and `main` are links (to `https://gitlab.com/acme/widgets` and `https://gitlab.com/acme/widgets/-/tree/main`, read with `browser snapshot 'testid=chat-git-control-bar'`), with Pull, Push and Pull Request |
| `target-desktop-chatbox.png` | main@4efdeed | the composer chips at 1440 px |
| `target-phone-chatbox.png` | main@4efdeed | the same chips at 390 px |
| `before-7ff6819-desktop-chatbox.png` | 7ff6819 (the commit before #19742) | same setup: the remote is not detected, the repo chip is inert and nothing links to gitlab.com |

Two independent agents reproduced the TARGET result on separate fresh stacks.
