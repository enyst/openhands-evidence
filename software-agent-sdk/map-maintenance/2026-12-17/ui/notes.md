# UI check, 2026-12-17

Agent Canvas (OpenHands main@600819f) launched with
`control-openhands launch --new --sdk-path <software-agent-sdk at c42917b> --build always`.
`control-openhands doctor`: ok; agent-server 1.72.0 (Canvas's default pin is 1.71.1), UI minimum 1.70.0.

Agent Server change exercised: #6750 (sync before error replies on `/sockets/session/{id}`;
replies are held until sync and the replay are sent). Canvas reads every frame of that socket
(`src/contexts/conversation-websocket-context.tsx`, `routeSessionFrame`).

Canvas feature: F06.reconnect (verify-openhands map), deepseek-flash.

1. `conversation start --prompt 'Reply with only the word HI. Do not run any tools.' --wait`: finished, `HI`.
   `browser reload`: one `websocket-open` on `/sockets/session/<id>?after_seq=7`, error banner count 0.
   Screenshot: `ui-socket-open-1-72-0.png`.
2. `control-openhands restart` (agent server restarted): the socket closed, the page reconnected by itself
   (`websocket-created`/`websocket-open` with `after_seq=7`, `Reconnecting` hidden), then a sent
   `Reply with only the word PONG.` got `PONG`; error banner count 0.
   Screenshot: `ui-after-restart-1-72-0.png`.

Result: no UI-visible difference; the held-reply writer does not change the normal sync/replay path Canvas
depends on. The other in-range server changes (#7613 plugin-fetch LookupSecrets, #7616 Cloud trajectory
uploads) only act against a Cloud backend and are not drivable on a local Canvas.
