"""#7302: UserPromptSubmit additionalContext + deny on one prompt.
Expected: the message keeps its id, the deny blocks the step, no LLM call.
"""
import tempfile
from openhands.sdk import Agent, Conversation
from openhands.sdk.event import HookExecutionEvent, MessageEvent
from openhands.sdk.hooks import HookConfig, HookDefinition, HookMatcher
from openhands.sdk.testing import TestLLM

ws = tempfile.mkdtemp()
cfg = HookConfig(user_prompt_submit=[HookMatcher(hooks=[
    HookDefinition(command="""cat >/dev/null; echo '{"additionalContext":"QA_CTX note"}'; exit 0"""),
    HookDefinition(command="""cat >/dev/null; echo '{"decision":"deny","reason":"QA_HOOK blocked"}'; exit 2"""),
])])
conv = Conversation(agent=Agent(llm=TestLLM.from_messages([], usage_id="agent"), tools=[]),
                    workspace=ws, hook_config=cfg, visualizer=None)
conv.send_message("hi")
st = conv.state
msgs = [e for e in st.events if isinstance(e, MessageEvent) and e.source == "user"]
hooks = [e for e in st.events if isinstance(e, HookExecutionEvent)]
print("blocked_messages        :", dict(st.blocked_messages))
print("last_user_message_id    :", st.last_user_message_id)
print("user MessageEvent id    :", msgs[0].id, msgs[0].timestamp)
print("hook message_ids        :", [(h.message_id, h.timestamp) for h in hooks])
err = None
try:
    conv.run()
except Exception as e:
    err = f"{type(e).__name__}: {str(e)[:150]}"
print("run error               :", err)
print("execution_status        :", st.execution_status.value)
print("blocked_messages after  :", dict(st.blocked_messages))
print("REPRODUCED:", err is not None or bool(st.blocked_messages))
