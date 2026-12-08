# OpenHands/OpenHands#18425: Git identity from Settings reaches agent commits

AI-generated evidence (Claude Code) on Engel Nyst's behalf, 2026-12-08.

- PR: https://github.com/OpenHands/OpenHands/pull/18425 (fixes #17899), Canvas head `aa0a36d4d`; "main" is the merge commit `9716555ef` (= OpenHands main `a6cd7736b`) without the fix.
- SDK: https://github.com/OpenHands/software-agent-sdk/pull/7393 at `d702121`, run with `control-openhands launch --sdk-path`, with the four package versions bumped locally to 1.67.0 (uncommitted) so Canvas's `>= 1.67.0` gate passes. The real release number may differ.
- LLM: the repo's mock LLM (`tests/e2e/mock-llm/scripts/mock-llm-server.py`), scripted to run one terminal command. Canvas, Agent Server, terminal and git are real. Private HOME with no `~/.gitconfig`.

Steps (`run.sh`): Settings > Application, set Git username `QA Tester` and email `qa-tester@example.com`, Save. Start a conversation through the composer. The agent runs
`env | grep '^GIT_' | sort; git init -q qa_t && cd qa_t && git commit --allow-empty -qm x; git log -1 --format='AUTHOR=%an <%ae> COMMITTER=%cn <%ce>'`.

| | Canvas main + SDK #7393 | Canvas #18425 + SDK #7393 | Canvas #18425 + released SDK 1.66.0 |
|---|---|---|---|
| `GIT_*` in the terminal | none | all four | none (identity not sent) |
| commit | `Author identity unknown`, exit 128 | `AUTHOR=QA Tester <qa-tester@example.com> COMMITTER=QA Tester <qa-tester@example.com>` | `Author identity unknown` (conversation starts and runs normally; no 422) |

Screenshots: `fix-settings-saved.png`, `main-conversation.png`, `fix-conversation.png`.
