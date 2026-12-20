set -eo pipefail
DK=$(control-agent-server launch --new --name i7663-docker --env OH_CONVERSATION_RUNTIME=docker \
  --env "DOCKER_HOST=unix://$AGENT_SERVER_VERIFY_HOME/no-docker.sock" --print-run)
export AGENT_SERVER_VERIFY_RUN=$DK
echo "RUN=$DK"
control-agent-server api GET /server_info --auth none --expect 200 --check conversation_runtime eq docker
control-agent-server llm preset deepseek >/dev/null
control-agent-server api POST /api/agent-profiles/qa-f36-agent \
  --json '{"llm_profile_ref": "deepseek-flash", "tools": [{"name": "terminal"}, {"name": "file_editor"}]}' --expect 201 >/dev/null
control-agent-server api POST "/api/agent-profiles/$(control-agent-server api GET /api/agent-profiles/qa-f36-agent --field profile.id)/activate" --expect 200 >/dev/null
control-agent-server api PATCH /api/settings/experimental/projects --json '{"enabled": true}' --expect 200
mkdir -p "$DK/fixtures/qa-7663-cat"
echo "--- 1. plain conversation create in docker mode (routed to Docker: 502 without a daemon)"
control-agent-server api POST /api/conversations --json "{\"workspace\": {\"kind\": \"LocalWorkspace\", \"working_dir\": \"$DK/fixtures/qa-7663-cat\"}, \"agent\": {\"llm\": {\"model\": \"openai/qa-stub\", \"api_key\": \"qa-stub-key\"}, \"tools\": []}}" --save i7663/plain-create || true
echo "--- 2. project with coordinator in docker mode"
control-agent-server api POST /api/projects --json "{\"name\": \"qa-7663\", \"coordinator\": {\"working_dir\": \"$DK/fixtures/qa-7663-cat\", \"title\": \"qa-7663-cat\"}}" --save i7663/project-create || true
P=$(control-agent-server api GET /api/projects --field projects.0.id || true)
CAT=$(control-agent-server api GET "/api/projects/$P" --field coordinator_conversation_id || true)
echo "P=$P CAT=$CAT"
echo "--- 3. coordinator: host meta.json? runtime manifest?"
control-agent-server state ls "home/.openhands/runtime-control/*.json" || true
control-agent-server api GET "/api/conversations/$CAT/runtime" --save i7663/coordinator-runtime || true
control-agent-server api GET "/api/conversations/$CAT" --save i7663/coordinator-get --field workspace || true
echo "--- 4. working_dir /workspace (Canvas 'A new folder')"
control-agent-server api POST /api/projects --json '{"name": "qa-7663-ws", "coordinator": {"working_dir": "/workspace", "title": "qa-7663-ws"}}' --save i7663/project-create-workspace || true
control-agent-server stop
