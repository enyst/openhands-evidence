# Canvas inbox for all conversations — live evidence

Issue: OpenHands/OpenHands#20634 · Server: OpenHands/software-agent-sdk#7497

Run: `control-openhands launch --new --sdk-path <software-agent-sdk @ claude/project-thread-w3a28f>` from
enyst/openhands-experimental @ claude/project-thread-w3a28f, Paper theme, DeepSeek (`llm preset deepseek`),
inbox turned on through Settings › Experimental. Ledger: `ledger.jsonl` (10 pass).

| Step | Screenshot |
|---|---|
| Inbox off: ordinary list | inbox-off-ordinary-list.png |
| Turned on in Settings | settings-inbox-on.png |
| On: four groups, Resolved folded | inbox-on-first.png |
| Asking under Needs you, working, idle, auto-resolved with judge note; hover shows Resolve | four-groups-hover-resolve.png |
| Resolve from the row → Resolved (user) | after-user-resolve.png |
| Hover Reopen on a resolved row | hover-reopen.png |
| Open the asking conversation | open-asking-conversation.png |
| After answering "Blue": leaves Needs you, judge resolves it | after-answer.png |
| Paused (agent server restarted mid-run) under Needs you, running under Working | paused-working-idle.png |
| Idle: 20 rows + Load more | load-more-button.png |
| After Load more: 22 rows, no button | after-load-more.png |
| Phone width | phone.png |
| Inbox off again: ordinary list back, /api/inbox 404 | inbox-off-again.png |

Raw recordings: inbox-walkthrough.mp4 (turn on → resolve → reopen → answer), inbox-walkthrough-2.mp4 (paused/working, Load more, phone, turn off).

## Upstream build (OpenHands/OpenHands @ claude/project-thread-w3a28f)

Same SDK branch, Paper, DeepSeek. `upstream/four-groups.png`: asking under Needs you, working, idle, auto-resolved with the judge's note. Resolve moved the idle row to Resolved (Idle 0 / Resolved 2), Reopen brought it back, Inbox off restored the ordinary list (`upstream/off.png`). Ledger: `upstream/ledger.jsonl`.

Narrated walkthrough (Kokoro af_heart, low pad; idle waits sped up): `inbox-narrated.mp4`. Sources: /mnt/project-files/inbox/video/src in the project.
