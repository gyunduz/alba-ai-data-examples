# OpenAI Agents SDK

`tender_agent.py` connects an agent to the hosted Apify MCP server with `MCPServerStreamableHttp` and lets it call ALBA Global Tender Radar.

```bash
pip install openai-agents
export APIFY_TOKEN=... OPENAI_API_KEY=...
python tender_agent.py "Find open cybersecurity tenders in Germany closing in the next 30 days"
```

The instructions tell the agent to keep `maxResults` small, which keeps each run cheap.
