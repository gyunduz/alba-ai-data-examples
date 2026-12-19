# ALBA AI DATA: tools for AI agents and automations (Apify Actors)

Ready-to-use examples for the ALBA AI DATA Actors on Apify: inputs, real sample outputs, API scripts, MCP connections for AI agents (Claude, ChatGPT, Cursor, VS Code, LangChain, OpenAI Agents SDK, n8n) and no-code workflows (n8n, Make, Zapier).

This repository contains examples and documentation only. It contains no Actor source code and no secrets.

| Tool | What it does | Status | Folder |
|---|---|---|---|
| [Global Tender Radar](https://apify.com/albamediagroup/alba-tender-radar) | Public tenders that fit your company, scored 0-100 with reasons (EU TED, UK Find a Tender, World Bank, CanadaBuys, SAM.gov) | Live | [tender-radar](tender-radar) |
| [Dataset Deduplication & Fuzzy Matching (CSV, JSON, Apify)](https://apify.com/albamediagroup/alba-dataset-dedupe) | Merge datasets and remove exact and fuzzy duplicates, with explained scores | Live | [dataset-dedupe](dataset-dedupe) |
| [Domain Expiry & Availability Checker (RDAP WHOIS alternative)](https://apify.com/albamediagroup/alba-domain-monitor) | Expiry dates, registrar and status from official RDAP registries | Live | [domain-monitor](domain-monitor) |
| [AI SEO / GEO Audit: llms.txt, AI Crawler & Schema Checker](https://apify.com/albamediagroup/alba-ai-readiness-audit) | Website score for AI search and assistants (GEO/AEO), with top fixes | Live | [ai-readiness-audit](ai-readiness-audit) |
| [SEC EDGAR Filings & XBRL Financials API (8-K, 10-K, 10-Q)](https://apify.com/albamediagroup/alba-sec-edgar-radar) | New SEC filings (8-K, 10-K, 10-Q) and key XBRL financials by ticker | Live | [sec-edgar-radar](sec-edgar-radar) |
| Product Recall Radar | US product recalls from CPSC and FDA in one format, with monitoring | Not public yet | [recall-radar](recall-radar) |
| Company Website Finder | Company names to official websites and domains, with confidence | Not public yet | [company-website-finder](company-website-finder) |
| GitHub Repo Health | Stars, license, releases, OpenSSF score and a 0-100 health score per repo | Not public yet | [github-repo-health](github-repo-health) |
| Website Tech Stack & Email Security | CMS, analytics, hosting, email provider, SPF, DMARC and SSL expiry per site | Not public yet | [website-tech-profile](website-tech-profile) |
| Regulatory Change Monitor | New Federal Register rules, comment deadlines and UK legislation, filtered by agency and keyword | Not public yet | [regulatory-monitor](regulatory-monitor) |

## Use cases
Step-by-step pages for recurring jobs (daily tender alerts, domain expiry monitoring, SEC 8-K alerts, AI search audits, lead list dedupe): [use-cases](use-cases).

## Use it from an AI agent (MCP)
Point any MCP client to the hosted Apify MCP server with the tool you want:

```
https://mcp.apify.com?tools=albamediagroup/alba-tender-radar
```

Sign in with Apify OAuth, or send `Authorization: Bearer <APIFY_TOKEN>`. Step-by-step setups are in [integrations](integrations). The tools are also listed in the official MCP Registry as `io.github.gyunduz/<actor-name>`.

## Use it from code or no-code
1. **API.** Each tool folder has `api/run.sh` and `api/run.py`. Set `APIFY_TOKEN` and run. Each script caps spend per run with `MAX_CHARGE_USD`.
2. **n8n.** Every tool folder has an n8n workflow in `n8n/`: import it, add a Header Auth credential with your token, pick a Google Sheet. Tender Radar's workflow writes only new and changed tenders.
3. **Make, Zapier.** Use Apify's official app: *Run an Actor*, then *Get dataset items*. See [integrations](integrations).
4. **Schedules and webhooks on Apify.** In Apify Console, create a Schedule for the Actor with your saved input, and add a webhook on *Run succeeded* to send the results to your own system. Tools with a monitoring mode then return only new or changed rows.

## Pricing and safety
- Pay per result on Apify (pay-per-event). Set a spending cap per run.
- Keep your Apify token in an environment variable or your tool's credential store. Never commit it.
- Data comes from official public sources. Source licences are named in the records where relevant.

## Done for you

Don't want to set this up yourself? We can run any of these tools for you and deliver the result:

- a one-off file (CSV, Excel or Google Sheet), for example tenders that match your company, a cleaned and deduplicated company list, or expiry dates for your domains;
- a recurring delivery (daily or weekly) to your email, Google Sheet, Slack or webhook;
- a custom source or field that the tools don't cover yet.

Email data@alba.az with what you need, the countries or sources, and how often. We reply with a sample, a price and a delivery date before any work starts.

## Contact
ALBA AI DATA, data@alba.az. Requests for new sources, inputs or tools are welcome in GitHub Issues.
