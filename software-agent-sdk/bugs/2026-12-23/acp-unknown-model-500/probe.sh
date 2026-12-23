#!/bin/bash
. /tmp/claude-0/-home-user/ee43af71-25b4-53cf-9126-06559c0c908a/scratchpad/env.sh
cd /home/user/software-agent-sdk
export AGENT_SERVER_VERIFY_RUN=$(control-agent-server launch --new --print-run $LAUNCH_EXTRA)
echo RUN=$AGENT_SERVER_VERIFY_RUN
trap 'control-agent-server stop' EXIT
control-agent-server doctor | python3 -c 'import json,sys;print("doctor ok:",json.load(sys.stdin).get("ok"))'
LID=$(control-agent-server conversation start --no-autotitle --body-json '{"agent_settings": {"agent_kind": "acp", "acp_server": "claude-code", "acp_model": "sonnet"}}' \
  --secret ANTHROPIC_API_KEY="$DEEPSEEK_API_KEY" --secret ANTHROPIC_BASE_URL=https://api.deepseek.com/anthropic --secret IS_SANDBOX=1 \
  --prompt 'Reply with the single word: ok' --wait --until finished,error --timeout 300 --print-id)
echo LID=$LID
control-agent-server api GET "/api/conversations/$LID" --quiet --check execution_status eq finished --save G-probe/after-turn >/dev/null && echo turn-finished
control-agent-server api GET "/api/conversations/$LID" --field . | python3 -c '
import json,sys;d=json.load(sys.stdin)
print("current_model",d.get("current_model_id"),"effort",d.get("current_effort"))
print("models",[m["model_id"] for m in d.get("available_models") or []])
print("efforts",[e["value"] for e in d.get("available_efforts") or []])'
control-agent-server api POST "/api/conversations/$LID/switch_acp_model" --json '{"model": "qa-f09-nope"}' --expect 4xx,5xx --save G-probe/unknown-model
control-agent-server api GET "/api/conversations/$LID" --field . | python3 -c "import json,sys;d=json.load(sys.stdin);print(\"after-unknown model\",d.get(\"current_model_id\"),d[\"agent\"].get(\"acp_model\"),d.get(\"agent_state\",{}).get(\"acp_current_model_id\"))"
control-agent-server api POST "/api/conversations/$LID/switch_acp_model" --json '{"model": "haiku"}' --expect 200 >/dev/null && echo switched-haiku
control-agent-server api GET "/api/conversations/$LID" --field . | python3 -c '
import json,sys;d=json.load(sys.stdin)
print("current_model",d.get("current_model_id"),"efforts",[e["value"] for e in d.get("available_efforts") or []])'
control-agent-server api POST "/api/conversations/$LID/switch_acp_effort" --json '{"effort": "ultra"}' --expect 400
