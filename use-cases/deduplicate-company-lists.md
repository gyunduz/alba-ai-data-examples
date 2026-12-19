# Remove duplicate companies from lead lists and CRM exports (fuzzy matching with scores)

**The job:** lists from several sources name the same company differently ("ACME GmbH / acme.de" and "Acme / https://www.acme.de/"). Exact-match dedupe misses them, and manual review is slow.

**With [Dataset Deduplication & Fuzzy Matching](https://apify.com/albamediagroup/alba-dataset-dedupe):** merge Apify datasets, CSV, JSON and JSONL into one list. Company names are normalised (legal forms, punctuation, word order, www), and each duplicate group comes with a 0-100 match score and per-field scores so you can review borderline merges. Strict mode matches exact values only. Shared public email domains are excluded to keep false matches low.

## Who uses this
- Sales and RevOps teams cleaning lead lists before an import
- Data teams merging scraped directories or supplier lists
- Anyone combining outputs of several Apify Actors

## Set it up once
1. Point the input at your datasets or files and choose match fields and a threshold (see [dataset-dedupe/input.example.json](../dataset-dedupe/input.example.json)).
2. Chain it after your scraper with an Apify webhook, so each new dataset is cleaned automatically.
3. Write the clean list to a sheet with the [n8n workflow](../dataset-dedupe/n8n).

## Ask an AI agent
Connect `https://mcp.apify.com?tools=albamediagroup/alba-dataset-dedupe` and ask: *"Merge these two lead datasets, remove duplicates by company name and domain, and show me the groups with a score below 95."*

## What it costs
$0.00025 per input row (charged only after results are saved) plus $0.001 per run. Example: 10,000 rows is about $2.50.

---

**Want this done for you?** We can run it and send you the result as a file or a recurring feed. Email data@alba.az with what you need; we reply with a sample and a price first.
