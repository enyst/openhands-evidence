# Decision cards on the input request schema (SDK)

Evidence for the SDK PR that moves decision cards (`ask_user`) onto the shared
input request schema (`openhands.sdk.user_input`), on branch
`claude/project-thread-xy3v2m` of OpenHands/software-agent-sdk, commit 8d0d401
(merged with main as a085b4c, same content).

`F40-live/`: the verify-agent-server F40 family replayed with
`control-agent-server map run --file F40 --fresh --keep-going` on 2026-12-15,
against a real Agent Server from that checkout, with DeepSeek (deepseek-flash)
making every question. Result (`map-run-summary.json`): 11 pass, 1 xfail.
The xfail is `F40.goal-abandoned-branch`, the known #6907, fixed separately in
SDK #7554 (not in this branch).

Each folder holds the saved request/response exchanges for one sub-feature;
`map-run/` holds the per-bullet transcripts. Keys are masked by the tool.

AI-generated on Engel Nyst's behalf (Claude).
