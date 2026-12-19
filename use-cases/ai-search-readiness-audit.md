# Check whether ChatGPT, Claude, Perplexity and Gemini can read and cite a website

**The job:** a marketing or SEO team needs to know if AI crawlers are blocked in robots.txt, if the site has llms.txt and structured data, and if the content shows without JavaScript. Checking this by hand for many sites takes hours.

**With [AI SEO / GEO Audit](https://apify.com/albamediagroup/alba-ai-readiness-audit):** each URL gets a 0-100 score with a grade, the points behind each check and the top three fixes in plain language. Checks cover 12 AI crawlers in robots.txt (including GPTBot), llms.txt, sitemap.xml, JSON-LD, server-rendered text, load for bots, titles and meta, headings and nosnippet or noai directives. Up to 500 URLs per run; monitoring mode reports only sites whose score or AI access changed.

## Who uses this
- SEO and marketing agencies auditing client sites
- In-house teams comparing their site with competitors
- Site owners who want to know why AI assistants don't quote them

## Set it up once
1. Save an input with your URLs (see [ai-readiness-audit/input.example.json](../ai-readiness-audit/input.example.json)); set `monitoringMode: true` for recurring checks.
2. Add a monthly or weekly Schedule.
3. Send scores to a sheet with the [n8n workflow](../ai-readiness-audit/n8n).

## Ask an AI agent
Connect `https://mcp.apify.com?tools=albamediagroup/alba-ai-readiness-audit` and ask: *"Audit these five competitor sites for AI search readiness and tell me which fixes matter most for mine."*

## What it costs
$0.003 per site audited (unreachable sites are free) plus $0.001 per run. Example: 50 client sites is about $0.15.

---

**Want this done for you?** We can run it and send you the result as a file or a recurring feed. Email data@alba.az with what you need; we reply with a sample and a price first.
