import tempfile

from pydantic import SecretStr
from S02.fake_provider import FakeProvider

from openhands.sdk import LLM, Agent, Conversation, Tool
from openhands.sdk.llm import FallbackStrategy
from openhands.sdk.llm.llm_profile_store import LLMProfileStore
from openhands.sdk.subagent import register_agent
from openhands.tools.task import TaskToolSet

DOWN = {"status": 503}
THINK = {"tool": "think", "args": {"thought": "..."}}
register_agent("helper", lambda llm: Agent(llm=llm, tools=[]), "Uses the parent's LLM.")


def run(child_calls):
    delegate = {"tool": "task", "args": {"prompt": "Help.", "subagent_type": "helper"}}
    with (
        FakeProvider([delegate, *child_calls, {"finish": "done"}]) as server,
        tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp,
    ):

        def llm(model, **kwargs):
            return LLM(model=model, base_url=server.url, api_key=SecretStr("x"),
                       num_retries=0, **kwargs)

        LLMProfileStore(tmp).save("backup", llm("openai/gpt-4o-mini"), include_secrets=True)
        fallback = FallbackStrategy(fallback_llms=["backup"], profile_store_dir=tmp)
        agent = Agent(llm=llm("openai/gpt-4o", fallback_strategy=fallback),
                      tools=[Tool(name=TaskToolSet.name)])
        conversation = Conversation(agent=agent, workspace=tmp, visualizer=None)
        conversation.send_message("Delegate once.")
        conversation.run()
        for usage_id, metrics in conversation.conversation_stats.usage_to_metrics.items():
            if usage_id.startswith("task:"):
                print(metrics.model_name, "<-", [cost.model for cost in metrics.costs])
        conversation.close()


run([THINK, {"finish": "ok"}])  # no fallback
run([THINK, DOWN, {"finish": "ok"}])  # second call falls back
run([DOWN, THINK, DOWN, {"finish": "ok"}])  # both calls fall back
