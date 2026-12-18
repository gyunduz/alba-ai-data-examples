# Regulatory Change Monitor (Federal Register & UK Legislation): integration examples

> Status: not public in the Apify Store yet. The links and the MCP URL start working once it is public.

New US Federal Register rules, proposed rules and notices, documents filed for public inspection before publication, and new UK legislation from legislation.gov.uk, in one format. Filter by agency, document type, keyword and significant rules; each record has comment deadlines, effective dates, CFR references and docket IDs. Monitoring mode returns only new documents. Not legal advice.

Actor: [albamediagroup/alba-regulatory-monitor](https://apify.com/albamediagroup/alba-regulatory-monitor). Price: $0.0015 per document delivered, plus $0.001 per run start (Apify pay-per-event; you pay only for results).

This folder holds examples only. The Actor's source code is not public.

## What people use it for
- A daily feed of new rules and proposed rules from the agencies that regulate you
- Comment deadlines for proposed rules in your area
- Letting an AI agent summarise this week's regulatory changes for a compliance team

## Use it from an AI agent (MCP)
- MCP server URL: `https://mcp.apify.com?tools=albamediagroup/alba-regulatory-monitor`
- Tool name: `albamediagroup--alba-regulatory-monitor`
- Sign in with Apify (OAuth) or send `Authorization: Bearer <APIFY_TOKEN>`. Client setups: [integrations](../integrations).

Example prompts:
- "Which SEC proposed rules were published this week, and when do their comment periods close?"
- "List new UK statutory instruments from the last 7 days that mention data protection."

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
