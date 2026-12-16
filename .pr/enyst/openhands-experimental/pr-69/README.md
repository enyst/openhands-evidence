# enyst/openhands-experimental PR 69: same Home at / for readers and writers

AI-generated evidence (Claude, on Engel's behalf), 2026-12-16.

`reader-back-before-after.mp4`: a read agent (`control-openhands login --role read`) opens a project's coordinator conversation from a fresh page load and clicks the sidebar's **Back**.

- Before, main at `8c0655e` (with PR 52's reader redirect, before PR 66): Back leads to `/`, which redirects the reader to the latest conversation, the same coordinator. `location.pathname` stays `/conversations/<coordinator>`.
- After, PR 69 head `c4177d4`: Back leads to `/`, Home with the Read access note. `location.pathname` is `/`.

Each run: `control-openhands launch --new --sdk-path` enyst/openhands-agent-server main, deepseek preset, `projects` on, a project created with `POST /api/projects`, no Home pin. Recorded with `browser record`, captions added with ffmpeg.
