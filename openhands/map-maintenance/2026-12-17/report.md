# verify-openhands daily delta pass, 2026-12-17

Verdict: **delta pass, changed.** BASE main@20ea01a7c7a6 → TARGET main@600819f5ebcd (18 first-parent commits). Stacks: checkout HEAD 0681aeab9 (TARGET merged into the open map PR branch), Agent Server 1.71.1, automation 1.41.1, deepseek-flash. 15 `launch --new` runs by 11 agents (7 workers, 3 independent re-verifiers, 2 bug re-reproductions); per-run reports in `runs/`.

## Counts (all runs)

| run | pass | fail | blocked | not-run | xfail | xpass |
|---|---|---|---|---|---|---|
| 0902-84dd71 (F32) | 20 | 3 | 1 | 0 | 0 | 0 |
| 0902-aae9d9 (smoke, 18 families + F26.lan-http-origin) | 20 | 0 | 0 | 0 | 0 | 0 |
| 0902-b4903e (F19, F21, F22, F23, F28) | 86 | 8 | 3 | 3 | 3 | 1 |
| 0902-cb66bf (F02, F03, F05, F06, F29) | 91 | 6 | 11 | 38 | 1 | 0 |
| 0902-e6b3db (new bug intake) | 1 | 6 | 3 | 0 | 0 | 0 |
| 0911-1b5856 (#20719 on 1.69.0) | 1 | 0 | 0 | 0 | 0 | 0 |
| 0914-4b54fa (F07 drift) | 6 | 3 | 0 | 0 | 0 | 0 |
| 0934-00e9dc (#20827 repro) | 0 | 1 | 0 | 0 | 0 | 0 |
| 0940-b17be6 (F05/F06 remainder) | 41 | 11 | 2 | 2 | 1 | 0 |
| 0940-eafc34 (rotation F04, F11, F18, F25) | 64 | 4 | 29 | 26 | 1 | 0 |
| 1000-67c2bd (re-verify F19/F22/F28/F32/F04) | 12 | 2 | 0 | 0 | 2 | 0 |
| 1000-fe736a (re-verify F02/F03/F07/F13/F16/F18) | 6 | 6 | 5 | 0 | 0 | 0 |
| 1017-62f496 (#20831 repro) | 0 | 1 | 0 | 0 | 0 | 0 |
| 1019-6fbd11 (#20831 repro, before #19554) | 0 | 1 | 0 | 0 | 0 | 0 |
| 1019-78c4cc (re-verify F05/F06) | 6 | 1 | 1 | 0 | 0 | 0 |
| **total** | 354 | 53 | 55 | 69 | 8 | 1 |

The F06.conversation-mention-link fix check is in 1019-78c4cc's evidence (driven with Projects on).

Every fail is a known open issue reproduced (#20814, #20817, #20805, #20804, #20802, #20812, #20030, #20448, #20490, #20735, #19645, #20201, #20734, #20688, #18999, #18063, #20562, #16263, #20223, #20684, #19543, #16947, #18263, #20732, #17162, #16735, SDK#7302, SDK#4990, SDK#5496), one of the two new defects (#20827, #20831), or a literal old recipe that was map drift and is fixed in this pass (F07 precondition, F07.git-control-bar-send). The xpass is F22.template-agent-help (#20721 fixed by #20722).

Blocked by prerequisite: OpenHands Cloud / Enterprise backend (most), Docker daemon, a build with `VITE_POSTHOG_SURVEY_ID`, an authorized OpenHands LLM-proxy profile (scored critic), a Codex ChatGPT login (F29 used the map's DeepSeek stand-in), a server exposing the Conversation mentions switch (F05.conversation-mention-picker).
Not-run: rotation depth rows in F04/F25 and a few F03/F05/F19/F22 rows, each named in its run report.
