# n8n

## As a tool for the n8n AI Agent (MCP)
1. Add an **AI Agent** node and connect a chat model.
2. Under Tools add **MCP Client Tool**.
3. Endpoint: `https://mcp.apify.com?tools=albamediagroup/alba-tender-radar`
4. Server transport: HTTP Streamable.
5. Authentication: Bearer, with your Apify API token stored as an n8n credential.
6. Tools to include: `albamediagroup--alba-tender-radar`.

Prompt example: "Find open public tenders for road maintenance in Canada closing in the next 3 weeks. Keep maxResults at 20."

## As a fixed daily workflow (no AI)
See [../../tender-radar/n8n/daily-tender-alerts.json](../../tender-radar/n8n/daily-tender-alerts.json): daily schedule → your profile → Apify API → only new tenders → Google Sheets. It was imported and run end to end in a test n8n instance on 2026-12-17.
