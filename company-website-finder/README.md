# Company Website Finder (name to domain): integration examples

> Status: not public in the Apify Store yet. The links and the MCP URL start working once it is public.

Turn a list of company names into official websites and domains. Uses Wikidata's official website records first, then checks obvious domains against the home page. Confidence score, Wikidata ID and country included. You pay only for companies whose website is found.

Actor: [albamediagroup/alba-company-website-finder](https://apify.com/albamediagroup/alba-company-website-finder). Price: $0.001 per company whose website is found, plus $0.001 per run start (Apify pay-per-event; you pay only for results).

This folder holds examples only. The Actor's source code is not public.

## What people use it for
- Adding website and domain columns to a company list
- Preparing domains for tech-stack or email-security checks
- Letting an AI agent resolve company names before research

## Use it from an AI agent (MCP)
- MCP server URL: `https://mcp.apify.com?tools=albamediagroup/alba-company-website-finder`
- Tool name: `albamediagroup--alba-company-website-finder`
- Sign in with Apify (OAuth) or send `Authorization: Bearer <APIFY_TOKEN>`. Client setups: [integrations](../integrations).

Example prompts:
- "Find the official websites of Siemens, Shopify and Patagonia."
- "Which of these 20 company names have an official website on record?"

## Files
- `input.example.json`: a working input. Edit it for your case.
- `sample-output.json`: real output from a test run on 2026-12-17, shortened.
- `api/run.sh` and `api/run.py`: run the Actor through the Apify API and get the results back in one call. Both read `APIFY_TOKEN` from your environment and cap spend with `MAX_CHARGE_USD` (default $0.50).
- `n8n/scheduled-to-google-sheets.json`: an n8n workflow that runs the Actor on a schedule and writes the rows to Google Sheets.
- `mcp/server.json`: the MCP server entry for the official MCP Registry.

## Quick start
```bash
export APIFY_TOKEN=...        # from Apify Console > Settings > API & Integrations
bash api/run.sh               # or: python3 api/run.py input.example.json
```
