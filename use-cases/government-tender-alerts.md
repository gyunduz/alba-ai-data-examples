# Daily government tender alerts that fit your company (EU TED, UK, World Bank, Canada, SAM.gov)

**The job:** every morning, someone opens several procurement portals, searches the same keywords and copies the relevant tenders into a sheet. Most of what they read is not a fit, and a tender found late leaves too little time to bid.

**With [Global Tender Radar](https://apify.com/albamediagroup/alba-tender-radar):** one run searches EU TED, UK Find a Tender, the World Bank and CanadaBuys (plus SAM.gov with your own free key), scores each tender 0-100 against your keywords and CPV, NAICS or UNSPSC codes, and explains the score. In monitoring mode each run returns only tenders that are new or changed since the last run, including cancellations and award results.

## Who uses this
- Companies that bid on public contracts in IT, cybersecurity, construction, engineering, medical equipment or consulting
- Bid consultants and tender agencies, with one monitor per client
- Sales teams that track public-sector demand by country and sector

## Set it up once
1. Open the Actor and save an input like [tender-radar/input.example.json](../tender-radar/input.example.json): your keywords, exclusions, codes, countries, `minDaysLeft` and `onlyNew: true` with a `monitorName`.
2. In Apify Console, add a Schedule (for example every weekday at 07:00).
3. Send the results where your team works: the [n8n workflow](../tender-radar/n8n) writes them to Google Sheets, or add an Apify webhook on *Run succeeded*.

## Ask an AI agent
Connect `https://mcp.apify.com?tools=albamediagroup/alba-tender-radar` and ask: *"Find open IT services tenders in Germany and Ireland with at least 10 days left, score them for a cloud software company, and summarise the top five."*

## What it costs
$0.003 per tender delivered plus $0.001 per run. Example: 20 matching tenders a day is about $0.06 a day.

---

**Want this done for you?** We can run it and send you the result as a file or a recurring feed. Email data@alba.az with what you need; we reply with a sample and a price first.
