# Global Tender Radar: integration examples

Public tenders that fit your company, scored 0-100 with reasons, from official procurement APIs (EU TED, UK Find a Tender, World Bank, CanadaBuys, optional SAM.gov).

Actor: [albamediagroup/alba-tender-radar](https://apify.com/albamediagroup/alba-tender-radar). Price: $0.003 per tender delivered, plus $0.001 per run start (Apify pay-per-event; you pay only for results).

This folder holds examples only. The Actor's source code is not public.

## What people use it for
- Daily bid alerts for one company profile
- A separate monitor per client for bid consultancies
- Feeding scored tender lists to an AI agent for go/no-go notes

## Files
- `input.example.json`: a working input. Edit it for your case.
- `sample-output.json`: real output from a test run on 2026-12-17, shortened.
- `api/run.sh` and `api/run.py`: run the Actor through the Apify API and get the results back in one call. Both read `APIFY_TOKEN` from your environment and cap spend with `MAX_CHARGE_USD` (default $0.50).
- `mcp/server.json`: an MCP server entry. Any MCP client can also connect directly to `https://mcp.apify.com?tools=albamediagroup/alba-tender-radar` with Apify OAuth or a token.
- `n8n/daily-tender-alerts.json`: n8n workflow. Daily schedule → your profile → Apify → only new tenders → Google Sheets (upsert by tender id). Import it, add an Apify header credential (`Authorization: Bearer <token>`) and pick your sheet.

## Quick start
```bash
export APIFY_TOKEN=...        # from Apify Console > Settings > API & Integrations
bash api/run.sh               # or: python3 api/run.py input.example.json
```

## Other no-code options
Apify's own Make, Zapier and n8n integrations work with this Actor: run it, then read the dataset items. See the root README.
