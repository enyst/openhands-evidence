# OpenHands/OpenHands#20475: Projects through the typed ProjectsClient

AI-generated evidence (Claude, on Engel's behalf), 2026-12-09.

Source: branch `claude/project-thread-vux5bd` at OpenHands/OpenHands@cdfc515a00780018b0d16a8b3e60978dd9ae2b63, `@openhands/typescript-client` 1.67.0 from npm.

Run: `npm run dev:mock` (MSW mock API), Paper theme, Chromium 1440x900 at 2x, driven by [drive.cjs](drive.cjs): open `/projects`, open the demo project, resolve README, reopen it, preview `release-notes.md` and `MEMORY.md`.

| File | Shows |
| --- | --- |
| projects-list.png | `GET /api/projects` rendered |
| project-board.png | board after resolving README (`POST …/resolve`) |
| project-files-memory.png | README reopened (`POST …/reopen`), file and memory previews |

Requests the page made: GET /api/projects, /{id}, /{id}/conversations, /{id}/artifacts, /{id}/memory; POST …/conversations/{cid}/resolve and /reopen; GET /{id}/artifacts/release-notes.md; GET /{id}/memory/MEMORY.md.

Limits: mock API only; not run against a live Agent Server.
