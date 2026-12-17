# Product Recall Radar (CPSC & FDA): integration examples

> Status: not public in the Apify Store yet. The links and the MCP URL start working once it is public.

US product recalls in one format: CPSC consumer products and FDA food, drug and medical device enforcement reports. Filter by keyword, brand or FDA class; monitoring mode returns only new or changed recalls.

Actor: [albamediagroup/alba-recall-radar](https://apify.com/albamediagroup/alba-recall-radar). Price: $0.0015 per recall delivered, plus $0.001 per run start (Apify pay-per-event; you pay only for results).

This folder holds examples only. The Actor's source code is not public.

## What people use it for
- Daily recall alerts for the brands or product types you sell
- A compliance feed for marketplaces and retailers
- Giving an AI agent fresh recalls to check against a product catalogue

## Use it from an AI agent (MCP)
- MCP server URL: `https://mcp.apify.com?tools=albamediagroup/alba-recall-radar`
- Tool name: `albamediagroup--alba-recall-radar`
- Sign in with Apify (OAuth) or send `Authorization: Bearer <APIFY_TOKEN>`. Client setups: [integrations](../integrations).

Example prompts:
- "Find FDA Class I food recalls from the last 14 days that mention peanuts."
- "Did CPSC recall any baby products with button batteries this month?"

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
