# Canvas UI check: SDK PR #6523 (event timestamps carry +00:00)

- OpenHands checkout: /home/user/OpenHands, served revision 20ea01a7c7a6
- SDK checkout: /home/user/software-agent-sdk at 9df2299 (contains e573b83), unmodified
- Launch: `TZ=Asia/Kolkata control-openhands launch --new --sdk-path /home/user/software-agent-sdk --build always`
  (launch forwards TZ; the agent-server process (port 18801) environ confirmed TZ=Asia/Kolkata)
- Run: /tmp/claude-0/-home-user/7191fd81-9cbd-5cba-a5a7-e5ed8b1e80f5/scratchpad/oh-verify/2026-12-16T0852-c05e50
- Doctor: ok; "agent-server matches pin: server=1.71.1, chosen by OH_AGENT_SERVER_LOCAL_PATH (default pin 1.71.1)";
  "meets the UI minimum: server=1.71.1 minimum=1.70.0"; sdk 1.71.1
- `control-openhands llm preset deepseek` (deepseek-flash), `control-openhands onboard --skip`
- `control-openhands conversation start --prompt "Reply with only the word OK. Do not run any tools." --wait`
  -> ecbd0fc3-66b6-49a7-99bb-b3980c054ebb, finished. UTC wall clock: 08:53:17 before, 08:53:21 after.
- `control-openhands api GET /api/conversations/<id>/events/search?limit=10` (events.json):
  user MessageEvent  "timestamp": "2026-12-16T08:53:19.212879+00:00"
  agent MessageEvent "timestamp": "2026-12-16T08:53:20.101007+00:00"
  All events end with +00:00 and are UTC (server local time would have been 14:23 IST).
- Feature: F06.message-timestamp (MessageTimestamp, testid=message-timestamp; label + tooltip = formatEventTimestamp)

## Observed rendering
Browser timezone initially Asia/Calcutta (inherits TZ from launch), UTC+05:30:
- user-tooltip-ist-browser.png (hover user message timestamp at 08:53:36 UTC): label "Just now", tooltip "Dec 16, 2026, 2:23 PM" = 08:53 UTC. Correct.
- agent-tooltip-ist-browser.png (08:53:44 UTC): label "Just now", tooltip "Dec 16, 2026, 2:23 PM". Correct.
  `<time datetime>` = raw +00:00 strings.
After `control-openhands browser timezone UTC` + reload:
- user-tooltip-utc-browser.png (08:53:46 UTC): label "Just now", tooltip "Dec 16, 2026, 8:53 AM". Correct.
  Both aria-labels "Dec 16, 2026, 8:53 AM".
Pre-fix behaviour (F06 Known failure #19543/#19833) would have shown tooltip 7:53 PM IST / 2:23 PM UTC.

No discrepancy. Run stopped with `control-openhands stop`; browser timezone reset first.
