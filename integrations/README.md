# Use ALBA AI DATA tools from AI agents and automation platforms

Every ALBA AI DATA Actor is reachable through the hosted Apify MCP server. One URL per tool:

```
https://mcp.apify.com?tools=albamediagroup/<actor-name>
```

Several tools at once: `https://mcp.apify.com?tools=albamediagroup/alba-tender-radar,albamediagroup/alba-dataset-dedupe`

The tool name the agent sees is `albamediagroup--<actor-name>`, for example `albamediagroup--alba-tender-radar`.

Sign in with Apify OAuth in clients that support it, or send `Authorization: Bearer <APIFY_TOKEN>`. You pay Apify per result (pay-per-event). Set a spending cap where the client allows it.

| Platform | Folder | How it connects |
|---|---|---|
| Claude (claude.ai, Desktop, Claude Code) | [claude](claude) | Remote MCP connector |
| ChatGPT | [chatgpt](chatgpt) | Developer mode MCP connector |
| Cursor, VS Code | [cursor-vscode](cursor-vscode) | `mcp.json` |
| LangChain / LangGraph | [langchain](langchain) | `langchain-mcp-adapters` |
| OpenAI Agents SDK | [openai-agents](openai-agents) | `MCPServerStreamableHttp` |
| n8n AI Agent | [n8n-mcp](n8n-mcp) | MCP Client Tool node |
| Make | [make](make) | Apify app modules |
| Zapier | [zapier](zapier) | Apify app actions |

## Good prompts to try
- "Find open public tenders for cybersecurity services in Germany and the UK closing in the next 30 days, scored for a mid-size IT company."
- "Merge these two lead lists and remove fuzzy duplicates; explain each merge."
- "Which of these 200 domains expire in the next 60 days?"
- "Audit example.com for AI search readiness and give me the top 3 fixes."
- "Show the last 8-K filings for NVDA and MSFT with item labels."
- "Any CPSC or FDA recalls this week that mention button batteries?"
- "Find the official websites of these 50 companies."
- "Compare the GitHub health of requests, httpx and aiohttp."
- "What CMS and email provider do these 20 competitor sites use, and do they have DMARC?"
