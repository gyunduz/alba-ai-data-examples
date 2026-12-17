# Domain Expiry & Availability Monitor (RDAP): integration examples

> Status: in Apify Store review. The links and the MCP URL start working once it is public.

Expiry dates, days left, registrar, status codes and name servers from official RDAP registries. Scheduled runs can return only changes.

Actor: [albamediagroup/alba-domain-monitor](https://apify.com/albamediagroup/alba-domain-monitor). Price: $0.001 per domain checked, plus $0.001 per run start (Apify pay-per-event; you pay only for results).

This folder holds examples only. The Actor's source code is not public.

## What people use it for
- A weekly check of your own domain portfolio
- Alerts when a domain is within N days of expiry
- Checking whether a list of names is registered

## Files
- `input.example.json`: a working input. Edit it for your case.
- `sample-output.json`: real output from a test run on 2026-12-17, shortened.
- `api/run.sh` and `api/run.py`: run the Actor through the Apify API and get the results back in one call. Both read `APIFY_TOKEN` from your environment and cap spend with `MAX_CHARGE_USD` (default $0.50).
- `mcp/server.json`: an MCP server entry. Any MCP client can also connect directly to `https://mcp.apify.com?tools=albamediagroup/alba-domain-monitor` with Apify OAuth or a token.
## Quick start
```bash
export APIFY_TOKEN=...        # from Apify Console > Settings > API & Integrations
bash api/run.sh               # or: python3 api/run.py input.example.json
```

## Other no-code options
Apify's own Make, Zapier and n8n integrations work with this Actor: run it, then read the dataset items. See the root README.
