#!/usr/bin/env bash
# Minimal repro: custom tool module gone after restart -> POST message is 500.
# Run from the repository root; optional CHECKOUT=<worktree> launches another checkout.
set -euo pipefail
export PATH="$PWD/.agents/skills/verify-agent-server/scripts:$PATH"
export AGENT_SERVER_VERIFY_RUN=$(control-agent-server launch --new --print-run ${CHECKOUT:+--checkout "$CHECKOUT"})
echo "run: $AGENT_SERVER_VERIFY_RUN" >&2
trap 'control-agent-server stop >/dev/null' EXIT
control-agent-server doctor >/dev/null
control-agent-server llm preset deepseek >/dev/null        # needs $DEEPSEEK_API_KEY
T="$AGENT_SERVER_VERIFY_RUN/fixtures/pytools"; W="$AGENT_SERVER_VERIFY_RUN/fixtures/ws"; mkdir -p "$T" "$W"
cat > "$T/qa_f27_tools.py" <<'EOF'
from pydantic import Field

from openhands.sdk import Action, Observation, ToolDefinition
from openhands.sdk.tool import ToolExecutor, register_tool


class QaF27EchoAction(Action):
    marker: str = Field(description="The marker text to echo back.")


class QaF27EchoObservation(Observation):
    pass


class QaF27EchoExecutor(ToolExecutor):
    def __call__(self, action, conversation=None):
        return QaF27EchoObservation.from_text(text=f"QA_F27_ECHO_RAN {action.marker}")


class QaF27EchoTool(ToolDefinition[QaF27EchoAction, QaF27EchoObservation]):
    @classmethod
    def create(cls, conv_state=None, **params):
        return [cls(description="QA echo tool: returns the marker it is given.", action_type=QaF27EchoAction,
                    observation_type=QaF27EchoObservation, executor=QaF27EchoExecutor())]


register_tool("qa_f27_echo", QaF27EchoTool)
EOF
# 1. Server that can import the module; a conversation that uses its tool.
control-agent-server restart --env OH_EXTRA_PYTHON_PATH="$T" >/dev/null
CID=$(control-agent-server conversation start --workspace "$W" --tools qa_f27_echo --no-autotitle \
  --body-json '{"tool_module_qualnames": {"qa_f27_echo": "qa_f27_tools"}}' \
  --prompt 'Reply with the single word ok.' --wait --timeout 300 --print-id)
# 2. Restart without the module directory: the module can no longer be imported.
control-agent-server restart --reset-config >/dev/null
# 3. Send a message. Expected 200; the defect answers 500 (AssertionError from init_state).
control-agent-server api POST "/api/conversations/$CID/events" \
  --json '{"role": "user", "content": [{"type": "text", "text": "Reply with the single word ok."}], "run": false}' \
  --expect 200 --save repro/send
# 4. (Optional, CONTINUE=1) the conversation keeps running on the model, without the lost tool.
if [ -n "${CONTINUE:-}" ]; then
  control-agent-server conversation send "$CID" --text 'Reply with the single word ok.' --wait --timeout 300
  control-agent-server api GET "/api/conversations/$CID" --expect 200 --check execution_status eq finished     --check agent.tools not-contains qa_f27_echo --save repro/after-run
  control-agent-server conversation events "$CID" --kinds SystemPromptEvent --expect-count 1 --save repro/system-prompt
fi
