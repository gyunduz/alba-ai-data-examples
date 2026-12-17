# SEC EDGAR Radar: Filings & Financials: integration examples

> Status: in Apify Store review. The links and the MCP URL start working once it is public.

New SEC filings (8-K with item names, 10-K, 10-Q, S-1, Form D) for US public companies by ticker or CIK, with key XBRL financials. Monitor mode returns only new filings.

Actor: [albamediagroup/alba-sec-edgar-radar](https://apify.com/albamediagroup/alba-sec-edgar-radar). Price: $0.001 per record, plus $0.001 per run start (Apify pay-per-event; you pay only for results).

This folder holds examples only. The Actor's source code is not public.

## What people use it for
- Daily 8-K alerts for a watchlist
- Pulling recent 10-K/10-Q financials into a sheet
- Giving an AI agent fresh filings to summarise

## Files
- `input.example.json`: a working input. Edit it for your case.
- `sample-output.json`: real output from a test run on 2026-12-17, shortened.
- `api/run.sh` and `api/run.py`: run the Actor through the Apify API and get the results back in one call. Both read `APIFY_TOKEN` from your environment and cap spend with `MAX_CHARGE_USD` (default $0.50).
- `mcp/server.json`: an MCP server entry. Any MCP client can also connect directly to `https://mcp.apify.com?tools=albamediagroup/alba-sec-edgar-radar` with Apify OAuth or a token.
## Quick start
```bash
export APIFY_TOKEN=...        # from Apify Console > Settings > API & Integrations
bash api/run.sh               # or: python3 api/run.py input.example.json
```

## Other no-code options
Apify's own Make, Zapier and n8n integrations work with this Actor: run it, then read the dataset items. See the root README.
