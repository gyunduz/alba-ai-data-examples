# ALBA AI DATA: tools for AI agents and automations (Apify Actors)

Ready-to-use examples for the ALBA AI DATA Actors on Apify: inputs, real sample outputs, API scripts, MCP connections for AI agents (Claude, ChatGPT, Cursor, VS Code, LangChain, OpenAI Agents SDK, n8n) and no-code workflows (n8n, Make, Zapier).

This repository contains examples and documentation only. It contains no Actor source code and no secrets.

| Tool | What it does | Status | Folder |
|---|---|---|---|
| [Global Tender Radar](https://apify.com/albamediagroup/alba-tender-radar) | Public tenders that fit your company, scored 0-100 with reasons (EU TED, UK Find a Tender, World Bank, CanadaBuys, SAM.gov) | Live | [tender-radar](tender-radar) |
| Dataset Merge & Dedupe | Merge datasets and remove exact and fuzzy duplicates, with explained scores | In Apify review | [dataset-dedupe](dataset-dedupe) |
| Domain Expiry Monitor | Expiry dates, registrar and status from official RDAP registries | In Apify review | [domain-monitor](domain-monitor) |
| AI Readiness Audit | Website score for AI search and assistants (GEO/AEO), with top fixes | In Apify review | [ai-readiness-audit](ai-readiness-audit) |
| SEC EDGAR Radar | New SEC filings (8-K, 10-K, 10-Q) and key XBRL financials by ticker | In Apify review | [sec-edgar-radar](sec-edgar-radar) |

## Use it from an AI agent (MCP)
Point any MCP client to the hosted Apify MCP server with the tool you want:

```
https://mcp.apify.com?tools=albamediagroup/alba-tender-radar
```

Sign in with Apify OAuth, or send `Authorization: Bearer <APIFY_TOKEN>`. Step-by-step setups are in [integrations](integrations). The tools are also listed in the official MCP Registry as `io.github.gyunduz/<actor-name>`.

## Use it from code or no-code
1. **API.** Each tool folder has `api/run.sh` and `api/run.py`. Set `APIFY_TOKEN` and run. Each script caps spend per run with `MAX_CHARGE_USD`.
2. **n8n, Make, Zapier.** See [integrations](integrations). Tender Radar has a ready n8n workflow.

## Pricing and safety
- Pay per result on Apify (pay-per-event). Set a spending cap per run.
- Keep your Apify token in an environment variable or your tool's credential store. Never commit it.
- Data comes from official public sources. Source licences are named in the records where relevant.

## Contact
ALBA AI DATA, data@alba.az. Requests for new sources, inputs or tools are welcome in GitHub Issues.
