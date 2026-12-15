# Decision cards on the input request schema (Canvas)

Screenshots for the Canvas PR that answers decision cards through
`POST /api/conversations/{id}/user_input/{request_id}/answer` and adds Skip.
Canvas branch `claude/project-thread-xy3v2m` of OpenHands/OpenHands, run with
verify-openhands (`control-openhands launch --sdk-path` on the SDK branch of
OpenHands/software-agent-sdk#7597, TypeScript client packed from it), Paper
theme, DeepSeek flash asking every question, 2026-12-15.

- asked.png / asked-phone.png: a pending card, desktop and 390x844 phone
- answered.png: option tapped with a note
- words-typed.png / words-answered.png: answered in own words only
- skipped.png: Skip, then the agent decided by itself
- answered-in-chat.png: answered by a chat message instead of the card
- flag-off.png: the Decision cards switch off; card read-only

AI-generated on Engel Nyst's behalf (Claude).
