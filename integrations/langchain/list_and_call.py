"""Call ALBA Global Tender Radar from LangChain through the Apify MCP server.

pip install langchain-mcp-adapters
export APIFY_TOKEN=...   # Apify Console > Settings > API & Integrations
python list_and_call.py
"""
import asyncio
import json
import os

from langchain_mcp_adapters.client import MultiServerMCPClient

ACTOR = "albamediagroup/alba-tender-radar"
TOOL = ACTOR.replace("/", "--")  # albamediagroup--alba-tender-radar

INPUT = {
    "keywords": ["cybersecurity", "penetration testing"],
    "countries": ["DE", "IE"],
    "sources": ["ted", "uk_fts"],
    "onlyOpen": True,
    "minDaysLeft": 7,
    "maxResults": 10,  # keeps the cost of this example under about $0.04
}


async def main() -> None:
    client = MultiServerMCPClient(
        {
            "alba": {
                "transport": "streamable_http",
                "url": f"https://mcp.apify.com?tools={ACTOR}",
                "headers": {"Authorization": f"Bearer {os.environ['APIFY_TOKEN']}"},
            }
        }
    )
    tools = await client.get_tools()
    print("Tools:", [t.name for t in tools])
    tender_tool = next(t for t in tools if t.name == TOOL)
    result = await tender_tool.ainvoke(INPUT)
    print(json.dumps(result, indent=2, default=str)[:4000])


if __name__ == "__main__":
    asyncio.run(main())
