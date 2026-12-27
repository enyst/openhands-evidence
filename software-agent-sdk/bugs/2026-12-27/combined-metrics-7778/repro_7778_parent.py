"""Parent-level variant: no sub-agent; get_combined_metrics() directly."""
import tempfile
from pydantic import SecretStr
from S02.fake_provider import FakeProvider
from openhands.sdk import LLM, Agent, Conversation
from openhands.sdk.llm import FallbackStrategy
from openhands.sdk.llm.llm_profile_store import LLMProfileStore

DOWN = {"status": 503}
THINK = {"tool": "think", "args": {"thought": "..."}}

def run(label, script):
    with FakeProvider(script) as server, tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        def llm(model, **kw):
            return LLM(model=model, base_url=server.url, api_key=SecretStr("x"), num_retries=0, **kw)
        LLMProfileStore(tmp).save("backup", llm("openai/gpt-4o-mini"), include_secrets=True)
        fb = FallbackStrategy(fallback_llms=["backup"], profile_store_dir=tmp)
        conv = Conversation(agent=Agent(llm=llm("openai/gpt-4o", fallback_strategy=fb), tools=[]),
                            workspace=tmp, visualizer=None)
        conv.send_message("hi"); conv.run()
        stats = conv.conversation_stats
        c = stats.get_combined_metrics()
        print(f"{label}: combined={c.model_name!r} token_model={c.accumulated_token_usage.model if c.accumulated_token_usage else None!r} "
              f"calls={[x.model for x in c.costs]} usage_ids={list(stats.usage_to_metrics)}")
        conv.close()

run("no fallback   ", [THINK, {"finish": "ok"}])
run("mixed         ", [THINK, DOWN, {"finish": "ok"}])
run("all fallback  ", [DOWN, THINK, DOWN, {"finish": "ok"}])
