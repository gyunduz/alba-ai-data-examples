# LangChain and LangGraph

`list_and_call.py` connects to the Apify MCP server with `langchain-mcp-adapters`, lists the ALBA tool and calls it once with a small input. The result holds the run's dataset id and items, depending on the Apify MCP server version.

```bash
pip install langchain-mcp-adapters
export APIFY_TOKEN=...
python list_and_call.py
```

## Give the tool to an agent
The tools from `client.get_tools()` are normal LangChain tools, so any tool-calling agent can use them:

```python
from langchain.agents import create_agent  # pip install langchain

tools = await client.get_tools()
agent = create_agent(model=os.environ["AGENT_MODEL"], tools=tools)  # any chat model id your LangChain setup supports
reply = await agent.ainvoke({"messages": [{"role": "user", "content": "Find open IT tenders in Ireland closing within 3 weeks"}]})
```

Cost control: the Actor charges per tender delivered. Keep `maxResults` small while testing.
