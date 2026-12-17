# Claude

## claude.ai and Claude Desktop (remote connector)
1. Open Settings > Connectors > Add custom connector.
2. Name: `ALBA Tender Radar` (or any name).
3. URL: `https://mcp.apify.com?tools=albamediagroup/alba-tender-radar`
4. Connect and sign in to Apify when the browser opens (OAuth).

Then ask, for example: "Use ALBA Tender Radar to find open IT tenders in Ireland closing within 3 weeks."

## Claude Code
```bash
claude mcp add --transport http alba-tender-radar "https://mcp.apify.com?tools=albamediagroup/alba-tender-radar"
```
Run `/mcp` inside Claude Code to sign in with OAuth. To use a token instead, add `--header "Authorization: Bearer $APIFY_TOKEN"` to the command.
