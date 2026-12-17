# Website Tech Stack & Email Security Checker: integration examples

> Status: not public in the Apify Store yet. The links and the MCP URL start working once it is public.

Find what websites run on and how their email is set up, in bulk. One row per site: CMS, ecommerce platform, analytics, ad pixels, chat, payments, hosting and CDN, plus email provider, SPF, DMARC, DNS provider and SSL certificate expiry. Failed sites are free.

Actor: [albamediagroup/alba-website-tech-profile](https://apify.com/albamediagroup/alba-website-tech-profile). Price: $0.0015 per website profiled, plus $0.001 per run start (Apify pay-per-event; you pay only for results).

This folder holds examples only. The Actor's source code is not public.

## What people use it for
- Finding sites that run a given platform, for example Shopify
- Checking SPF, DMARC and certificate expiry for a domain list
- Letting an AI agent profile a prospect's website before a call

## Use it from an AI agent (MCP)
- MCP server URL: `https://mcp.apify.com?tools=albamediagroup/alba-website-tech-profile`
- Tool name: `albamediagroup--alba-website-tech-profile`
- Sign in with Apify (OAuth) or send `Authorization: Bearer <APIFY_TOKEN>`. Client setups: [integrations](../integrations).

Example prompts:
- "What CMS, analytics and email provider does wordpress.org use?"
- "Which of these domains have no DMARC policy or an SSL certificate expiring within 30 days?"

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
