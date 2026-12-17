"""Give ALBA Global Tender Radar to an agent built with the OpenAI Agents SDK.

pip install openai-agents
export APIFY_TOKEN=...      # Apify Console > Settings > API & Integrations
export OPENAI_API_KEY=...
python tender_agent.py "Find open cybersecurity tenders in Germany closing in the next 30 days"
"""
import asyncio
import os
import sys

from agents import Agent, Runner
from agents.mcp import MCPServerStreamableHttp

ACTOR = "albamediagroup/alba-tender-radar"


async def main(question: str) -> None:
    async with MCPServerStreamableHttp(
        name="ALBA Tender Radar",
        params={
            "url": f"https://mcp.apify.com?tools={ACTOR}",
            "headers": {"Authorization": f"Bearer {os.environ['APIFY_TOKEN']}"},
            "timeout": 60,
        },
        client_session_timeout_seconds=300,  # tender searches can take a few minutes
    ) as server:
        agent = Agent(
            name="Bid assistant",
            instructions=(
                "Use the tender tool to find public tenders. Keep maxResults at 20 or less. "
                "Answer with a short table: title, buyer, country, deadline, score and the tender link."
            ),
            mcp_servers=[server],
        )
        result = await Runner.run(agent, question)
        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main(" ".join(sys.argv[1:]) or "Find open IT tenders in Ireland closing within 3 weeks"))
