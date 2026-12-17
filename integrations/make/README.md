# Make

Use the official **Apify** app in Make.

1. **Scheduler**: every day at a time you choose.
2. **Apify > Run an Actor**: Actor `albamediagroup/alba-tender-radar`, input from [../../tender-radar/input.example.json](../../tender-radar/input.example.json), run synchronously.
3. **Apify > Get Dataset Items**: dataset id from step 2.
4. **Filter**: for example `relevanceScore` greater than or equal to 40.
5. **Google Sheets > Add a Row** (or Slack, email, CRM).

The same shape works for every ALBA tool: change the Actor and the input file, and adjust the filter (for example `daysToExpiry` ≤ 60 for the domain monitor).
