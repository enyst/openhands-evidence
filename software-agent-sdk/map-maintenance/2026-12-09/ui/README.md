# Agent Canvas UI check, 2026-12-09

Canvas (OpenHands main 634b042) launched with `control-openhands launch --new --sdk-path <software-agent-sdk at 9bab95e> --build always`.

- `canvas-F30.open-marketplace-switch.png`: Settings → Experimental lists the new **Marketplace** switch from Agent Server (#7308).
- `canvas-F30.toggle-marketplace-on-customize.png`: with Marketplace on (the switch saved; `GET /api/settings/experimental` reports `marketplace: true`), Customize still shows only Plugins and Apps. Canvas main does not read the flag yet (OpenHands/OpenHands#20198).
- `canvas-F32.sidebar-projects.png`: the Projects sidebar with two projects.
- `canvas-stack-log-projects-requests.txt`: requests Canvas sent. The sidebar loads one `GET /api/projects/{id}/conversations` per project. The single `GET /api/projects/summaries` at 12:55:47 is the verifier's own API call (`control-openhands api`), not Canvas's.
