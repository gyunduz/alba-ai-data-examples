# Dataset Deduplication & Fuzzy Matching (CSV, JSON, Apify): integration examples

> Status: live in the Apify Store: [Dataset Deduplication & Fuzzy Matching (CSV, JSON, Apify)](https://apify.com/albamediagroup/alba-dataset-dedupe). Pay per result, no subscription.

Merge Apify datasets, CSV/JSON files and pasted rows, then find exact and fuzzy duplicates of companies, domains, emails and phones. Every merge is explained with a 0-100 score.

Actor: [albamediagroup/alba-dataset-dedupe](https://apify.com/albamediagroup/alba-dataset-dedupe). Price: $0.00025 per input row, plus $0.001 per run start (Apify pay-per-event; you pay only for results).

This folder holds examples only. The Actor's source code is not public.

## What people use it for
- Cleaning a company list merged from several scrapers
- Removing duplicate domains before outreach research
- Checking why two rows were merged, with the score and reasons

## Use it from an AI agent (MCP)
- MCP server URL: `https://mcp.apify.com?tools=albamediagroup/alba-dataset-dedupe`
- Tool name: `albamediagroup--alba-dataset-dedupe`
- Sign in with Apify (OAuth) or send `Authorization: Bearer <APIFY_TOKEN>`. Client setups: [integrations](../integrations).

Example prompts:
- "Merge these two company lists and remove duplicates by name and domain."
- "Why were these two rows merged? Show the match score."

## Files
- `input.example.json`: a working input. Edit it for your case.
- `sample-output.json`: real output from a test run on 2026-12-17, shortened.
- `api/run.sh` and `api/run.py`: run the Actor through the Apify API and get the results back in one call. Both read `APIFY_TOKEN` from your environment and cap spend with `MAX_CHARGE_USD` (default $0.50).
- `n8n/scheduled-to-google-sheets.json`: an n8n workflow that runs the Actor on a schedule and writes the rows to Google Sheets.
- `mcp/server.json`: an MCP server entry. Any MCP client can also connect directly to `https://mcp.apify.com?tools=albamediagroup/alba-dataset-dedupe` with Apify OAuth or a token.
## Quick start
```bash
export APIFY_TOKEN=...        # from Apify Console > Settings > API & Integrations
bash api/run.sh               # or: python3 api/run.py input.example.json
```

## Other no-code options
Apify's own Make and Zapier apps work with this Actor: run it, then read the dataset items. See [integrations](../integrations).
