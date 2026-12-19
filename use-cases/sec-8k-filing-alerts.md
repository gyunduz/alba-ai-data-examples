# Alerts for new SEC filings (8-K, 10-K, 10-Q) and the latest XBRL financials

**The job:** an analyst, IR team or compliance team checks EDGAR for a watchlist of companies and copies new filings and headline numbers into a model or a note.

**With [SEC EDGAR Filings & XBRL Financials API](https://apify.com/albamediagroup/alba-sec-edgar-radar):** give tickers or CIKs and form types. Each run returns new filings with links to the documents (8-K with item labels) and the latest reported revenue, operating income, net income, EPS, assets, liabilities, cash and debt from XBRL, each tied to its period and filing. It uses only the official SEC APIs. In monitoring mode it returns only new filings and updated financials.

## Who uses this
- Investors and equity analysts with a watchlist
- Investor relations teams tracking peers
- Compliance and risk teams that follow counterparties

## Set it up once
1. Save an input with your tickers, forms, `monitoringMode: true` and your contact email (the SEC asks API users to identify themselves; see [sec-edgar-radar/input.example.json](../sec-edgar-radar/input.example.json)).
2. Add a Schedule, for example every hour on weekdays or once each morning.
3. Route results to a sheet with the [n8n workflow](../sec-edgar-radar/n8n) or to chat through an Apify webhook.

## Ask an AI agent
Connect `https://mcp.apify.com?tools=albamediagroup/alba-sec-edgar-radar` and ask: *"Which of AAPL, MSFT and NVDA filed an 8-K in the last 7 days, and what items did they report?"*

## What it costs
$0.001 per filing or financial record plus $0.001 per run. Example: 30 tickers checked daily, with about 10 new records a day, is about $0.01 a day.

---

**Want this done for you?** We can run it and send you the result as a file or a recurring feed. Email data@alba.az with what you need; we reply with a sample and a price first.
