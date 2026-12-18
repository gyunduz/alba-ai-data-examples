# AI SEO / GEO Audit: llms.txt, AI Crawler & Schema Checker: integration examples

> Status: live in the Apify Store: [AI SEO / GEO Audit: llms.txt, AI Crawler & Schema Checker](https://apify.com/albamediagroup/alba-ai-readiness-audit). Pay per result, no subscription.

Scores how readable a website is for AI search and assistants (AI crawler access, llms.txt, JSON-LD, text without JavaScript, headings, meta) with the top 3 fixes. Score method is ALBA AI DATA's own, not any AI company's.

Actor: [albamediagroup/alba-ai-readiness-audit](https://apify.com/albamediagroup/alba-ai-readiness-audit). Price: $0.003 per site audited, plus $0.001 per run start (Apify pay-per-event; you pay only for results).

This folder holds examples only. The Actor's source code is not public.

## What people use it for
- An audit of your own site before a GEO/AEO project
- A before/after check for client sites
- A monthly monitor that flags score changes

## Use it from an AI agent (MCP)
- MCP server URL: `https://mcp.apify.com?tools=albamediagroup/alba-ai-readiness-audit`
- Tool name: `albamediagroup--alba-ai-readiness-audit`
- Sign in with Apify (OAuth) or send `Authorization: Bearer <APIFY_TOKEN>`. Client setups: [integrations](../integrations).

Example prompts:
- "Can ChatGPT and Claude crawl and cite example.com? Give the top fixes."
- "Does this site have a valid llms.txt and JSON-LD?"

## Files
- `input.example.json`: a working input. Edit it for your case.
- `sample-output.json`: real output from a test run on 2026-12-17, shortened.
- `api/run.sh` and `api/run.py`: run the Actor through the Apify API and get the results back in one call. Both read `APIFY_TOKEN` from your environment and cap spend with `MAX_CHARGE_USD` (default $0.50).
- `n8n/scheduled-to-google-sheets.json`: an n8n workflow that runs the Actor on a schedule and writes the rows to Google Sheets.
- `mcp/server.json`: an MCP server entry. Any MCP client can also connect directly to `https://mcp.apify.com?tools=albamediagroup/alba-ai-readiness-audit` with Apify OAuth or a token.
## Quick start
```bash
export APIFY_TOKEN=...        # from Apify Console > Settings > API & Integrations
bash api/run.sh               # or: python3 api/run.py input.example.json
```

## Other no-code options
Apify's own Make and Zapier apps work with this Actor: run it, then read the dataset items. See [integrations](../integrations).
