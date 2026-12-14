#!/bin/bash
# repro.sh [CHECKOUT] [NAME]: fresh run, fake login, save bad subscription profiles, read back, list, stop.
set -u
source /tmp/claude-0/-home-user/e181bf75-426c-50b0-960c-b7a9689b3ede/scratchpad/env.sh
cd /home/user/software-agent-sdk
args=(launch --new --print-run --name "${2:-subrepro}")
[ -n "${1:-}" ] && args+=(--checkout "$1")
export AGENT_SERVER_VERIFY_RUN=$(control-agent-server "${args[@]}")
echo "RUN=$AGENT_SERVER_VERIFY_RUN"
auth="$AGENT_SERVER_VERIFY_RUN/home/.openhands/auth"; mkdir -p "$auth"
exp=$(( $(date +%s) * 1000 + 3600000 ))
printf '{"type": "oauth", "vendor": "openai", "access_token": "qa-f24-access-token", "refresh_token": "qa-f24-refresh-token", "expires_at": %s}\n' "$exp" > "$auth/openai_oauth.json"; chmod 600 "$auth/openai_oauth.json"
A="control-agent-server api"
$A GET /api/llm/subscription/openai/status
for pair in "qa-bad-xprov|anthropic/claude-qa-f24" "qa-bad-space|codex qa preview" "qa-good|codex-qa-f24-preview"; do
  N=${pair%%|*}; M=${pair#*|}
  echo "== POST $N model=$M"
  $A POST /api/profiles/$N --json "{\"llm\": {\"model\": \"$M\", \"auth_type\": \"subscription\"}}" --save F24.custom-model-profile/repro-post-$N
  echo "== GET $N"
  $A GET /api/profiles/$N --save F24.custom-model-profile/repro-get-$N
done
echo "== LIST"; $A GET /api/profiles --save F24.custom-model-profile/repro-list
ls "$AGENT_SERVER_VERIFY_RUN/home/.openhands/" 2>/dev/null; find "$AGENT_SERVER_VERIFY_RUN/home/.openhands" -path '*profiles*' 2>/dev/null
control-agent-server stop
