import sys
from openhands.sdk.skills import load_project_skills
from openhands.sdk.workspace import RemoteWorkspace

host, project = sys.argv[1], sys.argv[2]
with RemoteWorkspace(host=host, working_dir=project) as ws:
    remote, ctx = ws.load_skills_from_agent_server(
        load_public=False, load_user=False, load_org=False
    )
print("local: ", [(s.name, s.trigger) for s in load_project_skills(project)])
print("remote:", [(s.name, s.trigger) for s in remote])
# downstream effect: rule appears in system prompt suffix?
suffix = ctx.get_system_message_suffix() or ""
print("remote rule in system suffix:", "Every repository method" in suffix)
from openhands.sdk.context import AgentContext
local_ctx = AgentContext(skills=load_project_skills(project), load_public_skills=False)
print("local rule in system suffix: ", "Every repository method" in (local_ctx.get_system_message_suffix() or ""))
print("local tool-use suffix app/x.py fires: ", local_ctx.get_tool_use_suffix("app/x.py", []) is not None)
print("remote tool-use suffix app/x.py fires:", ctx.get_tool_use_suffix("app/x.py", []) is not None)
