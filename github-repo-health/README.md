# GitHub Repo Health (stars, license, security): integration examples

> Status: not public in the Apify Store yet. The links and the MCP URL start working once it is public.

Check GitHub repositories in bulk: stars, forks, last push, latest release, license type, OpenSSF security score and a 0-100 health score with risk flags. Paste repositories or a GitHub search. Tracks star growth between runs.

Actor: [albamediagroup/alba-github-repo-health](https://apify.com/albamediagroup/alba-github-repo-health). Price: $0.0015 per repository analysed, plus $0.001 per run start (Apify pay-per-event; you pay only for results).

This folder holds examples only. The Actor's source code is not public.

## What people use it for
- Open-source due diligence on dependencies
- Weekly star and release tracking for a list of projects
- Letting an AI agent compare libraries before recommending one

## Use it from an AI agent (MCP)
- MCP server URL: `https://mcp.apify.com?tools=albamediagroup/alba-github-repo-health`
- Tool name: `albamediagroup--alba-github-repo-health`
- Sign in with Apify (OAuth) or send `Authorization: Bearer <APIFY_TOKEN>`. Client setups: [integrations](../integrations).

Example prompts:
- "Compare the health of requests, httpx and aiohttp on GitHub."
- "Which of my dependencies have no release in the last year or a copyleft license?"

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
