# Intelligent interface (Canvas) — live evidence

Run: control-openhands, Canvas branch `claude/project-thread-wf93we` (OpenHands/OpenHands),
Agent Server from OpenHands/software-agent-sdk#7462, DeepSeek (`deepseek-flash`) as the helper,
Paper theme, 1440x1500.

settings/ (Settings > Experimental, Intelligent interface on)
- 01-helper-off: the fields under the switch, helper Off
- 02-pick-helper: the picker lists saved profiles with a typical cost per use
- 03-helper-ready: helper picked, status ready, spend today/this week
- 04-paused: daily limit spent: paused notice, niceties hidden
- 05-failing: a helper with a bad key, after two failed calls: failing notice and Test again
- 06-switch-off: switch off, no fields

niceties/
- 01-ghost-reply: after the agent's turn, "✦ <reply>" and a small Tab key in the empty composer
- 02-tab-taken: Tab wrote the suggestion into the input; nothing was sent
- 03-board-summaries: ✦ one-line summaries on board cards and the project sidebar row
