# UI check: Agent Canvas on agent-server main@df6cba5 (version 1.71.1)

Canvas: OpenHands/OpenHands main@acdce69 (Agent Canvas 1.54.0, pins agent-server 1.71.1),
launched with `control-openhands launch --new --sdk-path <software-agent-sdk at df6cba5> --build always`.
`control-openhands doctor`: ok; "agent-server matches pin: server=1.71.1".

## Reactions after #7526 (F37 / Canvas F30)

- `GET /api/settings/experimental` lists ask_user, message_edits, factories, projects, marketplace:
  no `conversation_reactions` (removed by OpenHands/software-agent-sdk#7526).
- Conversation 65599ae0 (deepseek-flash, reply "READY"): hovering the agent message,
  `browser count 'testid=add-reaction'` is 0 -> `canvas-F30.user-reacts-no-add-reaction-agent-server-1.71.1.png`.
- `POST /api/conversations/65599ae0.../reactions {"emoji":"+1","target_event_id":"6b1b8541..."}` -> 200,
  a user ReactionEvent (source user, removed false). After reload the 👍 chip renders
  (`testid=message-reactions`), but there is still no add-reaction button.
- Settings > Experimental has no "Conversation reactions" switch ->
  `canvas-F30.open-no-reactions-switch-agent-server-1.71.1.png`.

So the server accepts user reactions always (F37.picked / F37.rest pass), but Canvas still gates
its add-reaction control on the removed flag and never shows it.

## Native reasoning effort clear (#7446, #7576; F09 / S03)

- Composer pill read "deepseek-flash · High" before; `POST .../switch_reasoning_effort {"effort": null}` -> 200,
  `GET .../{id}` `current_effort` null; after a page reload the pill reads "deepseek-flash" with no level
  -> `canvas-native-effort-cleared-after-reload.png`.
