from dotenv import load_dotenv
import asyncio
from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from ddgs import DDGS
load_dotenv()
model_client = OpenAIChatCompletionClient(model="gpt-4o-mini")
def web_search(query: str) -> str:
    """Search the web for the given query and return the results."""
    with DDGS() as ddg:
        results = ddg.text(query, max_results=5)
    return "\n".join(
        [f"- {result.get('title', '')}: {result.get('body', '')}" for result in results]
    )
assistant_agent = AssistantAgent(
    model_client=model_client,
    system_message="You are a helpful assistant that provides weather news and updates in exactly 3 short lines.",
    name="Weather_News_Assistant",
    tools=[web_search]
    )   
async def main():
    return await assistant_agent.run(task="Provide the latest weather news and updates for Arakkonam.")

result = asyncio.run(main())
print(result.messages[-1].content)

