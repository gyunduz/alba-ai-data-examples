# Domain expiry monitoring for a portfolio (RDAP, no WHOIS scraping)

**The job:** a company or an agency holds dozens or hundreds of domains across several registrars. Renewal dates live in different accounts, and one missed renewal can take a site or email offline.

**With [Domain Expiry & Availability Checker](https://apify.com/albamediagroup/alba-domain-monitor):** one run checks up to 5,000 domains against each registry's official RDAP server and returns the expiry date, days left, registrar, status codes (transfer lock, redemption, pending delete), name servers and DNSSEC. In monitoring mode it returns only changes and domains that expire soon. It collects no registrant contact data.

## Who uses this
- IT and operations teams with a domain portfolio
- Agencies that manage client domains
- Brand protection teams and domain investors watching pending-delete names

## Set it up once
1. Save an input with your list of domains, `monitoringMode: true` and a `monitorName` (see [domain-monitor/input.example.json](../domain-monitor/input.example.json)).
2. Add a weekly Schedule in Apify Console.
3. Send the output to a sheet with the [n8n workflow](../domain-monitor/n8n), or to email or Slack through an Apify webhook.

## Ask an AI agent
Connect `https://mcp.apify.com?tools=albamediagroup/alba-domain-monitor` and ask: *"Check these 40 domains and list the ones that expire in the next 60 days, with their registrar."*

## What it costs
$0.001 per domain with a registry answer plus $0.001 per run. Example: 200 domains once a week is about $0.20 a week.

---

**Want this done for you?** We can run it and send you the result as a file or a recurring feed. Email data@alba.az with what you need; we reply with a sample and a price first.
