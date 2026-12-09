# Evidence: the user's reactions in a worker reach the coordinator

Source: OpenHands/software-agent-sdk PR for issue #7424, commit d90d4a3 (branch `claude/project-thread-r38bb1`), 2026-12-09.

Recipe `F36.reaction` in `.agents/skills/verify-agent-server/references/feature-map/F36-projects.md`, run with
`control-agent-server map run --file F36 --only F36.reaction --fresh` against a real agent server and DeepSeek Flash
(the worker really answered "noted"; the user then reacted 👍 over REST).

- `after/`: on the PR branch, pass. `coordinator-copy.json` is the note saved in the coordinator, sender the worker; the coordinator stayed idle.
- `before/`: the same recipe against `origin/main` (1d2e637), fail: the coordinator got no note.

AI-generated on Engel's behalf.
