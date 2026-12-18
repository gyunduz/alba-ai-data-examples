# SEC EDGAR Filings & XBRL Financials API (8-K, 10-K, 10-Q): integration examples

> Status: live in the Apify Store: [SEC EDGAR Filings & XBRL Financials API (8-K, 10-K, 10-Q)](https://apify.com/albamediagroup/alba-sec-edgar-radar). Pay per result, no subscription.

New SEC filings (8-K with item names, 10-K, 10-Q, S-1, Form D) for US public companies by ticker or CIK, with key XBRL financials. Monitor mode returns only new filings.

Actor: [albamediagroup/alba-sec-edgar-radar](https://apify.com/albamediagroup/alba-sec-edgar-radar). Price: $0.001 per record, plus $0.001 per run start (Apify pay-per-event; you pay only for results).

This folder holds examples only. The Actor's source code is not public.

## What people use it for
- Daily 8-K alerts for a watchlist
- Pulling recent 10-K/10-Q financials into a sheet
- Giving an AI agent fresh filings to summarise

## Use it from an AI agent (MCP)
- MCP server URL: `https://mcp.apify.com?tools=albamediagroup/alba-sec-edgar-radar`
- Tool name: `albamediagroup--alba-sec-edgar-radar`
- Sign in with Apify (OAuth) or send `Authorization: Bearer <APIFY_TOKEN>`. Client setups: [integrations](../integrations).

Example prompts:
- "List new 8-K filings for AAPL and MSFT in the last 30 days with item labels."
- "Get the latest 10-K revenue and net income for NVDA."

## Files
- `input.example.json`: a working input. Edit it for your case.
- `sample-output.json`: real output from a test run on 2026-12-17, shortened.
- `api/run.sh` and `api/run.py`: run the Actor through the Apify API and get the results back in one call. Both read `APIFY_TOKEN` from your environment and cap spend with `MAX_CHARGE_USD` (default $0.50).
- `n8n/scheduled-to-google-sheets.json`: an n8n workflow that runs the Actor on a schedule and writes the rows to Google Sheets.
- `mcp/server.json`: an MCP server entry. Any MCP client can also connect directly to `https://mcp.apify.com?tools=albamediagroup/alba-sec-edgar-radar` with Apify OAuth or a token.
## Quick start
```bash
export APIFY_TOKEN=...        # from Apify Console > Settings > API & Integrations
bash api/run.sh               # or: python3 api/run.py input.example.json
```

## Other no-code options
Apify's own Make and Zapier apps work with this Actor: run it, then read the dataset items. See [integrations](../integrations).
